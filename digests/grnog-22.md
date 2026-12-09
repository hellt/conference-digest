<!--
conference: GRNOG 22 (Serafio City of Athens)
source_url: https://grnog.indico.nogalliance.org/event/14/
generated: 2026-12-07
registry_key: grnog-22
written_by: ToFaRev (zai-org/GLM-5.3)
-->

# GRNOG 22 (Serafio City of Athens)

A one-day, single-track regional NOG program. A caution up front: **no abstracts are published for any session in this program**, and the session pages (fetched where available) add nothing beyond schedule times, language, and slide-deck links. Every write-up below is therefore grounded in the title and speaker affiliation only — treat each as a "worth attending / worth watching the recording" signal rather than a substantiated summary, and adjust weight accordingly. Sessions not selected (Colt's Greece expansion update, the City of Athens municipal infrastructure overview, an IPduh open "Request for Comments" slot, and a GRNET TBD placeholder) were dropped as indeterminate, operator-update-shaped, or with no public substance signal.

## Core

### Coherent Metro Optical Lambda-Switched Network Modeling

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/205/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/205/attachments/128/214/coherent-metro-optical-lambda-switched-network-modelling-blake-willis.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Blake Willis (L33 Networks)

- **Why**: This is the session squarely in the PM's physical DC/WAN wheelhouse. Coherent optics in metro-range networks and lambda-level (wavelength) switching are now the default building blocks for metro DC interconnect and private-fabric builds, and *modeling* them — as opposed to just deploying them — is where capacity and design mistakes get made or avoided.
- **What**: From the title, a treatment of how to model coherent metro optical networks built on lambda switching — i.e., point-to-point coherent wavelengths with reconfigurable optical add-drop rather than fixed transponder-to-transponder links. The speaker is a long-time operator/consultant in the optical and IP space, so expect a practitioner's model rather than a vendor datasheet. (no abstract published — from title and speaker only)
- **How**: Not verifiable from the program. Likely covers the physical-layer parameters that dominate metro coherent design — reach vs. modulation order,ROADM/lambda-path constraints, and the cost/complexity tradeoffs of switching at the wavelength layer vs. building a larger routed fabric — but the actual mechanism is in the slides, which are posted on the session page.
- **Where applicable**: Broadly applicable to anyone building or buying metro DC-to-DC, DC-to-POP, or campus interconnect capacity. Metro-reach coherent (80–120 km-class) is a distinct engineering regime from long-haul; conclusions will be most transferable within that regime. English-language session, 25 minutes.

### AWS expansion in Greece: AWS Local Zone in Athens and Design Patterns for Combining Local and Multi-Region Cloud Deployments

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/198/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/198/attachments/130/216/02.%20Andreas%20Kitsios%20-%20AWS%20expansion%20in%20Greece_%20AWS%20Local%20Zone%20in%20Athens%20and%20Design%20Patterns%20for%20Combining%20Local%20and%20Multi-Region%20Cloud%20Deployments.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Andreas Kitsios (AWS)

- **Why**: The Athens Local Zone is a concrete datapoint on how hyperscalers are extending low-latency cloud capacity into mid-sized regional markets — directly relevant to cloud infrastructure planning for any workload with data-locality or latency constraints. The second half of the title, on combining Local Zone and multi-region deployments, is the more transferable part.
- **What**: Two-part talk: the arrival of an AWS Local Zone in Athens (new regional capacity for Greece and the broader area), and design patterns for architectures that mix that local, low-latency edge capacity with primary multi-region deployments. As an AWS-employee session, expect an AWS-shaped framing of the problem. (no abstract published — from title and speaker only)
- **How**: Not verifiable from the program. The pattern space this class of talk usually covers: placing latency-sensitive or data-residency-bound components in the Local Zone while keeping stateful/core services in Regions, and the networking, identity, and failover implications of that split — but confirm against the slides or recording.
- **Where applicable**: The Local Zone specifics are inherently AWS- and Athens-specific. The hybrid local-edge + multi-region-core pattern generalizes to any provider's edge/zonal offerings. Note: the session page lists the language as Greek, which matters for the recording.

### Pharos AI Factory: Large Scale AI Infrastructures for SMEs, Research and Education

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/207/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Panos Louridas (no affiliation published in the program)

- **Why**: National/European "AI factory" build-outs are the newest large-scale GPU-cluster consumers, and this one is explicitly aimed at making accelerator capacity usable outside hyperscalers — the exact "AI infrastructure for everyone else" problem space the PM tracks. The Greek/European R&E context also means it will be built on Ethernet-based fabrics and multi-tenant sharing rather than a single hyperscaler stack.
- **What**: An overview of the Pharos AI factory — a large-scale AI infrastructure program intended to serve SMEs, research, and education. Expect: what is being built (GPU/accelerator capacity and its supporting fabric), how access and multi-tenancy across very different user communities is being structured, and the operational model for serving them. (no abstract published — from title and speaker only)
- **How**: Not verifiable from the program; the session has no posted materials yet. The "how" that matters — cluster scale, interconnect choices, scheduling and tenancy model — will be in the talk itself.
- **Where applicable**: Strongly relevant to national-scale / NREN-style AI infrastructure programs across Europe, many of which share funding and architecture constraints. Not a hyperscaler training-cluster case study; treat results and lessons as scoped to shared, multi-tenant research infrastructure. English-language session, 30 minutes.

### BGP-related software in the Debian ecosystem

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/197/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Marco d'Itri (Seeweb | DHH)

- **Why**: The PM's BGP interest is operational, and for a large share of the fleet the BGP daemon is whatever the distro ships. This is a talk by a long-time Debian developer and hosting-operator about that packaging layer — the practical surface where features, versions, security support, and operational reality intersect.
- **What**: A survey of BGP-related software as it exists in Debian — which daemons are packaged, their maturity, packaging/release dynamics, and what that means for running BGP on Debian-based infrastructure. Slide deck is posted on the session page. (no abstract published — from title and speaker only)
- **How**: Not verifiable from the program. Expect coverage of the packaged routing daemons (the FRR/BIRD/exa-family ecosystem), versioning and support timelines in Debian stable, and the operational tradeoffs of distro packages vs. vendor/upstream builds — confirm against the slides.
- **Where applicable**: Broadly applicable to any operator running BGP on Debian-family systems; the packaging-versus-upstream conclusions transfer to other distros in spirit. English-language session, 25 minutes.

### Next-gen data management platform for Design-Driven Automation

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/192/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Wim Van Deun (Opsmill)

- **Why**: Network automation at scale has converged on the recognition that the hard problem is data (a trustworthy, modelled source of truth for the *design* of the network), not config templates. This sits directly on the PM's automation interest — with the caveat that it is a vendor talk.
- **What**: Opsmill (the company behind the open-source Infrahub graph/network data platform) presenting its approach to a "next-generation" network data-management platform and the concept of design-driven automation: automating from an explicit model of intended design rather than from device configuration. (no abstract published — from title and speaker only; the vendor's product line is stated from public knowledge of the speaker's employer)
- **How**: Not verifiable from the program. The general mechanism this class of platform uses: a central graph/store of network intent, design objects, and device data, with validation and change automation driven from that model — but weigh the specifics against the posted slides, since this is the vendor describing its own product.
- **Where applicable**: The underlying pattern (design data as the source of truth for automation) is generally applicable; the product-specific claims are not neutral and should be treated as a vendor pitch until checked against the slides or one's own evaluation. English-language session, 25 minutes.

## Adjacent

### Building Network Resilience in an Age of Fragile Systems: Operational Lessons for Greece

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/193/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Olena Lutsenko (RETN)

- **Why**: Cable cuts, GPS/GNSS disruption, and infrastructure-level fragility are now recurring operational events in Europe, and Greece sits on fiber corridors (Balkans–Italy–Asia) where those lessons land hard. Operational resilience postmortems transfer across environments better than almost any other talk type.
- **What**: An operational take — from a major European transit/backbone operator — on hardening network resilience, framed around recent fragility events and what they imply for Greek and regional connectivity. (no abstract published — from title and speaker only)
- **How**: Not verifiable from the program. Expect the standard (but valuable) resilience toolkit as applied to a specific geography: physical-path diversity and its failure modes, the gap between logical and physical diversity, timing/GNSS dependencies, and operational drills — confirm against the posted slides.
- **Where applicable**: The lessons are RETN-network- and Greece/region-specific in their details, but the resilience principles (diversity verification, shared-risk discovery, failover behavior under real events) transfer to any operator. English-language session, 25 minutes.

### One bad device, a hundred blocked neighbours: NAT pools on reputation lists

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/202/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Matej Pavelka (FLOWCUTTER)

- **Why**: A sharp, named operational failure mode: under CGNAT/shared NAT pools, one abusive device gets *pool addresses* onto reputation and block lists, and every other customer behind the pool inherits the block. Anyone operating shared egress — CGNAT, egress NAT in cloud/K8s environments, corporate proxies — has this problem or will.
- **What**: A practitioner talk on how NAT pool addresses end up on IP reputation lists, the collateral damage to innocent neighbours sharing the pool, and presumably what to do about it — detection, remediation, and working with blocklist operators. (no abstract published — from title and speaker only)
- **How**: Not verifiable from the program. The mechanism follows directly from the title: reputation systems keyed to IPs, shared IPs from carrier-grade NAT, and the resulting reputational externality — one subscriber's abuse poisoning the pool for everyone. The speaker's company (FlowCutter) operates in the abuse-detection/flow space, so expect tooling-grounded content.
- **Where applicable**: Broadly applicable wherever egress IPs are shared across tenants/users — ISPs with CGNAT, but structurally the same issue for shared NAT in enterprise/cloud egress and multi-tenant platforms. The blocklist-side dynamics are specific to which reputation lists an operator's traffic touches. English-language session, 25 minutes.

### ASPA - Autonomous System Provider Authorisation

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/199/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Fernando de Peroy Rodriguez (RIPE NCC)

- **Why**: ASPA is the next deployable piece of RPKI-based routing security after ROAs — it lets an AS cryptographically authorize its upstream providers, enabling detection of route leaks and some classes of hijack at the BGP validation layer. It's where the BGP-security conversation is moving, and registry-side sessions are where deployment mechanics get explained.
- **What**: A RIPE NCC talk on ASPA — what Autonomous System Provider Authorisation is, how it fits into the RPKI and BGP route-leak-prevention ecosystem, and (given the RIPE NCC speaker) how operators in the region register and use ASPA objects. (no abstract published — from title and speaker only)
- **How**: Not verifiable from the program. The mechanism per the title and standards context: ASPA objects in the RPKI assert an AS's authorized providers, and validators use them to detect and reject invalid AS paths (notably leaks) — a complement to ROA-based origin validation. Confirm specifics against the posted slides.
- **Where applicable**: Generally applicable to any BGP operator; the RIPE NCC framing focuses on the RIPE service region's registration tooling. Adoption is early, so the practical value depends on how much of your upstream/downstream ecosystem validates. English-language session, 25 minutes.

## Wildcard

### SCION: What Is It, Who’s Using It, and Why Should We Care?

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/196/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/196/attachments/136/224/11.%20Maria%20Souvalioti%20-%20SCION_%20What%20Is%20It,%20Who%E2%80%99s%20Using%20It,%20and%20Why%20Should%20We%20Care_.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Maria Souvalioti (NCSR Demokritos)

- **Why**: Not a day-to-day tool for the PM's stack, but SCION is the most credible deployed alternative Internet architecture — path-aware, inter-domain routing with built-in trust and availability properties — and it has crossed from academia into real production (critical-infrastructure and finance networks, plus standardization activity in the IRTF). A "who's actually using it" survey is exactly the signal worth catching early.
- **What**: An introduction and status report on SCION — what the architecture is, who is deploying it today, and why a regional operator should pay attention. The speaker is from NCSR Demokritos, Greece's largest research center, which suggests a research/European-infrastructure angle on adoption. (no abstract published — from title and speaker only)
- **How**: Not verifiable from the program. From the architecture's public design: SCION gives endpoints knowledge of and choice among network paths with cryptographic authorization at the AS level, rather than the opaque BGP path of today's Internet — a structural change to inter-domain routing and trust rather than an incremental protocol tweak.
- **Where applicable**: Deployment today is niche (specialized networks needing strong availability/authority guarantees), and nothing here changes the PM's datacenter or cloud operations this cycle. Its value is directional: as an indicator of where inter-domain architecture, path awareness, and route-authorization-by-construction are heading, and of whether a Greek/European research footprint is forming around it. English-language session, 20 minutes.

## Themes

- **Greece is in an infrastructure build-out moment.** An AWS Local Zone in Athens, a national-scale AI factory, metro optical modeling, and carrier expansion (Colt) all on one day's program signals real regional capacity and interconnect growth — and a corresponding need for local design and automation practice.
- **AI capacity is diffusing beyond hyperscalers.** Pharos is the "AI factory for SMEs and research" pattern: shared, multi-tenant accelerator infrastructure at national scale. This is the demand side that will shape Ethernet-based AI fabrics, GPU scheduling, and multi-tenant isolation for the next several years.
- **Routing security is moving past origin validation.** ASPA (provider authorization) is the active next step after ROAs, and it's being socialized at NOGs — a sign the inter-domain security conversation is operationalizing, not just academic.
- **Reputation and resilience are physical-layer and shared-resource problems.** Two talks frame fragility concretely: fragile physical systems (cables, timing) and fragile shared addresses (NAT pools on blocklists). Both are operational failure modes that only surface post-deployment and transfer across operators.
- **Automation's center of gravity is data, not config.** The Opsmill session reflects the industry-wide shift from config generation to modelled design data as the source of truth — though this program's instance of it is a vendor telling its own story.
- **A thin-meta-data program.** Almost nothing here published an abstract, and several sessions had no materials at posting time. The recordings (GRNOG's YouTube archive) will be the real source for verifying which of these talks deliver.
