<!--
conference: GRNOG 24 (Serafio City of Athens)
source_url: https://grnog.indico.nogalliance.org/event/14/
generated: 2026-12-15
registry_key: grnog-24
written_by: ToFaRev (zai-org/GLM-5.3)
-->

# GRNOG 24 (Serafio City of Athens)

A one-day regional NOG (13 sessions) where **no descriptions were published** — the program and the Indico event pages carry titles, speakers, durations and languages only. Every write-up below is therefore grounded in the title, the speaker's affiliation, and public context about the technology or organization involved; treat expectations as hypotheses until the recordings and slides (which do exist for most talks) are reviewed. Where the event page revealed something concrete — e.g. a talk's language — it is noted.

## Core

### Coherent Metro Optical Lambda-Switched Network Modeling

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/205/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/205/attachments/128/214/coherent-metro-optical-lambda-switched-network-modelling-blake-willis.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Blake Willis (L33 Networks)

- **Why**: This is the talk squarely in the physical-networking core: coherent optics plus wavelength (lambda) switching is how metro-scale DC interconnect is being built today, and doing it by engineering model rather than vendor planning tool is exactly the practitioner skill that transfers.
- **What**: A modeling treatment of a coherent metro optical network built on lambda switching — i.e. treating the metro footprint as a switchable optical fabric rather than fixed point-to-point waves (from title and speaker only — no description published; slides exist on the event page).
- **How**: Not knowable from the program; the title indicates link-budget/wavelength-plan/topology modeling of coherent transceivers in a lambda-switched metro topology — reach, OSNR and switching constraints rather than a product pitch.
- **Where applicable**: Metro and campus-adjacent optical interconnect (DC-to-DC within a city or region). The topology is presumably L33/Greece-specific; the modeling methodology should transfer to any operator building its own coherent metro plant. 25-minute practitioner talk.

### Pharos AI Factory: Large Scale AI Infrastructures for SMEs, Research and Education

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/207/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Panos Louridas (no affiliation published)

- **Why**: A large share of European GPU capacity is being procured through the EU "AI Factory" construct, and this is that program landing at a regional NOG — relevant both to GPU-cluster design and to who will actually consume national AI capacity (SMEs and universities, not just hyperscalers).
- **What**: The Pharos AI Factory — Greece's AI-factory initiative under the European AI-factory wave — delivering large-scale AI infrastructure aimed at SMEs, research and education (from title only — no description published; no materials posted yet, 30-minute slot).
- **How**: Not knowable from the program; expect coverage of GPU cluster architecture (interconnects, storage, fabric), the service model for non-hyperscaler users, and how a national facility is operated for mixed SME/R&E workloads.
- **Where applicable**: Greek/EU context. Relevant to anyone planning, evaluating or consuming shared national GPU capacity, and as a template for how "AI factory" programs are being framed for smaller operators.

### AWS expansion in Greece: AWS Local Zone in Athens and Design Patterns for Combining Local and Multi-Region Cloud Deployments

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/198/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/198/attachments/130/216/02.%20Andreas%20Kitsios%20-%20AWS%20expansion%20in%20Greece_%20AWS%20Local%20Zone%20in%20Athens%20and%20Design%20Patterns%20for%20Combining%20Local%20and%20Multi-Region%20Cloud%20Deployments.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Andreas Kitsios (AWS)

- **Why**: Local Zones change hybrid topology decisions for a country previously served only from distant regions — where to place latency-sensitive or data-residency-bound workloads, and how local and full-region deployments combine, is a live cloud-architecture question.
- **What**: The new AWS Local Zone in Athens, plus design patterns for architectures mixing Local-Zone workloads with multi-region deployments (from title only — no description published).
- **How**: Not knowable from the program; presumably workload-placement and connectivity/traffic patterns between a Local Zone and the parent region.
- **Where applicable**: AWS-specific construct, but the local-zone-vs-region split generalizes to other edge/hybrid approaches. **Note**: the event page lists this talk as delivered in Greek — non-Greek speakers should plan on the slides/recording rather than the live audio. Vendor-delivered, so weight the patterns and discount the platform advocacy.

### SCION: What Is It, Who's Using It, and Why Should We Care?

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/196/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/196/attachments/136/224/11.%20Maria%20Souvalioti%20-%20SCION_%20What%20Is%20It,%20Who%E2%80%99s%20Using%20It,%20and%20Why%20Should%20We%20Care_.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Maria Souvalioti (NCSR Demokritos)

- **Why**: SCION is the most-deployed clean-slate inter-domain architecture in existence (Swiss banking, research networks, and the DE-CIX/Google interconnection pilots), and it is the useful barometer for whether path-aware, cryptographically-verified routing ever goes beyond niche deployments — directly adjacent to the PM's BGP/datapath interests.
- **What**: A survey talk (20 minutes) answering its own title: what SCION is, who is running it in production, and the operator case for caring (from title only — no description published; slides exist on the event page).
- **How**: Not knowable from the program; SCION itself provides path awareness via isolation domains and path segments with cryptographic path validation, giving senders route control and strong inter-domain authenticity.
- **Where applicable**: Critical inter-domain connectivity and greenfield isolation-domain deployments. The speaker's institution (NCSR Demokritos) is a Greek SCION research site, so expect a research-network perspective; adoption globally remains concentrated in Switzerland and EU pilots — a scoping talk, not a deployment report.

### ASPA - Autonomous System Provider Authorisation

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/199/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Fernando de Peroy Rodriguez (RIPE NCC)

- **Why**: ASPA is the next RPKI rollout after ROAs — cryptographically declaring your providers so route leaks become detectable — and it has reached the "every AS with customers must decide" stage. Deployment posture here matters for any network that peers or transits.
- **What**: An RPKI-based provider-authorization object: an AS signs the set of providers authorized to propagate its prefixes, letting verifiers detect invalid provider/customer AS-path segments and accidental route leaks (ASPA itself is public IETF SIDROPS work; the talk's specific content is from title only — no description published; slides exist on the event page).
- **How**: Signed ASPA objects in the RPKI, verified against AS_PATH at borders — extending origin validation toward path verification.
- **Where applicable**: Any transit-bearing AS in the RIPE region; a general, standards-track technique, not org-specific. RIR outreach talks of this kind typically cover current software support and adoption status — worth checking the slides for that specifically.

### BGP-related software in the Debian ecosystem

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/197/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Marco d'Itri (Seeweb | DHH)

- **Why**: For anyone running route servers, collectors or xDP/BGP-speaking hosts on Linux, the distro packaging layer determines what you can deploy and how fast you get fixes — a practitioner topic that cuts across vendor gear.
- **What**: A survey of BGP-related software available in Debian — expected to cover the FRR/BIRD/OpenBGPD generation of daemons and their packaging, maintenance and operational fit (from title only — no description published; slides exist on the event page).
- **How**: Told from the maintainer side — d'Itri is a veteran Debian developer — so expect the packaging lifecycle, version/backport reality, and honest trade-offs between the open BGP stacks.
- **Where applicable**: Broadly applicable to Debian/Ubuntu-based network stacks (including containerized BGP on Kubernetes nodes); operator-agnostic.

### Next-gen data management platform for Design-Driven Automation

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/192/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Wim Van Deun (Opsmill)

- **Why**: The "source of truth" space is moving from flat IPAM/inventory stores toward graph-based data platforms that hold the *design* as data — a real shift in how network automation pipelines are built, and this is that pitch coming to a NOG.
- **What**: Opsmill (the company behind the Infrahub platform) presenting its data-management platform for "design-driven automation" — separating the intent/design model from device-level data and driving generators from both (from title and vendor identity only — no description published; slides exist on the event page).
- **How**: Not knowable from the program; the design-driven approach presumably models the network design itself as versioned, queryable data that automation consumes, rather than hard-coding logic per device type.
- **Where applicable**: Multi-vendor NetDevOps shops of any size; concept is general. **Caveat**: this is a vendor presentation with no independent evaluation — treat as a scouting view of where automation tooling is heading, not substantiated results.

## Adjacent

### Building Network Resilience in an Age of Fragile Systems: Operational Lessons for Greece

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/193/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Olena Lutsenko (RETN)

- **Why**: Cable cuts and infrastructure fragility have become recurring operational events across Europe, and a pan-European carrier's lessons on hardening Greek connectivity are the kind of operational postmortem material that transfers across environments.
- **What**: Operational lessons from RETN (a large pan-European carrier) on building resilience for Greek routes — expected to cover physical path diversity, restoration practice and single-points-of-failure exposed by recent events (from title and speaker only — no description published; slides exist on the event page).
- **How**: Not knowable from the program.
- **Where applicable**: Carrier/WAN operations with Greek or SE-European exposure; likely RETN-specific anecdotes — extract the principles (diversity engineering, failure-mode analysis), not the topology specifics.

### One bad device, a hundred blocked neighbours: NAT pools on reputation lists

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/202/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Matej Pavelka (FLOWCUTTER)

- **Why**: A crisp shared-fate problem: reputation systems punish IP addresses, but behind NAT one misbehaving device can block hundreds of innocent neighbours. The same failure mode hits any multi-tenant platform with shared egress IPs, including cloud egress — worth watching even outside the consumer-ISP context.
- **What**: An operational account of how a single bad device gets an entire NAT pool onto reputation blocklists and what that does to (and can be done for) the other subscribers sharing the pool (from title only — no description published; slides exist on the event page).
- **How**: Not knowable from the program; presumably detection, delisting practice and subscriber hygiene on the operator side.
- **Where applicable**: Consumer ISP / CGNAT environments directly; the egress-reputation shared-fate concept transfers to multi-tenant cloud and hosting platforms.

### Colt updates – Network Expansion to Greece

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/195/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/195/attachments/131/217/03.%20Thomas%20Karakoulias%20-%20Colt%20updates%20%E2%80%93%20Network%20Expansion%20to%20Greece.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Thomas Karakoulias (Colt)

- **Why**: The densification of SE-European connectivity changes the interconnect options available to any operator with Greek/Balkan footprint — new carrier PoPs and on-net reach are input to DC interconnect planning.
- **What**: An update on Colt's network expansion into Greece — new PoPs, routes and on-net services, in the typical carrier-announcement register (from title only — no description published).
- **How**: Not applicable — this is an operator update, not a technique.
- **Where applicable**: Buyers of Greek connectivity and interconnection watchers. Announcement-style content; assess for your own topology, and expect little transferable engineering depth.

## Wildcard

No true wildcards this cycle. The remaining program items — *City of Athens Infrastructure Overview* (in Greek, municipal DAEM network specifics), *IPduh – Request for Comments* (content unknown; the title suggests a small-operator community-feedback session), and *GRNET TBD* (unconfirmed, no content published) — are either language-barred, org-specific or too undefined to assess for novelty, and none signals a technique the PM wouldn't otherwise encounter.

## Themes

- **Greece as an edge and interconnect growth market**: AWS Local Zone in Athens, Colt's expansion, and a pan-European carrier's Greek-resilience talk in the same one-day program — global cloud and carriers are converging on Athens, which changes local interconnect and hybrid-cloud options.
- **AI capacity arrives at regional NOGs as national infrastructure**: the Pharos AI Factory session shows GPU clusters being framed as shared national utilities for SMEs and research — the European "AI factory" wave is now an operator-audience topic, not just a hyperscaler one.
- **BGP trust keeps deepening from three angles**: ASPA (RIPE NCC outreach), the packaging and operation of open BGP stacks in Debian, and SCION as the clean-slate alternative — route security plus control-plane evolution, all in one afternoon.
- **The physical layer remains practitioner territory**: a coherent metro optical lambda-switching modeling talk at a regional NOG confirms that optical engineering is moving down-market from national carriers to metro operators.
- **Automation's center of gravity shifts from scripts to data**: the "design-driven automation" pitch reflects the industry-wide move from imperative tooling to graph-based source-of-truth data platforms.
- **A measurement caveat for this program**: with zero published abstracts, selection here is inferred from titles and speakers; the slides posted on the Indico pages are the fastest way to validate any of the above before committing time to the recordings.
