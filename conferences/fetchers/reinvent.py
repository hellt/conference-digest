"""AWS re:Invent: the RainFocus session catalog, or AWS's own recordings.

re:Invent is far wider than this digest's reader (~3,000 sessions), so the
fetcher keeps the catalog's Topic facet values in TOPICS and groups items by
topic. Edit TOPICS to widen or narrow the scope.

From 2026 the program is the session catalog,
registration.awsevents.com/flow/awsevents/reinvent<year>/eventcatalog/, a
client-rendered RainFocus app. Its data is a public JSON search API
(catalog.awsevents.com/api/search) that answers anonymous requests; no
bot-block has been observed. The widget and API-profile tokens the API expects
are public catalog identifiers, served to every visitor: the fetcher reads them
off the edition's catalog page (event code, API token) and the page definition
behind it (flow/loadPage). Both must name the edition's year, so a URL that
AWS has redirected to a newer edition, or that serves a placeholder, probes as
"not up". Each item gets title, abstract, speakers with companies, type, level
and its session page; a repeat or simulcast of a session (same title) is listed
once. Recordings are not in the catalog: the links step finds them on AWS's
channel (@AWSEventsChannel).

AWS withdraws an edition's catalog when it moves on (the 2025 one redirects to
2026 registration), so a year listed in PLAYLISTS is read from AWS's own
recordings instead: the per-topic YouTube playlists the re:Invent on-demand
page links (aws.amazon.com/events/reinvent/on-demand/). A video's title is
"AWS re:Invent <year> - <session title> (<code>)" and its description opens
with the abstract; the upload is the recording. That covers recorded sessions
only, and names no speakers.
"""

from __future__ import annotations

import html
import re
import time
from datetime import date
from typing import Iterable, Optional

import requests
from bs4 import BeautifulSoup

from .base import (
    BROWSER_HEADERS, Fetcher, FetchResult, ProbeResult, http_get, OK, NOT_PUBLISHED,
)

REGISTRATION = "https://registration.awsevents.com"
CATALOG = REGISTRATION + "/flow/awsevents/reinvent{year}/eventcatalog/page/eventcatalog"
LOAD_PAGE = REGISTRATION + "/flow/loadPage"
API = "https://catalog.awsevents.com/api/search"
PAGE_SIZE = 50           # the server caps a page at 50 sessions
MAX_PAGES = 200

# Catalog "Topic" values that become program items; the rest is dropped.
TOPICS = (
    "Networking & Content Delivery",
    "Compute",
    "Containers",
    "Cloud Operations",
    "Artificial Intelligence",
    "Architecture",
    "Security & Identity",
)
# Editions whose catalog is gone, read from the playlists AWS's on-demand page
# links under "Breakout Sessions" (one per topic). Only topics in TOPICS are
# read; a topic without a playlist here is simply absent from the program.
PLAYLISTS = {
    2025: {
        "Analytics": "PL2yQDdvlhXf8hzMmCGt2F--Oa6rF2rktF",
        "Application Integration": "PL2yQDdvlhXf9m3loOlzEtdpobt-85B04t",
        "Architecture": "PL2yQDdvlhXf-t-nSD6dYTv-szvZxsBeh0",
        "Artificial Intelligence": "PL2yQDdvlhXf-UqnINCmXu-dDZJm_B3bbJ",
        "Business Applications": "PL2yQDdvlhXf-H-1ygVzXLcZifTGGIreNK",
        "Cloud Operations": "PL2yQDdvlhXf8fUGVeljVNpQwugV7XBZRt",
        "Compute": "PL2yQDdvlhXf_0uJ0iFTpJ6zhvGpSl-jsy",
        "Databases": "PL2yQDdvlhXf9l1y_VZAm0vG2hproZMtip",
        "Developer Tools": "PL2yQDdvlhXf-SZMaPAmK7huvDT6GBF18B",
        "End-User Computing": "PL2yQDdvlhXf_5JZDW_n_p6sGrZpWzPK-3",
        "Hybrid Cloud & Multicloud": "PL2yQDdvlhXf9Vml7a6_rh4BNrLTTU0euv",
        "Industry Solutions": "PL2yQDdvlhXf_LuBI1bIWPHQi88G6QR6KM",
        "Migration & Modernization": "PL2yQDdvlhXf8Kb_IJfMCw7CA630dbJL7a",
        "Networking & Content Delivery": "PL2yQDdvlhXf8-QA1Hi5D-W2vRdc3h7FpK",
        "Open Source": "PL2yQDdvlhXf-a5wgEXBveQkE0MpHprsQt",
        "Security & Identity": "PL2yQDdvlhXf_1rHZpRPA6MDUBv_OKz6Qk",
        "Serverless & Containers": "PL2yQDdvlhXf-Gzj7psv0r9d1u9_yYAGus",
        "Independent Software Vendor": "PL2yQDdvlhXf9BqAa6B07Xia-qmR23RHaJ",
        "New to AWS": "PL2yQDdvlhXf_bh3ol1Obzb3P8n6BQENH9",
        "Partner Enablement": "PL2yQDdvlhXf9iOBmyb15YPGkoMK1hAX_x",
        "Public Sector": "PL2yQDdvlhXf-W_5uNnQaCqUaXJHt37Luo",
        "Senior Leaders": "PL2yQDdvlhXf9MBvsGS5rB-X7CMvG21ib-",
        "Small & Medium Business": "PL2yQDdvlhXf_Chz_eS8KUdzzbuACSV0CE",
        "Startup": "PL2yQDdvlhXf-yRZ2GBW1PJzz5cneMld9Z",
    },
}
# The on-demand page files containers under this playlist name.
PLAYLIST_ALIASES = {"Containers": "Serverless & Containers"}

_EVENT_CODE = re.compile(r"var eventCode = '([^']+)';")
_API_TOKEN = re.compile(r"var workflowApiToken = '([^']+)';")
_VIDEO_TITLE = re.compile(r"^AWS re:Invent (\d{4}) - (.+?)(?: \((?P<code>[A-Z0-9]+(?:-[A-Z0-9]+)*)\))?$")
# Where an upload's description turns into channel boilerplate.
_BOILERPLATE = re.compile(r"^(?:Learn [Mm]ore|Subscribe|ABOUT AWS):[ \t]*$", re.M)


class CatalogError(Exception):
    """The catalog could not be read for this edition."""


def _year(entry: dict) -> Optional[int]:
    m = re.search(r"-(\d{4})$", entry.get("key", ""))
    return int(m.group(1)) if m else None


def _clean(value: str) -> str:
    text = (value or "").strip()
    if "<" in text:
        text = BeautifulSoup(text, "html.parser").get_text(" ", strip=True)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def _values(item: dict, attribute: str) -> list[str]:
    return [a["value"] for a in item.get("attributevalues", [])
            if a.get("attribute") == attribute and a.get("value")]


def catalog_tokens(html_text: str, year: int) -> str:
    """The catalog page's API token, once it is seen to serve this edition."""
    m = _EVENT_CODE.search(html_text)
    if not m:
        raise CatalogError("no event catalog at this URL")
    if m.group(1) != f"reinvent{year}":
        raise CatalogError(f"the catalog URL serves {m.group(1)}, not reinvent{year}")
    token = _API_TOKEN.search(html_text)
    if not token:
        raise CatalogError("catalog page states no API token")
    return token.group(1)


def page_tokens(payload: dict, year: int) -> tuple[str, str]:
    """(widget token, API-profile token) of the edition's catalog page definition."""
    data = payload.get("data") or {}
    settings = data.get("eventsettings") or {}
    conf = data.get("widgetConf") or {}
    if str(settings.get("eventYear", year)) != str(year):
        raise CatalogError(f"catalog page definition is for re:Invent {settings.get('eventYear')}")
    if not conf.get("widgetToken") or not conf.get("apiProfileToken"):
        raise CatalogError("catalog page definition carries no search widget")
    return conf["widgetToken"], conf["apiProfileToken"]


def search_page(widget: str, profile: str, offset: int) -> tuple[list[dict], int, int, list[dict]]:
    """(items, echoed offset, total, facets) of one page of the catalog."""
    resp = requests.post(API, timeout=60, headers={**BROWSER_HEADERS, "Accept": "application/json",
                                                   "rfWidgetId": widget, "rfApiProfileId": profile},
                         data={"type": "session", "size": PAGE_SIZE, "from": offset})
    if resp.status_code != 200:
        raise CatalogError(f"catalog API returned {resp.status_code}")
    try:
        data = resp.json()
    except Exception as e:
        raise CatalogError(f"catalog API parse error: {e}")
    if data.get("responseCode") != "0":
        raise CatalogError(f"catalog API: {data.get('responseMessage', 'invalid response')}")
    # The first page is wrapped in a section that also carries the facets;
    # later pages come flat.
    sections = data.get("sectionList")
    if sections:
        section = sections[0]
        return section["items"], section["from"], section["total"], data.get("attributes") or []
    return data["items"], data["from"], data["total"], []


def all_sessions(widget: str, profile: str) -> list[dict]:
    sessions: dict[str, dict] = {}
    total = None
    for offset in range(0, MAX_PAGES * PAGE_SIZE, PAGE_SIZE):
        items, echoed, total, _ = search_page(widget, profile, offset)
        if echoed != offset or not items:
            raise CatalogError(f"catalog pagination stopped at {offset} of {total}")
        for item in items:
            sessions[item["sessionID"]] = item
        if offset + len(items) >= total:
            break
        time.sleep(0.25)
    if len(sessions) != total:
        raise CatalogError(f"catalog lists {total} sessions but {len(sessions)} were read")
    return list(sessions.values())


def _dedupe(sessions: list[dict]) -> list[dict]:
    """One item per title: repeats and simulcasts repeat it, often without speakers."""
    best: dict[str, dict] = {}
    for s in sessions:
        key = re.sub(r"[^a-z0-9]+", "", s.get("title", "").lower())
        if not key:
            continue
        rank = (len(s.get("participants") or []), -len(s.get("code") or ""))
        if key not in best or rank > (len(best[key].get("participants") or []),
                                      -len(best[key].get("code") or "")):
            best[key] = s
    return list(best.values())


def program_text(sessions: list[dict], year: int) -> tuple[str, int]:
    """Program text of the kept sessions, grouped by their first kept topic."""
    groups: dict[str, list[dict]] = {}
    for s in _dedupe(sessions):
        topic = next((t for t in _values(s, "Topic") if t in TOPICS), None)
        if topic:
            groups.setdefault(topic, []).append(s)
    lines: list[str] = []
    count = 0
    for topic in TOPICS:
        lines += [f"## {topic}", ""]
        for s in sorted(groups.get(topic, []), key=lambda s: s.get("code") or ""):
            lines.append(f"### {_clean(s.get('title', ''))}")
            speakers: list[str] = []
            for p in s.get("participants") or []:
                name = _clean(p.get("fullName") or p.get("globalFullName") or "")
                if not name:
                    continue
                company = _clean(p.get("companyName") or p.get("globalCompany") or "")
                speaker = f"{name} ({company})" if company else name
                if speaker not in speakers:
                    speakers.append(speaker)
            if speakers:
                lines.append("Speakers: " + ", ".join(speakers))
            lines.append(f"page: {CATALOG.format(year=year)}/session/{s['sessionID']}")
            facts = [s["type"]] if s.get("type") else []
            level = next(iter(_values(s, "Level")), "")
            if level and level != "No Level":
                facts.append(level)
            if facts:
                lines.append("Type: " + " · ".join(facts))
            abstract = _clean(s.get("abstract", ""))
            if abstract:
                lines.append(abstract)
            lines.append("")
            count += 1
    return "\n".join(lines).rstrip() + "\n", count


def parse_video_title(title: str, year: int) -> tuple[str, str]:
    """(session title, session code) of "AWS re:Invent 2025 - Title (NET216)"."""
    m = _VIDEO_TITLE.match(title.strip())
    if m and int(m.group(1)) == year:
        return m.group(2).strip(), m.group("code") or ""
    return re.sub(r"^AWS re:Invent \d{4} - ", "", title.strip()), ""


def abstract_from_description(description: str) -> str:
    text = _BOILERPLATE.split(description or "", maxsplit=1)[0].strip()
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def recordings_text(videos: dict[str, list[tuple[str, str, str]]], year: int) -> tuple[str, int]:
    """Program text from (topic -> (video id, title, abstract)) playlists."""
    lines: list[str] = []
    count = 0
    for topic, items in videos.items():
        lines += [f"## {topic}", ""]
        for vid, title, abstract in items:
            session_title, code = parse_video_title(title, year)
            lines.append(f"### {_clean(session_title)}")
            lines.append(f"video: https://www.youtube.com/watch?v={vid}")
            if code:
                lines.append(f"Code: {code}")
            if abstract:
                lines.append(abstract)
            lines.append("")
            count += 1
    return "\n".join(lines).rstrip() + "\n", count


def playlist_is_gone(playlist_id: str) -> bool:
    """YouTube's page states that the playlist does not exist.

    YouTube has answered this for a playlist that it lists in search and has
    served at other moments (the 2025 Architecture one), so it is treated as
    "this topic is unavailable now", never as "it is empty".
    """
    from conferences.links import HTTP, YT_HEADERS

    resp = HTTP.get("https://www.youtube.com/playlist", headers=YT_HEADERS, timeout=30,
                    params={"list": playlist_id, "hl": "en"})
    return "The playlist does not exist" in resp.text


def end_date(facets: list[dict]) -> Optional[date]:
    """The last day of the edition, from the catalog's "Day" facet."""
    days = []
    for value in next((a["values"] for a in facets if a.get("id") == "day"), []):
        try:
            days.append(date(int(value["id"][:4]), int(value["id"][4:6]), int(value["id"][6:8])))
        except (KeyError, ValueError):
            pass
    return max(days) if days else None


class ReinventFetcher(Fetcher):
    name = "reinvent"

    def _catalog(self, entry: dict, year: int) -> tuple[str, str, str, str]:
        """(widget token, API-profile token, source URL, catalog page URL)."""
        url = entry["program_url"]
        page = http_get(url)
        if page.status_code != 200:
            raise CatalogError(f"catalog page returned {page.status_code}")
        token = catalog_tokens(page.text, year)
        resp = requests.get(LOAD_PAGE, timeout=60, headers=BROWSER_HEADERS,
                            params={"pageUri": "eventcatalog", "workflowApiToken": token})
        if resp.status_code != 200:
            raise CatalogError(f"catalog page definition returned {resp.status_code}")
        widget, profile = page_tokens(resp.json(), year)
        return widget, profile, url, CATALOG.format(year=year)

    def _recordings(self, entry: dict, year: int) -> FetchResult:
        from conferences.links import youtube_playlist, youtube_video

        playlists = PLAYLISTS[year]
        videos: dict[str, list[tuple[str, str, str]]] = {}
        missing = []
        unavailable = []
        for topic in TOPICS:
            pid = playlists.get(PLAYLIST_ALIASES.get(topic, topic))
            if not pid:
                missing.append(topic)
                continue
            entries = youtube_playlist(pid)
            if not entries:
                time.sleep(2)
                entries = youtube_playlist(pid)
            if not entries:
                if not playlist_is_gone(pid):
                    # No answer from YouTube: a partial program must not follow.
                    raise CatalogError(f"YouTube lists no videos for the {topic} playlist")
                unavailable.append(topic)
                continue
            items = []
            for vid, title in entries:
                # The watch page adds the abstract; without it the recording stays.
                video = youtube_video(vid)
                items.append((vid, title, abstract_from_description(video.description) if video else ""))
                time.sleep(0.3)
            videos[topic] = items
        text, count = recordings_text(videos, year)
        return FetchResult(
            status=OK, program_text=text, source_url=entry["program_url"], item_count=count,
            detail=f"{count} recorded sessions in {len(videos)} topic playlists"
                   + (f"; YouTube does not serve the {', '.join(unavailable)} playlist(s), so those topics are absent"
                      if unavailable else "")
        )

    def fetch(self, entry: dict) -> FetchResult:
        year = _year(entry)
        if year in PLAYLISTS:
            try:
                return self._recordings(entry, year)
            except Exception as e:
                return self.manual(entry, f"recordings fetch error: {e}")
        try:
            widget, profile, url, _page = self._catalog(entry, year)
            sessions = all_sessions(widget, profile)
            text, count = program_text(sessions, year)
        except CatalogError as e:
            detail = str(e)
            if "returned" in detail or "parse error" in detail:
                return self.manual(entry, f"catalog fetch error: {detail}")
            return FetchResult(status=NOT_PUBLISHED, detail=detail, source_url=entry["program_url"])
        except Exception as e:
            return self.manual(entry, f"catalog fetch error: {e}")
        if not count:
            return FetchResult(status=NOT_PUBLISHED, source_url=url,
                               detail=f"none of the {len(sessions)} sessions is in a kept topic")
        return FetchResult(
            status=OK, program_text=text, source_url=url, item_count=count,
            detail=f"{count} sessions in {len(TOPICS)} topics, of {len(sessions)} in the catalog "
                   f"(other topics dropped; repeats and simulcasts listed once)",
        )

    def probe(self, entry: dict, years: Optional[Iterable[int]] = None) -> ProbeResult:
        url = entry["program_url"]
        year = _year(entry)
        try:
            widget, profile, _url, _page = self._catalog(entry, year)
            items, _echoed, total, facets = search_page(widget, profile, 0)
        except Exception as e:
            return ProbeResult(False, f"catalog probe: {e}", source_url=url)
        if not items:
            return ProbeResult(False, "catalog up but lists no sessions", source_url=url)
        end = end_date(facets)
        return ProbeResult(True, f"catalog with {total} sessions; ends {end}", end_date=end,
                           source_url=url)
