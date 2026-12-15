<!--
conference: GRNOG 25 (Serafio City of Athens)
source_url: https://grnog.indico.nogalliance.org/event/14/
generated: 2026-12-15
registry_key: grnog-25
written_by: ToFaRev (zai-org/GLM-5.3)
-->

# GRNOG 25 (Serafio City of Athens)

A one-day, single-track NOG program (13 sessions). Note on depth: **no abstracts were published for any session** — the program and the Indico pages provide titles, speakers, durations, and slide links only. Write-ups below are grounded in the titles, speaker affiliations, and well-established public context for the named technologies; where the session's actual content could not be verified, the item is marked "(from title only)". Two sessions were not selected: *City of Athens Infrastructure Overview [in Greek]* (municipal overview, org-specific, delivered in Greek) and *GRNET TBD* (placeholder with no speaker or content published).

## Core

### Coherent Metro Optical Lambda-Switched Network Modeling

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/205/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/205/attachments/128/214/coherent-metro-optical-lambda-switched-network-modelling-blake-willis.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Blake Willis (L33 Networks)

- **Why**: Coherent pluggables (400G/800G ZR-class) plus lambda-switched (ROADM-based) metro networks are quickly becoming the default way to build metro DC interconnect, and the industry's tooling for planning them is immature. This is the physical-optics talk of the program and directly in the PM's wheelhouse of optics, DC/WAN interconnect, and capacity engineering.
- **What**: A session on modeling metro optical networks built from coherent transceivers and per-lambda switching — i.e., treating the optical layer as a planned, modeled system rather than a black box handed to a vendor. (from title only)
- **How**: No abstract published. Based on the title and the speaker's background in optical engineering and network automation, the likely content is link-engineering and margin modeling for coherent lambdas across ROADM/metro paths — reach vs. baud rate, launch power, filter penalties, and what a given lambda plan can actually carry — but the specific methodology (which modeling tools, which topology assumptions) could not be verified from the program.
- **Where applicable**: Broadly applicable to any operator or DC interconnect provider planning metro/regional coherent transport. May reference specific vendor coherent optics or a specific metro topology; cannot confirm from the program text.

### AWS expansion in Greece: AWS Local Zone in Athens and Design Patterns for Combining Local and Multi-Region Cloud Deployments

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/198/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/198/attachments/130/216/02.%20Andreas%20Kitsios%20-%20AWS%20expansion%20in%20Greece_%20AWS%20Local%20Zone%20in%20Athens%20and%20Design%20Patterns%20for%20Combining%20Local%20and%20Multi-Region%20Cloud%20Deployments.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Andreas Kitsios (AWS)

- **Why**: Local Zones are the most interesting edge-of-cloud primitive for latency-sensitive workloads that still need AWS API semantics — and an Athens Local Zone is directly relevant to anyone building or evaluating hybrid low-latency/multi-region architectures in SE Europe. Half the talk is architecture patterns, which is where the transferable value is.
- **What**: Two parts: the AWS footprint expansion in Greece (Local Zone in Athens) and, more usefully, design patterns for combining a Local Zone with multi-region deployments — when to place workloads locally vs. regionally, and how to architect the combination. (from title only; note the session is delivered in Greek per the event page)
- **How**: No abstract published. Local Zones are an established AWS product: a small metro footprint of AWS services connected to a parent region. The pattern portion presumably covers data gravity, latency budgets, and region/local-zone split of stateful vs. latency-sensitive tiers — inferable from the title but unverified.
- **Where applicable**: AWS-specific by construction; the patterns (latency-tiered placement, local processing with regional state) generalize to other edge-cloud products. Expect some AWS product advocacy — weigh the architecture content accordingly.

### Pharos AI Factory: Large Scale AI Infrastructures for SMEs, Research and Education

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/207/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Panos Louridas (affiliation not listed in program)

- **Why**: "AI factories" — national/GPU-cluster AI infrastructure programs, in Greece's case under the EU AI Factories initiative — are the newest thing showing up on NOG agendas, and this is the AI-infrastructure session of the program. It signals how AI training/inference capacity is being procured and operated at research-network scale, and what GRNET-class operators expect the network to support.
- **What**: The Pharos AI Factory: large-scale AI infrastructure intended to serve SMEs, research, and education rather than a single hyperscaler's internal workloads. (from title only)
- **How**: No abstract or slides published. Based on the title and public context around Pharos as Greece's AI-frastructure program, expect cluster architecture (GPU capacity, storage, orchestration) and the services/operating model for external users — but the specifics of the fabric or scheduling design could not be verified from the program.
- **Where applicable**: Specific to the Greek national/EU research-and-education context; useful as a case study of sovereign AI infrastructure operating models rather than as transferable engineering.

### Building Network Resilience in an Age of Fragile Systems: Operational Lessons for Greece

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/193/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Olena Lutsenko (RETN)

- **Why**: An international carrier's engineer presenting on fragility of physical systems and resilience lessons for a specific national market — exactly the kind of operational-experience talk that transfers: cable cuts, single points of failure, and what actually broke vs. what was assumed redundant. RETN operates pan-European transmission, so the lessons come from a real WAN.
- **What**: Operational lessons for building and running resilient network infrastructure in Greece, framed around systems being increasingly fragile. (from title only; slides are published on the event page)
- **How**: No abstract published. Likely themes inferable from the title and speaker: physical-route diversity (terrestrial vs. subsea paths into Greece), failure-mode analysis of recent incidents, and where diversity on paper turned out not to be diversity in practice. Unverified — treat the slides/video as the source of record.
- **Where applicable**: Framed for Greece/SE Europe but the failure-mode lessons (path diversity, restoration, dependency chains) generalize to any operator with regional interconnect. RETN-operator perspective, not vendor.

### Next-gen data management platform for Design-Driven Automation

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/192/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Wim Van Deun (Opsmill)

- **Why**: The "source of truth" problem is the central unsolved issue in network automation, and the trajectory from flat config-generation tools to structured data models with relationships and validation is where the field is going. This session is squarely in that space.
- **What**: A "next-gen data management platform" aimed at design-driven automation — managing the *data and design models* of a network, not just generating configs. (from title only)
- **How**: No abstract published. The title and speaker (Opsmill is the company behind Infrahub, an open-source graph-based data/source-of-truth platform for infrastructure automation) strongly suggest this is about a schema-driven data layer that captures intent, relationships, and validation, with automation consuming the model rather than hand-written templates — but the session's actual content and any results could not be verified from the program.
- **Where applicable**: General technique applicable to any automation program; note the speaker is the platform vendor's own, so expect product-anchored framing — evaluate the concepts against your own source-of-truth requirements rather than the demo.

### BGP-related software in the Debian ecosystem

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/197/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Marco d'Itri (Seeweb | DHH)

- **Why**: Anyone running BGP on Linux (border routers, route reflectors, looking glasses, MRT collectors) gets their FRR/BIRD/tooling from Debian or a derivative. The packaging layer determines what versions, patchsets, and upgrade paths you actually get — and the speaker is a longtime Debian developer who runs BGP in production, so this is practitioner-grounded, not a distro survey.
- **What**: A review of the BGP-related software available in Debian — daemons (FRR, BIRD and friends) and the supporting tooling ecosystem — and the state of packaging/maintenance for each. (from title only)
- **How**: No abstract published. Likely covers packaging status, release cadence vs. upstream, operational caveats for running border routing from distro packages, and gaps in the ecosystem; unverified from the program text.
- **Where applicable**: Debian/Ubuntu-family estates specifically; broadly useful to anyone considering distro-packaged BGP daemons versus vendor or containerized alternatives.

## Adjacent

### SCION: What Is It, Who’s Using It, and Why Should We Care?

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/196/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/196/attachments/136/224/11.%20Maria%20Souvalioti%20-%20SCION_%20What%20Is%20It,%20Who%E2%80%99s%20Using%20It,%20and%20Why%20Should%20We%20Care_.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Maria Souvalioti (NCSR Demokritos)

- **Why**: SCION is the most credible deployed alternative architecture for interdomain routing — path-aware, cryptographically verified paths with real production use (notably in Swiss finance) and growing research/education interest. For a PM whose work includes BGP internals and WAN interconnect, this is the "where could interdomain go" session.
- **What**: An introduction to SCION: what the architecture is, who is actually running it today, and why it matters — pitched at an operator audience rather than a research one. (from title only)
- **How**: No abstract published. General public context: SCION organizes the Internet into isolation domains with path discovery via authenticated beacons, giving endpoints path selection and strong origin/path authenticity by construction, which is what its production deployments (secure banking interconnect) exploit. The speaker's specific emphasis (Greek/regional applicability, deployment story) could not be verified.
- **Where applicable**: Not something to deploy this quarter; relevant as architecture intelligence for anyone whose product depends on the trust properties of interdomain paths.

### ASPA - Autonomous System Provider Authorisation

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/199/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Fernando de Peroy Rodriguez (RIPE NCC)

- **Why**: ASPA is the next piece of RPKI after ROA/Route Origin Validation, aimed at the class of attacks ROAs can't address: route leaks and AS-path manipulation. Deployment is now at the early-adopter stage, and RIPE NCC (the registry) is the right speaker for both the mechanics and the adoption state.
- **What**: What ASPA is (an RPKI object letting an AS cryptographically authorize its upstream providers), how BGP ASPA verification uses it to detect leaks and forged paths, and what operators need to do. (from title only)
- **How**: No abstract published. General public context: the ASPA object profile is standardized and ASPA-aware BGP verification is specified in SIDROPS work; the session presumably covers the object model, verification behavior, and rollout/adoption status — specifics unverified.
- **Where applicable**: Any AS with upstreams — i.e., everyone. Practical value scales with ecosystem adoption, which is exactly the kind of status update this talk should be checked for.

### One bad device, a hundred blocked neighbours: NAT pools on reputation lists

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/202/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Matej Pavelka (FLOWCUTTER)

- **Why**: A classic negative-externality problem in CGNAT: reputation/block lists and abuse-driven filtering operate per-IP, while carrier-grade NAT concentrates many subscribers behind each address — so one infected device gets a shared address burned for hundreds of neighbours. This affects customer-facing operations for any access network and increasingly for cloud/enterprise egress as well.
- **What**: An operational treatment of what happens when NAT pool addresses land on reputation lists, and how to handle it — detection, evidence, and remediation for shared-address abuse. (from title only)
- **How**: No abstract published. Presumably covers the failure mode and mitigation options (per-subscriber attribution via port logging/X-Forwarded-style evidence, working list operators, subscriber hygiene); unverified from the program.
- **Where applicable**: Any operator doing large-scale NAT (access networks, mobile). The reputation-list dynamics also generalize to any shared egress IPs.

### Colt updates – Network Expansion to Greece

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/195/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/195/attachments/131/217/03.%20Thomas%20Karakoulias%20-%20Colt%20updates%20%E2%80%93%20Network%20Expansion%20to%20Greece.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Thomas Karakoulias (Colt)

- **Why**: Carrier expansion updates are usually sales-adjacent, but the fact that a second major international carrier session (alongside RETN and AWS) centers on Greece reflects a real shift: Athens is positioning as a cloud/DC hub for SE Europe, which changes interconnect options and price dynamics for regional builds.
- **What**: A 10-minute update on Colt's network expansion into Greece — new footprint, POPs, and connectivity into the Greek market. (from title only)
- **How**: No abstract published; short vendor-carrier update slot, no methodology to summarize.
- **Where applicable**: Colt-specific and Greece-specific; useful as market intelligence, not as technique.

## Wildcard

### IPduh – Request for Comments

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/206/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

George Paitaris (IPduh)

- **Why**: Not a core-interest topic, but a grassroots, community-run IP intelligence/lookup service presenting a "request for comments" — asking operators what they actually need from IP/AS data tooling — is a good pulse-check on how the community wants address and topology data served, and occasionally these community tools quietly become infrastructure everyone leans on.
- **What**: A presentation of the IPduh service (long-running free IP/ASN lookup tooling) explicitly soliciting feedback from the operator community on its direction. (from title only)
- **How**: No abstract published; the "RFC" framing means the format is likely a short tour of current capabilities plus open Q&A on future development. Unverified.
- **Where applicable**: Anyone who occasionally needs quick IP/AS context lookups; niche, but zero-effort to evaluate.

## Themes

- **Greece as a connectivity and cloud hub**: AWS Local Zone in Athens, Colt's expansion, and a resilience talk aimed at Greece all in one program signal the market's buildout — relevant context for anyone planning SE-European footprint.
- **AI infrastructure arrives at the NOG**: a national-scale AI factory (Pharos) on a NOG agenda reflects AI clusters becoming general infrastructure that research networks and, soon, enterprises must operate and interconnect.
- **Hardening the interdomain trust layer**: ASPA (deployable, near-term) and SCION (architectural, longer-term) in the same afternoon capture both the incremental and radical answers to BGP's trust problems.
- **Physical-layer engineering is back on the program**: coherent lambda-switched metro modeling and a "fragile systems" resilience talk both treat the physical plant as a first-class engineering problem, not a procurement detail.
- **Automation grows a data backbone**: the "design-driven automation" session is the local instance of the industry-wide shift from config generation to modeled, validated source-of-truth platforms.
- **Program note**: this cycle's agenda published no abstracts, and one slot remained TBD at publish time — a reminder to check the slide/video archive (linked on each session page) rather than judge talks by title alone.
