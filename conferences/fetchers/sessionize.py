"""Sessionize fetcher: events whose schedule runs on Sessionize.

The Linux Foundation's event sites (PyTorch Conference, KubeCon + CloudNativeCon
North America 2026 on) embed a Sessionize schedule in the page. The sessionize
event id is new each edition and the LF URL stays the same, so the fetcher
finds the id on the page and checks the schedule's year against the edition's
year read from the registry key (`kubecon-na-2026`). A page still showing the
previous edition is NOT_PUBLISHED for the next one, which also keeps discovery
from adding an edition from a stale page.

Two public views are read, in order:

    https://sessionize.com/api/v2/<event-id>/view/markdown
    https://sessionize.com/api/v2/<event-id>/view/All

PyTorch's event publishes the markdown view: a list of sessions, each with its
own markdown page carrying speakers and description. KubeCon NA 2026 only
publishes the JSON All view (603 sessions with titles, speakers + company,
tracks, rooms, descriptions, per-session schedule links and YouTube
recordings); the markdown view 404s there, so the fetcher falls back to the
JSON. The JSON's category list gives each session's track name and its
`startsAt`/`endsAt` dates give the event dates for probe().

Recordings are not in the PyTorch schedule; the links step finds them on the
PyTorch YouTube channel. The KubeCon Sessionize JSON does carry the official
CNCF recordings, so those are attached as `video:` links directly.
"""

from __future__ import annotations

import html
import json
import re
from datetime import date
from typing import Optional

from .base import (
    Fetcher,
    FetchResult,
    ProbeResult,
    find_dates,
    http_get,
    looks_blocked,
    OK,
    NOT_PUBLISHED,
)

# Sessionize API links are embedded JSON-escaped (`https:\/\/sessionize.com\/...`)
# or HTML-entity-escaped on some pages, so normalize before matching.
_SZ_API = re.compile(
    r"https://sessionize\.com/api/v2/([a-z0-9]+)/view/(markdown|All|GridSmart|Sessions)\b"
)
# The schedule markdown's header: "# <event name>".
_SZ_EVENT = re.compile(r"^#\s+(.+)$", re.M)
# A session entry: title in a markdown link, the rest of the line after it.
_SZ_SESSION = re.compile(
    r"^-\s+\[([^\]]+)\]\((https://sessionize\.com/api/v2/[a-z0-9]+/view/markdown/session/\d+)\)\s*\n?([^\n]*)$",
    re.M,
)
# Logistics rows a program is better off without, however they are titled.
_SKIP = re.compile(
    r"\b(registration|badge pick|check.?in|breakfast|lunch|coffee break|reception|"
    r"expo hours|zen zone|hallway track|closing remarks|raffle|photo booth|"
    r"coat \+ bag check)\b",
    re.I,
)


def edition_year(entry: dict) -> Optional[int]:
    """The edition's year from the registry key (`pytorch-2026`)."""
    m = re.search(r"-(\d{4})$", str(entry.get("key", "")))
    return int(m.group(1)) if m else None


def sessionize_id(page_text: str) -> Optional[str]:
    """The Sessionize event id embedded anywhere in an event page."""
    text = html.unescape(page_text).replace("\\/", "/")
    m = _SZ_API.search(text)
    if m:
        return m.group(1)
    m = re.search(r"sessionizeApiCode[\"']?\s*[:=]\s*[\"']?([a-z0-9]+)", text)
    return m.group(1) if m else None


def _iso_date(value) -> Optional[date]:
    try:
        return date.fromisoformat(str(value)[:10])
    except (TypeError, ValueError):
        return None


class SessionizeFetcher(Fetcher):
    name = "sessionize"

    def fetch(self, entry: dict) -> FetchResult:
        url = entry["program_url"]
        year = edition_year(entry)
        try:
            resp = http_get(url)
        except Exception as e:
            return self.manual(entry, f"request error: {e}")
        if looks_blocked(resp) or resp.status_code != 200:
            return self.manual(entry, f"event page status {resp.status_code} / challenge")
        event_id = sessionize_id(resp.text)
        if not event_id:
            return FetchResult(
                status=NOT_PUBLISHED,
                detail="event page has no Sessionize schedule (program not up yet)",
                source_url=url,
            )

        schedule_url = f"https://sessionize.com/api/v2/{event_id}/view/markdown"
        try:
            sched = http_get(schedule_url)
        except Exception as e:
            return self.manual(entry, f"sessionize request error: {e}")
        if sched.status_code == 200 and _SZ_EVENT.search(sched.text):
            event = _SZ_EVENT.search(sched.text).group(1).strip()
            if year and not re.search(rf"\b{year}\b", event):
                return FetchResult(
                    status=NOT_PUBLISHED,
                    detail=f"schedule still shows '{event}', not {year}",
                    source_url=schedule_url,
                )
            text = self._parse_sessions(sched.text)
            if text == "":
                return FetchResult(
                    status=NOT_PUBLISHED,
                    detail="schedule reachable but no talks with a description parsed yet",
                    source_url=schedule_url,
                )
            return FetchResult(
                status=OK,
                program_text=text,
                source_url=schedule_url,
                item_count=text.count("\n### "),
                detail=f"parsed {text.count(chr(10) + '### ')} sessions from {event}",
            )

        return self._fetch_all(entry, event_id, year)

    def _fetch_all(self, entry: dict, event_id: str, year: Optional[int]) -> FetchResult:
        """Fallback to Sessionize's JSON `view/All` schedule (KubeCon NA)."""
        all_url = f"https://sessionize.com/api/v2/{event_id}/view/All"
        try:
            resp = http_get(all_url, timeout=60)
        except Exception as e:
            return self.manual(entry, f"sessionize JSON request error: {e}")
        if resp.status_code != 200:
            return FetchResult(
                status=NOT_PUBLISHED,
                detail=f"sessionize schedule not readable (status {resp.status_code})",
                source_url=all_url,
            )
        try:
            data = resp.json()
        except Exception:
            try:
                data = json.loads(resp.text)
            except Exception:
                return FetchResult(
                    status=NOT_PUBLISHED,
                    detail="sessionize JSON schedule not parseable",
                    source_url=all_url,
                )

        sessions = data.get("sessions") or []
        if not sessions:
            return FetchResult(
                status=NOT_PUBLISHED,
                detail="sessionize schedule reachable but has no sessions yet",
                source_url=all_url,
            )
        years = {
            d.year for s in sessions
            if (d := _iso_date(s.get("startsAt")) or _iso_date(s.get("endsAt")))
        }
        if year and years and max(years) != year:
            return FetchResult(
                status=NOT_PUBLISHED,
                detail=f"schedule still shows {max(years)}, not {year}",
                source_url=all_url,
            )

        text, count = self._parse_all(data, entry)
        if count == 0:
            return FetchResult(
                status=NOT_PUBLISHED,
                detail="schedule reachable but no talks with a description parsed yet",
                source_url=all_url,
            )
        return FetchResult(
            status=OK,
            program_text=text,
            source_url=all_url,
            item_count=count,
            detail=f"parsed {count} sessions from Sessionize JSON schedule ({max(years) if years else 'year unknown'})",
        )

    @staticmethod
    def _session_page_url(entry: dict, session_id: str) -> str:
        base = str(entry.get("program_url", "")).rstrip("/")
        if not base.endswith("/program/schedule"):
            base += "/program/schedule"
        return f"{base}/?id={session_id}"

    @staticmethod
    def _parse_all(data: dict, entry: dict) -> tuple[str, int]:
        tracks = {
            item["id"]: item["name"]
            for cat in data.get("categories") or []
            for item in cat.get("items") or []
        }
        questions = {q.get("id"): str(q.get("question", "")) for q in data.get("questions") or []}
        company_q = next(
            (qid for qid, q in questions.items() if q.strip().lower() in ("company", "company override")),
            None,
        )
        speaker_company: dict[str, str] = {}
        speaker_name: dict[str, str] = {}
        for sp in data.get("speakers") or []:
            name = str(sp.get("fullName") or "").strip()
            if not name:
                continue
            speaker_name[sp["id"]] = name
            company = ""
            for qa in sp.get("questionAnswers") or []:
                if qa.get("questionId") == company_q and str(qa.get("answerValue") or "").strip():
                    company = str(qa["answerValue"]).strip()
                    if questions.get(company_q, "").lower() == "company override":
                        break
            speaker_company[sp["id"]] = company

        grouped: dict[str, list[str]] = {}
        count = 0
        for s in data.get("sessions") or []:
            title = str(s.get("title") or "").strip()
            description = re.sub(
                r"\r\n?", "\n", str(s.get("description") or "")
            ).strip()
            if not title or not description or _SKIP.search(title):
                continue
            names = []
            for sid in s.get("speakers") or []:
                name = speaker_name.get(sid, "")
                if not name:
                    continue
                company = speaker_company.get(sid, "")
                names.append(f"{name} ({company})" if company and company.lower() not in name.lower() else name)
            if not names:
                continue

            track = "Sessions"
            for cid in s.get("categoryItems") or []:
                if tracks.get(cid):
                    track = tracks[cid]
                    break

            links = [f"page: {SessionizeFetcher._session_page_url(entry, str(s.get('id')))}"]
            for qa in s.get("questionAnswers") or []:
                q = questions.get(qa.get("questionId"), "")
                answer = qa.get("answerValue")
                if q == "Presentation Slides" and isinstance(answer, str) and answer.startswith("http"):
                    links.append(f"slides: {answer}")
                elif q == "GitHub Repository" and isinstance(answer, str) and answer.startswith("http"):
                    links.append(f"materials: {answer}")
            recording = str(s.get("recordingUrl") or "").strip()
            if recording.startswith("http"):
                links.append(f"video: {recording}")

            lines = [f"### {title}", f"Speakers: {', '.join(names)}", " | ".join(links), description, ""]
            grouped.setdefault(track, []).extend(lines)
            count += 1

        out: list[str] = []
        for track, lines in grouped.items():
            out.append(f"## {track}")
            out.extend(lines)
        return "\n".join(out), count

    def _parse_sessions(self, schedule_markdown: str) -> str:
        """One program-text item per session that has speakers and a description."""
        lines: list[str] = []
        for m in _SZ_SESSION.finditer(schedule_markdown):
            title, page, rest = m.group(1), m.group(2), (m.group(3) or "").strip()
            if _SKIP.search(title) or _SKIP.search(rest):
                continue
            speaker = rest.split("·")[0].strip() if "·" in rest else ""
            # a speaker-less row (breaks, registration) starts its line with the time
            if not speaker or re.match(r"^\d{1,2}:\d{2}\s", speaker):
                continue
            detail = self._session_page(page)
            description = detail.get("description", "")
            speakers = detail.get("speakers") or speaker
            if not description:
                continue   # no description yet -> the program is not fully published
            lines.append(f"### {title}")
            lines.append(f"Speakers: {speakers}")
            lines.append(f"page: {page}")
            lines.append(description)
            lines.append("")
        return "\n".join(lines)

    @staticmethod
    def _session_page(url: str) -> dict:
        """Title, speakers and description of one session's markdown page."""
        try:
            resp = http_get(url)
            if resp.status_code != 200:
                return {}
            text = resp.text
        except Exception:
            return {}
        out: dict = {}
        m = re.search(r"^\*\*Speakers:\*\* (.+)$", text, re.M)
        if m:
            out["speakers"] = m.group(1).strip()
        m = re.search(r"^## Description\s*\n\s*\n(.+?)(?:\n## |\Z)", text, re.M | re.S)
        if m:
            out["description"] = re.sub(r"\n{3,}", "\n\n", m.group(1)).strip()
        return out

    @staticmethod
    def _json_end_date(data: dict) -> Optional[date]:
        dates = [
            d for s in data.get("sessions") or []
            if (d := _iso_date(s.get("endsAt")) or _iso_date(s.get("startsAt")))
        ]
        return max(dates) if dates else None

    def probe(self, entry: dict, years=None) -> ProbeResult:
        """The Sessionize schedule names the event and its dates, which decides
        whether the current edition on this (year-less) URL is the candidate."""
        url = entry["program_url"]
        year = edition_year(entry)
        try:
            resp = http_get(url)
        except Exception as e:
            return ProbeResult(False, f"request error: {e}", source_url=url)
        if resp.status_code == 404:
            return ProbeResult(False, "404 (no such event yet)", source_url=url)
        if looks_blocked(resp) or resp.status_code != 200:
            return ProbeResult(False, f"blocked / status {resp.status_code}", source_url=url)
        event_id = sessionize_id(resp.text)
        if not event_id:
            return ProbeResult(False, "page reachable but no Sessionize schedule yet", source_url=url)

        markdown_url = f"https://sessionize.com/api/v2/{event_id}/view/markdown"
        try:
            head = http_get(markdown_url)
        except Exception as e:
            return ProbeResult(False, f"sessionize request error: {e}", source_url=markdown_url)
        event = _SZ_EVENT.search(head.text) if head.status_code == 200 else None
        if event:
            if year and not re.search(rf"\b{year}\b", event.group(1)):
                return ProbeResult(
                    False,
                    f"schedule still shows '{event.group(1).strip()}', not {year}",
                    source_url=markdown_url,
                )
            end = max(find_dates(head.text[:2000]), default=None)
            return ProbeResult(
                True,
                f"200; {event.group(1).strip()}" + (f", ends {end}" if end else ""),
                end_date=end,
                source_url=markdown_url,
            )

        # No markdown view: read the JSON All schedule.
        all_url = f"https://sessionize.com/api/v2/{event_id}/view/All"
        try:
            all_resp = http_get(all_url, timeout=60)
        except Exception as e:
            return ProbeResult(False, f"sessionize JSON request error: {e}", source_url=all_url)
        if all_resp.status_code != 200:
            return ProbeResult(False, "sessionize schedule not readable", source_url=all_url)
        try:
            data = all_resp.json()
        except Exception:
            try:
                data = json.loads(all_resp.text)
            except Exception:
                return ProbeResult(False, "sessionize JSON schedule not parseable", source_url=all_url)
        sessions = data.get("sessions") or []
        if not sessions:
            return ProbeResult(False, "sessionize schedule has no sessions yet", source_url=all_url)
        end = self._json_end_date(data)
        if year and end and end.year != year:
            return ProbeResult(
                False,
                f"schedule still shows {end.year}, not {year}",
                source_url=all_url,
            )
        return ProbeResult(
            True,
            f"200; Sessionize JSON schedule" + (f", ends {end}" if end else ""),
            end_date=end,
            source_url=all_url,
        )
