<!--
conference: GRNOG 27 (Serafio City of Athens)
source_url: https://grnog.indico.nogalliance.org/event/14/
generated: 2026-12-28
registry_key: grnog-27
written_by: ToFaRev (zai-org/GLM-5.3)
-->

# GRNOG 27 (Serafio City of Athens)

*A note on this program: the organizers published titles and speakers only — no abstracts for any session, and the event pages confirm no descriptions were added. The picks below are therefore selected on topic strength and speaker credibility, and each write-up is flagged as title-only. Depth of any individual session is unverified. The "GRNET TBD" slot had no title or speakers at publication time and is not covered.*

## Core

### SCION: What Is It, Who’s Using It, and Why Should We Care?

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/196/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/196/attachments/136/224/11.%20Maria%20Souvalioti%20-%20SCION_%20What%20Is%20It,%20Who%E2%80%99s%20Using%20It,%20and%20Why%20Should%20We%20Care_.pptx)

Maria Souvalioti (NCSR Demokritos)

- **Why**: SCION is the most serious deployed attempt at path-aware, verifiable interdomain routing, and adoption questions (who runs it, where islands exist) directly affect long-haul interconnect strategy. A research-institute perspective on why an operator should care is a useful signal on maturity.
- **What**: An overview of the SCION architecture, its current user base, and the motivation for adopting it. The talk's specific emphasis (deployment pilots, security properties, national-network angle) cannot be verified — no abstract was published (from title only).
- **How**: SCION's general mechanism, which the talk presumably explains: interdomain paths are constructed, cryptographically authenticated, and selected at the edge inside ISD/AS administrative domains, rather than discovered hop-by-hop as in BGP — giving endpoints explicit path control and strong origin verification.
- **Where applicable**: The technology is general, but real-world adoption remains concentrated in specific research networks and verticals (e.g., Swiss banking), so relevance depends on whether your interconnect partners join a SCION isolation domain. Expect a 101-level framing rather than new results.

### Building Network Resilience in an Age of Fragile Systems: Operational Lessons for Greece

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/193/)

Olena Lutsenko (RETN)

- **Why**: Physical path fragility — cable cuts, maintenance windows, restore times — is the operational reality behind every DC/WAN interconnect design. Greece is an instructive case: an endpoint geography with constrained terrestrial diversity and heavy reliance on regional submarine systems. Lessons from a carrier actually operating there transfer well.
- **What**: Operational lessons on building and running resilient transport infrastructure in and around Greece, framed by an international carrier (RETN) that operates pan-European capacity. The concrete incidents or design decisions discussed cannot be verified — no abstract was published (from title only).
- **How**: Based on the speaker's role, expect real operational practice: physical route diversity engineering, failure-mode planning, monitoring and restoration practices, and the gap between "fragile systems" on paper and engineered redundancy.
- **Where applicable**: Carrier-scale European transport, but the lessons about geographic and physical constraints on diversity are broadly transferable to any WAN planning exercise.

### AWS expansion in Greece: AWS Local Zone in Athens and Design Patterns for Combining Local and Multi-Region Cloud Deployments

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/198/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/198/attachments/130/216/02.%20Andreas%20Kitsios%20-%20AWS%20expansion%20in%20Greece_%20AWS%20Local%20Zone%20in%20Athens%20and%20Design%20Patterns%20for%20Combining%20Local%20and%20Multi-Region%20Cloud%20Deployments.pptx)

Andreas Kitsios (AWS)

- **Why**: Local Zones change two things at once — latency for in-country workloads and data-residency options — and the hybrid local/multi-region design patterns are the practically hard part for any cloud platform consumer. The arrival of an edge presence in Athens reshapes the local hosting and interconnect market.
- **What**: Two-part session: news of the AWS Local Zone in Athens, plus architectural patterns for combining local, edge-delivered deployment with full multi-region infrastructure. The specific patterns presented cannot be verified — no abstract was published (from title only).
- **How**: Expect Local Zone mechanics (connection to the parent region, service subset, egress characteristics) followed by reference patterns for splitting latency-sensitive or residency-bound components into the local zone while keeping stateful/core services in a region.
- **Where applicable**: AWS-specific by construction, though the hybrid edge/region patterns generalize to any provider. Note: delivered in Greek, and vendor-led — treat the product framing with usual discount; the design-pattern half is the durable content.

### Coherent Metro Optical Lambda-Switched Network Modeling

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/205/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/205/attachments/128/214/coherent-metro-optical-lambda-switched-network-modelling-blake-willis.pptx)

Blake Willis (L33 Networks)

- **Why**: Coherent pluggables plus wavelength switching are rewriting the economics of metro optical transport and DC interconnect — this is squarely physical-layer territory the PM works in. Modeling a lambda-switched coherent metro network before building it is exactly the capacity/reach engineering practice that determines whether a fabric is viable.
- **What**: A modeling approach for a metro-scale optical network built on coherent optics and lambda (wavelength) switching, from a speaker with a long track record in optical/peering engineering. The model's structure and any results cannot be verified — no abstract was published (from title only).
- **How**: Expect coherent-transceiver reach modeling (link budgets, OSNR margins across ROADM or switched spans) applied to planning metro wavelength paths, capacity, and growth — the kind of pre-build feasibility work that transfers to any operator's DCI planning.
- **Where applicable**: Metro optical transport and DC-to-DC interconnect generally; L33 Networks is an optical transport provider, so some product context is possible — evaluate the methodology, not the vendor.

### BGP-related software in the Debian ecosystem

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/197/)

Marco d'Itri (Seeweb | DHH)

- **Why**: Open-source BGP daemons shipped by a distro are the backbone of modern route servers, route reflectors, and automation-era edge routing — packaging status, version currency, and maintenance health determine what you can responsibly run in production. The speaker is a long-time Debian developer, which is strong credibility for this exact topic.
- **What**: A survey of BGP-related software as packaged and maintained in Debian — presumably the routing daemons (FRRouting, BIRD, and kin), supporting tooling, and their operational fitness. Specific coverage and conclusions cannot be verified — no abstract was published (from title only).
- **How**: Expect a package-level walkthrough: which daemons and utilities are available, at what versions, with what caveats, and the practicalities of running production BGP on Debian hosts.
- **Where applicable**: Broadly applicable to anyone running or planning to run open-source BGP on Linux; not tied to one operator's scale.

### ASPA - Autonomous System Provider Authorisation

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/199/)

Fernando de Peroy Rodriguez (RIPE NCC)

- **Why**: Route leaks remain one of the recurring, operationally expensive BGP failure modes, and ASPA is the RPKI extension built to make them mechanically detectable. For anyone operating BGP, this is the next migration item after ROAs, and an RIR-run session is the right source for rollout status and registration mechanics.
- **What**: A RIPE NCC walkthrough of ASPA — what the object authorizes, how to register it, and how relying parties use it. The talk's specific emphasis (registration procedure vs. verification behavior vs. rollout status) cannot be verified — no abstract was published (from title only).
- **How**: The general mechanism, which the talk presumably covers: an AS cryptographically signs its set of authorized providers; verifiers check that received announcements' AS paths are consistent with those customer→provider authorizations, so leaked paths fail verification and can be rejected rather than merely tolerated.
- **Where applicable**: Any AS in the RPKI ecosystem; effectiveness grows with registration coverage, so it is a collective-action protocol — most valuable once peers and providers in your region register. RIPE-region rollout specifics likely.

### Pharos AI Factory: Large Scale AI Infrastructures for SMEs, Research and Education

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/207/)

Panos Louridas (no affiliation given in program)

- **Why**: Sovereign/national "AI factories" are where GPU cluster design, networking for AI, and multi-tenant shared infrastructure collide — and they increasingly anchor the demand side of national research networks and interconnect. Seeing how one is scoped for SMEs and research/education users is directly relevant to AI infrastructure planning.
- **What**: A presentation of the Pharos AI factory — large-scale AI infrastructure intended to serve small and medium enterprises plus the research and education community. Its scale, access model, and technology stack cannot be verified — no abstract was published and no materials were posted (from title only).
- **How**: Unknown specifics; by category, expect description of a shared sovereign AI stack — accelerator procurement and clustering, the storage and network fabric to feed it, and service layers exposing it to non-hyperscale users.
- **Where applicable**: Greece/EU research-education and SME context; the constraints (shared multi-tenancy on national budget, serving users without in-house GPU ops) differ meaningfully from hyperscale build-outs — that difference is the interesting part.

### One bad device, a hundred blocked neighbours: NAT pools on reputation lists

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/202/)

Matej Pavelka (FLOWCUTTER)

- **Why**: Address sharing externalizes reputation: with NAT pools, one abusive device can get the shared public address blocklisted, and every subscriber behind the same pool suffers. This is a real, recurring operational failure mode for access networks, and it is also a data-quality problem for anyone consuming reputation lists to filter traffic. FLOWCUTTER is an anti-DDoS/traffic-filtering provider, so the perspective is the defensive-ops side.
- **What**: An operational case study of NAT pools ending up on reputation lists and the collateral damage to unaffected neighbours sharing those addresses. The specific findings, measurements, or remediations cannot be verified — no abstract was published (from title only).
- **How**: Expect analysis of how abuse attributed to a single device propagates through shared-address reputation systems into broad blocking, and mitigation options (reputation granularity, pool design, abuse handling, delisting practice).
- **Where applicable**: Any NAT'd access network (operator side) and any consumer of reputation/blocklists (defender side) — broadly applicable, not org-specific.

## Adjacent

### Next-gen data management platform for Design-Driven Automation

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/192/)

Wim Van Deun (Opsmill)

- **Why**: Source-of-truth and network-data platforms are the current battleground in network automation; "design-driven" automation — deriving configs from an explicit design model rather than hand-maintained state — is the direction the tooling conversation has been moving. This session names that trend directly, but it is vendor-adjacent: Opsmill builds automation tooling, so treat as product context with real concepts inside.
- **What**: A presentation of a "next-gen data management platform" approach for design-driven automation — likely a graph/schema-based network data model as the source of truth, with config generation and validation from the design. The platform specifics cannot be verified — no abstract was published (from title only).
- **How**: Expect the data-model-first pattern: infrastructure described as a structured data model, automated validation/drift detection against it, and config generators consuming the model instead of templates over hand-kept inventories.
- **Where applicable**: The concepts transfer across environments; the product does not. Evaluate as a snapshot of where network data management tooling is heading.

### Colt updates – Network Expansion to Greece

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/195/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/195/attachments/131/217/03.%20Thomas%20Karakoulias%20-%20Colt%20updates%20%E2%80%93%20Network%20Expansion%20to%20Greece.pptx)

Thomas Karakoulias (Colt)

- **Why**: With a new AWS Local Zone and a national AI factory landing in Athens, which carriers actually have fiber reaching Greece — and how much diversity they have — is a directly load-bearing fact for DC/WAN interconnect planning in the region.
- **What**: An update on Colt's network expansion into Greece. Route details, PoPs, and services cannot be verified — no abstract was published (from title only).
- **How**: Carrier-update format; expect expansion news (footprint, on-net locations, services) rather than technical methodology.
- **Where applicable**: Greece/Southeast Europe interconnect market specifically; useful as market intelligence, low transferable-technique content.

## Wildcard

### IPduh – Request for Comments

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/206/)

George Paitaris (IPduh)

- **Why**: An unusual format: a small local operator explicitly soliciting comments — a grassroots feedback session rather than a prepared talk. IPduh is a long-running community internet-tools/probing effort, and this kind of session is where local measurement and tooling needs surface before they become formal projects.
- **What**: Content is genuinely unclear from the title — appears to be a community request-for-comments on IPduh's tools or services, from a small Greek internet community actor (from title only — no abstract published).
- **How**: Unknown; expect a short presentation of current state followed by open discussion.
- **Where applicable**: Local Greek internet community; niche, but a rare glimpse into grassroots operator tooling feedback.

### City of Athens Infrastructure Overview [in Greek]

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/194/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/194/attachments/132/218/04.%20Vangelis%20Koutroumpas%20-%20City%20of%20Athens%20Infrastructure%20Overview%20%281%29.pptx)

Vaggelis Koutroumpas (DAEM)

- **Why**: Municipal infrastructure is where the physical city — ducts, fiber, connectivity for public services — meets the local internet ecosystem. For a physical-networking PM, city-level fiber plant is the substrate that commercial interconnect builds on, and DAEM is the municipal IT organization of Athens.
- **What**: An overview of City of Athens infrastructure presented by DAEM. Scope and depth cannot be verified — no abstract was published, and the session is explicitly delivered in Greek (from title only).
- **How**: Unknown; expect a civic-infrastructure overview (city networks, municipal connectivity programs) rather than technical methodology.
- **Where applicable**: Athens-specific and civic in scope; the language barrier is real — likely of background interest only unless you read Greek.

## Themes

- **Physical fragility as the lens for resilience**: an entire strand of this program — resilience lessons, metro optical build-out, carrier expansion into Greece — is about engineering around a geographically constrained corner of Europe. The field is collectively paying attention to diversity engineering and physical-layer planning, not just protocol-level failover.
- **Edge cloud arrives locally**: the AWS Local Zone in Athens, paired with design patterns for hybrid local/multi-region deployment, marks the shift from "cloud is far away" to sovereign-adjacent, in-country edge options — with data residency and latency as the drivers.
- **AI infrastructure goes national**: the Pharos AI factory for SMEs, research, and education signals that GPU-cluster build-outs are no longer hyperscaler-only; national research networks and their interconnect are becoming AI-fabric providers, with all the multi-tenancy and networking-for-AI questions that implies.
- **Routing trust keeps maturing**: ASPA (making route leaks verifiable and rejectable beyond ROA's origin-only check) and SCION (path-aware interdomain routing reaching real users) show the interdomain routing security/architecture conversation advancing on two independent fronts.
- **Open-source routing and automation tooling as production backbone**: a Debian-packaging deep-dive on BGP software and a network data-management platform pitch, back to back, reflect where operator effort is actually going — running open-source daemons at scale and getting the data layer right beneath automation.
- **Caveat on this cycle**: no abstracts were published for any session, and one slot (GRNET) remained TBD — an unusually opaque program. Picks here rest on titles and speaker credibility; verify against the slides and recordings before committing time.
