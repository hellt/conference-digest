<!--
conference: GRNOG 26 (Serafio City of Athens)
source_url: https://grnog.indico.nogalliance.org/event/14/
generated: 2026-12-28
registry_key: grnog-26
written_by: ToFaRev (zai-org/GLM-5.3)
-->

# GRNOG 26 (Serafio City of Athens)

A note on this program: GRNOG published no abstracts for any session — titles, speakers, and slide decks only. The session pages I retrieved confirm speakers, durations, and materials but add no descriptions. Every write-up below is therefore grounded in the title and speaker, plus well-established public knowledge of the named technology where the title makes that unambiguous; nothing below is claimed from an unseen abstract. Treat each as "from title/speaker only."

## Core

### Coherent Metro Optical Lambda-Switched Network Modeling

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/205/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/205/attachments/128/214/coherent-metro-optical-lambda-switched-network-modelling-blake-willis.pptx)

Blake Willis (L33 Networks)

- **Why**: This is the one talk squarely in the PM's physical-optics wheelhouse. Coherent pluggables have collapsed the cost of a metro wavelength, which is changing metro architectures from fixed point-to-point DWDM systems toward optically-switched lambda fabrics — with real consequences for DC interconnect, metro topologies, and capacity modeling.
- **What**: A modeling approach for metro networks built on coherent optics and lambda (wavelength) switching — i.e., treating the metro as a set of coherent lambdas that can be switched/re-routed rather than as statically patched transponder pairs. Slides are on the session page, which is the primary source. (from title/speaker only — no abstract published)
- **How**: Per the title, the talk centers on modeling: constructing an engineering model of a coherent metro network (reach, interfaces, lambda paths, switching layer) that can be used to design and validate the network before deployment. The specific toolchain and methodology are in the uploaded deck, which I could not extract.
- **Where applicable**: Metro/regional optical transport, DC interconnect, and any operator evaluating coherent 100G/400GZR-class pluggables in a switched-lambda metro. Speaker runs an optical-networking consultancy (L33 Networks) and is a long-time practitioner of optical capacity modeling, so expect a practitioner's model rather than vendor-specific silicon.

### Pharos AI Factory: Large Scale AI Infrastructures for SMEs, Research and Education

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/207/)

Panos Louridas

- **What**: The title announces a large-scale shared AI infrastructure — a national "AI factory" model — aimed at SMEs, research, and education rather than at hyperscaler in-house use. (from title/speaker only — no abstract published)
- **Why**: Directly relevant to the PM's AI-infrastructure interest. AI factories built by NRENs and national bodies are the emerging pattern for GPU capacity outside the hyperscalers, and they pose exactly the problems this PM tracks: multi-tenant GPU clusters, high-performance fabrics for training and inference, and shared access for many small consumers.
- **How**: Unknown from the program text — no abstract was published and no materials were posted at fetch time. The title implies the talk will cover the infrastructure design of the Pharos facility (compute, networking, and service model for its user communities), but the specifics must be taken from the recording when it appears.
- **Where applicable**: National/regional research-and-education AI infrastructure; relevant to any organization building or consuming shared GPU capacity, especially in Europe where this funding pattern is spreading.

### AWS expansion in Greece: AWS Local Zone in Athens and Design Patterns for Combining Local and Multi-Region Cloud Deployments

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/198/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/198/attachments/130/216/02.%20Andreas%20Kitsios%20-%20AWS%20expansion%20in%20Greece_%20AWS%20Local%20Zone%20in%20Athens%20and%20Design%20Patterns%20for%20Combining%20Local%20and%20Multi-Region%20Cloud%20Deployments.pptx)

Andreas Kitsios (AWS)

- **Why**: Hits the PM's cloud-infrastructure interest on two fronts: the arrival of AWS edge capacity in Athens (new regional interconnect and peering dynamics in the Greek market) and the architecture question of when/how to combine a Local Zone with full regions — latency-driven placement, data gravity, and failure-domain design.
- **What**: The announced AWS Local Zone in Athens, plus design patterns for hybrid local/multi-region deployments. (from title/speaker only — no abstract published)
- **How**: As the title frames it: patterns for splitting workloads between a low-latency Local Zone (compute close to Greek end users) and full AWS regions (bigger service surface, cheaper bulk storage, multi-AZ durability), and how to interconnect them. Speaker is an AWS solutions architect, so expect AWS-anchored patterns rather than provider-neutral ones.
- **Where applicable**: Anyone building cloud workloads with Greek/Southeast-European end users, or generally weighing Local Zones versus regions. Note: the session page lists the language as Greek, which may limit direct consumption — the slides (posted on the page) are the fallback. AWS-specific framing; the design patterns largely transfer to other providers' edge-zone equivalents.

### SCION: What Is It, Who's Using It, and Why Should We Care?

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/196/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/196/attachments/136/224/11.%20Maria%20Souvalioti%20-%20SCION_%20What%20Is%20It,%20Who%E2%80%99s%20Using%20It,%20and%20Why%20Should%20We%20Care_.pptx)

Maria Souvalioti (NCSR Demokritos)

- **Why**: SCION is the most credible deployed alternative to today's BGP-based inter-domain architecture — path-aware routing with built-in route control, isolation domains, and end-host path selection — and it has crossed from research into production (notably in the Swiss financial and critical-infrastructure sector). For a PM who thinks about WAN/inter-domain architecture, knowing where SCION has real traction matters.
- **What**: An overview talk: what SCION is, who is actually deploying it, and why an operator in the Greek/regional context should pay attention. (from title/speaker only — no abstract published)
- **How**: As an introductory session, it will walk through SCION's architecture at a high level: path-aware inter-domain routing, isolation domains, and its stated security properties (path control, protection against route hijacking/leaks), followed by deployment status. The speaker is from NCSR Demokritos, Greece's largest research center, which suggests a research/academic perspective on adoption.
- **Where applicable**: Inter-domain architecture generally. This is a 101-level talk, so it signals a shift (SCION outreach reaching regional NOGs) more than it teaches new technique — worth the PM's time mainly as a status check on real-world uptake.

### ASPA - Autonomous System Provider Authorisation

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/199/)

Fernando de Peroy Rodriguez (RIPE NCC)

- **Why**: ASPA is the next major piece of RPKI-based routing security after ROAs — it extends signed attestations to the *customer-provider* relationship, enabling detection of route leaks (including the accidental variety that ASPA's predecessor RPKI-ROV does not catch). For anyone operating BGP seriously, this is the current hardening frontier.
- **What**: A talk on the ASPA object and verification: how an AS cryptographically authorizes its providers, and how routers can use that to identify and reject leaked routes. (from title/speaker only — no abstract published; the ASPA mechanism itself is public IETF SIDROPS work)
- **How**: ASPA objects in the RPKI declare which ASes are authorized providers of an AS; verification algorithms use them to flag or reject routes where a non-authorized AS appears in the path as a transit provider. The speaker is from the RIPE NCC routing-security team, so expect the operational how-to: creating ASPA objects, tooling support, and what to enable.
- **Where applicable**: Any BGP-speaking network, broadly — ASPA is standards-track work, not operator-specific. The practical constraint is implementation support in your FRR/Cisco/Juniper stack and the usual cold-start problem (benefit accrues as adoption grows).

### BGP-related software in the Debian ecosystem

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/197/)

Marco d'Itri (Seeweb | DHH)

- **Why**: The open-source BGP daemon stack (FRR, BIRD, OpenBGPD, and friends) has quietly become the default for both small networks and large automation-driven deployments. This talk reviews that ecosystem from a Debian packager's vantage point — which matters for anyone running routing daemons from distro packages and caring about release cadence, packaging quality, and security support.
- **What**: A survey of BGP-related software available in Debian — routing daemons, looking-glass/monitoring tooling, and the packaging story around them. (from title/speaker only — no abstract published)
- **How**: The speaker is a long-time Debian developer who maintains networking packages, so expect a maintainer's perspective: what's packaged, what versions ship in which releases, packaging pitfalls, and why one daemon versus another in practice.
- **Where applicable**: Broadly applicable to Linux-based route servers, edge/border routers, and looking-glass infrastructure. Debian-specific in packaging detail, but the software comparison transfers to any distro.

### Next-gen data management platform for Design-Driven Automation

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/192/)

Wim Van Deun (Opsmill)

- **Why**: Network automation's center of gravity has moved from scripts to a "source of truth" data layer, and the next argument is that the data model should encode *intent/design* so automation is generated from the design rather than hand-written. This is directly in the PM's automation/IPAM/configuration-management lane.
- **What**: A pitch-plus-demo of Opsmill's design-driven automation data platform (the company's Infrahub line) — managing infrastructure data as a graph and generating configuration from modeled intent. (from title/speaker only — no abstract published; slides are on the session page)
- **How**: By the title: a platform that stores and models network/infrastructure data (beyond flat source-of-truth records) and drives automation pipelines from the modeled design — closer to intent-based than classic NetBox-plus-templates.
- **Where applicable**: Network and infrastructure automation programs generally. Caveat: this is a vendor session by the platform's maker, so weigh it as a well-informed product pitch — the concepts (data modeling as the automation core, schema-driven design) are broadly applicable, the tooling is theirs.

## Adjacent

### One bad device, a hundred blocked neighbours: NAT pools on reputation lists

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/202/)

Matej Pavelka (FLOWCUTTER)

- **Why**: A sharp operational failure mode of shared egress: when many subscribers share a CGNAT pool, one compromised device gets pool IPs onto reputation/block lists, and every other subscriber behind that pool inherits the block. Anyone operating CGNAT or consuming IP reputation feeds deals with this.
- **What**: An examination of how NAT pools end up on reputation lists and the collateral damage that follows — one abusive device poisoning the shared address for everyone. (from title/speaker only — no abstract published)
- **How**: Speaker is from FLOWCUTTER, a company working on DDoS/abuse mitigation, so the talk likely covers the mechanics of reputation listing for CGNAT ranges and mitigation approaches (per-subscriber attribution, pool hygiene, delisting practice). The specific data and methods are in the posted slides.
- **Where applicable**: Any operator with CGNAT/DS-Lite/NAT444 egress, and any service operator applying IP-based reputation blocking — a general internet-operations problem, not org-specific.

### Building Network Resilience in an Age of Fragile Systems: Operational Lessons for Greece

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/193/)

Olena Lutsenko (RETN)

- **Why**: Resilience engineering is having a moment — cable cuts, geopolitical risk to terrestrial and submarine routes, and the systemic fragility of supply chains all land on network operators. A talk from an international carrier on operational resilience lessons, framed for the Greek market, transfers well beyond Greece.
- **What**: Operational lessons in building network resilience, aimed at Greek networks — presumably covering diversity, failure handling, and what recent real-world events have taught. (from title/speaker only — no abstract published)
- **How**: Speaker is from RETN, a major international carrier operating extensive European fiber, so expect carrier-practitioner lessons: route/infrastructure diversity, convergence of failures, and the human/organizational side of resilience. Slides are posted on the session page for the actual content.
- **Where applicable**: Carrier and enterprise network resilience generally; the "for Greece" framing means examples may reference the Greek/Southeast-European corridor, but the practices transfer.

## Wildcard

### IPduh – Request for Comments

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/206/) · [Recording](https://www.youtube.com/watch?v=7tIhbLcxRBw)

George Paitaris (IPduh)

- **Why**: IPduh is a long-running, quirky grassroots internet-reputation/IP-exploration service — and the "Request for Comments" in the title says the speaker is explicitly soliciting the community's feedback on what it should be. That is a rare, genuine "user-shaped tooling" session: a bottom-up data service evolving in public, which is a useful counterpoint to polished commercial reputation feeds.
- **What**: A community feedback session on IPduh — what the tool/service does today and where its author should take it. (from title/speaker only — no abstract published)
- **How**: Unknown; the format is the point — a solo operator presenting their IP-reputation/lookup tooling and asking the NOG audience what they need from it.
- **Where applicable**: Operators who consume or produce IP reputation data, and anyone curious about small-scale, independent internet measurement/lookup services. Very much an individual project — attend for the signal about community needs, not for validated research.

## Themes

- **Thin abstracts, real substance in the decks**: GRNOG 26 published no descriptions at all; nearly every session has its slide deck posted on its page, so the slides and the YouTube archive are the primary sources for anything here that matters to you.
- **Greece is getting infrastructure attention from all layers**: AWS Local Zone in Athens, Colt's network expansion to Greece, and GRNET content on the program — edge cloud, carrier build-out, and NREN activity in the same market is a meaningful regional signal.
- **National AI factories are the new shared-infrastructure pattern**: the Pharos session reflects Europe-wide momentum (EuroHPC/EU-funded AI factories) toward multi-tenant GPU infrastructure for research and SMEs — a distinct segment from hyperscaler AI buildouts.
- **Routing-security hardening keeps advancing**: ASPA and SCION in one program bracket the two directions — incremental cryptographic hardening of BGP (ASPA) versus architectural replacement (SCION) — both reaching regional NOG audiences.
- **Coherent optics are re-architecting the metro**: the lambda-switched metro modeling talk is part of the broader shift where coherent pluggables turn metro transport into switched lambda fabrics.
- **Operational collateral damage of shared infrastructure**: the NAT-pool reputation talk highlights how address sharing (CGNAT) breaks the IP-reputation model that most blocking still relies on.
