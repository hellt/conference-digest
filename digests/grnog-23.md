<!--
conference: GRNOG 23 (Serafio City of Athens)
source_url: https://grnog.indico.nogalliance.org/event/14/
generated: 2026-12-07
registry_key: grnog-23
written_by: ToFaRev (zai-org/GLM-5.3)
-->

# GRNOG 23 (Serafio City of Athens)

*Note on sources: the GRNOG 23 program published titles and speakers only — no abstracts for any session — and one GRNET slot is still listed as "TBD" (excluded here). The talk pages add only schedule, language and slide availability, so the write-ups below are grounded in the titles, the speakers' known roles, and public knowledge of the topic; each is flagged accordingly. Slides for most sessions are already posted on the event pages, so treat this digest as a watch-list rather than a verdict.*

## Core

### Coherent Metro Optical Lambda-Switched Network Modeling

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/205/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/205/attachments/128/214/coherent-metro-optical-lambda-switched-network-modelling-blake-willis.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Blake Willis (L33 Networks)

- **Why**: Metro optical is where DC-interconnect traffic actually lives, and coherent pluggables (400G/800G ZR-class) plus wavelength switching have changed the economics of metro point-to-point transport. The hard practitioner problem is modeling whether a planned lightpath will close before you buy the line system — exactly the kind of physical-transport work this program otherwise lacks.
- **What**: An approach to modeling coherent, lambda-switched metro optical networks: treating the metro as a set of switched wavelengths on coherent DWDM and modeling the physical-layer constraints that decide capacity and reach (from title only — no abstract published).
- **How**: Expect per-lambda engineering over a modeled fiber plant — span loss, dispersion, OSNR budgets, ROADM/filter cascade penalties, and baud-rate/modulation trade-offs against the coherent DSP's capability — so that decisions like "which lambda at what rate over which spans" come from the model rather than rules of thumb.
- **Where applicable**: Metro/regional operators and DCI builders running coherent DWDM between sites. The modeling discipline is broadly applicable, but the answers are always specific to your fiber plant, line-system vendor and coherent DSP generation. 25-minute talk by a long-time optical practitioner.

### Pharos AI Factory: Large Scale AI Infrastructures for SMEs, Research and Education

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/207/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Panos Louridas

- **Why**: National-scale GPU infrastructure is arriving across Europe under the EU AI Factories push, and this is the Greek instance — the GPU-cluster-plus-fabric buildout, and the operating model for sharing it between research, education and SMEs rather than hyperscalers. Directly relevant to anyone planning or consuming shared AI infrastructure.
- **What**: An overview of the Pharos AI Factory — Greece's large-scale AI infrastructure offering for SMEs, research and education — its resources, and how it is positioned to serve communities that cannot build their own (from title only — no abstract published).
- **How**: Expect a description of the accelerator cluster and its supporting stack — compute, storage, and the high-speed networking that binds it — along with access and service models for research/education users and smaller companies.
- **Where applicable**: Research-and-education and SME context in Greece, but the GPU-cluster architecture and shared-access patterns are broadly relevant to anyone building or buying AI capacity. Caveat: no materials are posted for this session yet, so the 30-minute morning talk is the primary source.

### AWS expansion in Greece: AWS Local Zone in Athens and Design Patterns for Combining Local and Multi-Region Cloud Deployments

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/198/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/198/attachments/130/216/02.%20Andreas%20Kitsios%20-%20AWS%20expansion%20in%20Greece_%20AWS%20Local%20Zone%20in%20Athens%20and%20Design%20Patterns%20for%20Combining%20Local%20and%20Multi-Region%20Cloud%20Deployments.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Andreas Kitsios (AWS)

- **Why**: A Local Zone in Athens changes the latency and data-residency calculus for Greek workloads, and the design-patterns half of the talk — how to split an application between metro-local compute and full regions — is a hybrid/multi-region architecture question every cloud PM faces.
- **What**: AWS's footprint expansion into Greece — an AWS Local Zone in Athens — paired with design patterns for combining Local Zone deployments with multi-region cloud architectures (from title only — no abstract published).
- **How**: Local Zones place a slice of AWS compute, storage and services in metro proximity; expect patterns covering which latency-sensitive components belong in the Local Zone, what stays in a full region or on-premises/private cloud, state replication and DR between the two, and the interconnect between them.
- **Where applicable**: AWS-specific in detail, but the local-vs-region workload-splitting patterns transfer to any cloud with metro edge zones. Delivered by an AWS employee, so expect product-forward framing; note the talk is delivered in Greek (slides posted). Worth the slides even if you skip the live session.

### Building Network Resilience in an Age of Fragile Systems: Operational Lessons for Greece

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/193/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Olena Lutsenko (RETN)

- **Why**: The region has seen repeated cable damage and infrastructure fragility — Baltic, Black Sea, Eastern Mediterranean — and "operational lessons" from a pan-European carrier that has rerouted around real incidents is exactly the incident-driven, transferable content this PM's triage criteria favor.
- **What**: Operational lessons on building network resilience, framed for the Greek environment: what held, what broke, and what an operator should change before the next failure (from title only — no abstract published).
- **How**: Expect carrier-grade diversity engineering (physically diverse paths, multiple cable systems and entry points), detection and failover realities (how fast reroute actually happens), and the organizational side — monitoring, coordination, restoration.
- **Where applicable**: Backbone and interconnect operations; RETN-specific experience, but the lessons on diversity, failover and preparedness transfer to any operator with WAN/DCI dependencies. 25-minute talk, slides posted.

### Next-gen data management platform for Design-Driven Automation

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/192/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Wim Van Deun (Opsmill)

- **Why**: Network automation at scale collapses without a source of truth that goes beyond a device inventory; the current frontier is modeling designs and intent as data. That is squarely in the automation/config-management lane, and Opsmill (the company behind the open-source InfraHub platform) is one of the newer entrants challenging the NetBox-style inventory model.
- **What**: A next-generation data-management platform for design-driven network automation — where network designs (topologies, addressing, services) live as data objects that drive generated configurations (from title only — no abstract published).
- **How**: Expect a graph-based source of truth in which design/intent objects and their relationships are stored, validated and versioned, with automation consuming the graph to render device configurations — versus the older pattern of templating directly against a flat inventory.
- **Where applicable**: Network automation programs of any size. The design-driven data-modeling pattern is vendor-neutral and transferable; the platform demo is Opsmill's own, so treat the product-specific parts accordingly. 25-minute talk, slides posted.

## Adjacent

### ASPA - Autonomous System Provider Authorisation

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/199/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Fernando de Peroy Rodriguez (RIPE NCC)

- **Why**: Route leaks and path forgery are not solved by RPKI ROV alone, and ASPA is the next RPKI-based mechanism moving through the IETF SIDROPS work with registry support arriving. For an operator who has already done ROV, this is the natural next item on the routing-security roadmap.
- **What**: An introduction to ASPA — an RPKI object type that lets an AS cryptographically declare its provider ASes, enabling validation of upstream AS_PATH segments to catch route leaks and unauthorized paths (from title only — no abstract published).
- **How**: ASPA objects are signed in the RPKI and consumed by validators checking that each AS in a received route's path is authorized by its customer to be a provider; expect coverage of how to publish ASPAs through RIPE NCC, what validators do with them today, and current adoption.
- **Where applicable**: Any BGP-speaking operator; protection only materializes as both publication and validation spread through the ecosystem, so this is a track-and-prepare item rather than a deploy-today one. 25-minute talk, slides posted.

### BGP-related software in the Debian ecosystem

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/197/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Marco d'Itri (Seeweb | DHH)

- **Why**: A large share of route servers, route reflectors and automation containers start life as a Debian-family image; which BGP daemon you get from apt, in which version and with what maintenance cadence quietly shapes what you can safely run. Marco d'Itri is a long-time Debian maintainer of exactly this software — an authoritative voice on the supply chain.
- **What**: A survey of BGP-related software in Debian — daemons such as BIRD and FRR, plus libraries and tooling — covering packaging status, version currency versus upstream, and the operational implications (from title only — no abstract published).
- **How**: Expect a maintainer's-eye tour: what's in stable versus backports, how updates flow, security-support timelines, and how to choose between the available daemons for production use.
- **Where applicable**: Anyone running BGP on Debian/Ubuntu-family hosts or container images; version detail is Debian-specific but the package-lifecycle lesson applies to any distro-driven control-plane deployment. 25-minute talk, slides posted.

### One bad device, a hundred blocked neighbours: NAT pools on reputation lists

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/202/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Matej Pavelka (FLOWCUTTER)

- **Why**: CGNAT makes hundreds of subscribers share one address, so a single compromised device can land the whole pool on reputation/block lists — a shared-infrastructure externality that hits operators of any size and connects directly to the IPv6 attribution argument.
- **What**: An examination of how NAT pool addresses end up on reputation lists because of individual misbehaving devices, the collateral damage to the other subscribers behind the same NAT, and what to do about it (from title only — no abstract published).
- **How**: Expect analysis of how reputation systems treat shared CGNAT address space, detection of the offending subscriber inside a pool, remediation with list operators, and mitigation design — pool segmentation, abuse handling, and steering traffic toward IPv6 where per-subscriber addressing restores attribution.
- **Where applicable**: Any ISP or enterprise doing large-scale NAT; the reputation-list dynamics are universal, while mitigation economics depend on your subscriber base and exposure. 25-minute talk, slides posted.

## Wildcard

### SCION: What Is It, Who's Using It, and Why Should We Care?

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/196/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/196/attachments/136/224/11.%20Maria%20Souvalioti%20-%20SCION_%20What%20Is%20It,%20Who%E2%80%99s%20Using%20It,%20and%20Why%20Should%20We%20Care_.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Maria Souvalioti (NCSR Demokritos)

- **Why**: SCION is the most credible clean-slate next-generation internet architecture with real deployments — banking and critical-infrastructure networks, research testbeds — and it is starting to appear in national/sovereign infrastructure discussions. This is a "where the field might be heading" item, not something you deploy this quarter.
- **What**: An explainer of SCION — path-aware inter-domain networking with built-in multipath failover, per-packet path control and cryptographically authenticated paths — who is actually running it today, and why a regional operator should care (from title only — no abstract published).
- **How**: SCION organizes the internetwork into isolation domains; path-construction beacons build path segments that endpoints assemble into authenticated end-to-end paths they can switch per packet — giving fast failover and verified routing without relying on the legacy BGP trust model.
- **Where applicable**: Currently greenfield/critical-infrastructure islands rather than a drop-in Internet replacement; near-term relevance for a regional operator is strategic (interconnect federations, critical-services overlays). The academic speaker (NCSR Demokritos) suggests an accessible, non-evangelistic introduction. 30 minutes including Q&A, slides posted.

## Themes

- **Resilience and trust as the through-line**: SCION, ASPA and the RETN resilience talk collectively respond to the "age of fragile systems" — operators are looking for verifiable routing, path control, and hard-won lessons in surviving physical infrastructure damage.
- **A capacity and sovereignty wave in Greece**: an AWS Local Zone in Athens, a national AI Factory (Pharos), and carrier expansion all landing at once — the network layer (optics, interconnect, automation) has to keep pace with new cloud and AI footprints.
- **Physical-layer fundamentals still headline NOGs**: the deepest technical talk in the program is coherent metro optical modeling, a reminder that DCI/WAN transport engineering underpins both cloud edge buildouts and AI factories.
- **Automation is shifting from inventory to data models**: the design-driven automation talk reflects the industry move from "source of truth as a device list" to "source of truth as a graph of designs and intent."
- **Operational hygiene rounds out the program**: CGNAT pool reputation and distro packaging of routing daemons are the bread-and-butter concerns of the regional NOG audience — shared-address externalities and software supply chains for the network stack.
