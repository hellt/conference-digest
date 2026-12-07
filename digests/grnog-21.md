<!--
conference: GRNOG 21 (Serafio City of Athens)
source_url: https://grnog.indico.nogalliance.org/event/14/
generated: 2026-12-07
registry_key: grnog-21
written_by: ToFaRev (zai-org/GLM-5.3)
-->

# GRNOG 21 (Serafio City of Athens)

*A note on sourcing: the program published no abstracts for any session — titles and speakers only. The conference site's per-talk pages were fetched and confirmed the schedule, languages, and slide availability, but contain no descriptions. Every write-up below is therefore grounded in the title, the speaker's known affiliation, and the session metadata; none of it could be validated against an abstract or paper, so treat each What/How as a reading of the title rather than a summary of verified content. One program item, "GRNET TBD," has no title, speaker, or description and is not selectable.*

## Core

### SCION: What Is It, Who’s Using It, and Why Should We Care?

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/196/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/196/attachments/136/224/11.%20Maria%20Souvalioti%20-%20SCION_%20What%20Is%20It,%20Who%E2%80%99s%20Using%20It,%20and%20Why%20Should%20We%20Care_.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Maria Souvalioti (NCSR Demokritos)

- **Why**: SCION is the most credible currently-deployed proposal for path-aware inter-domain networking, and the "who's using it" question matters: it has moved from ETH Zurich research into production deployments (notably in banking/finance and exchanges in Switzerland, plus testbeds elsewhere). For anyone whose core work includes BGP and WAN interconnect, this is the main live alternative architecture to today's BGP-based routing.
- **What**: A 20-minute overview talk introducing SCION, its current adoption, and its relevance to operators (from title only). Expect an introductory framing rather than new results.
- **How**: SCION (as covered by talks of this kind) organizes the Internet into isolation domains and allows endpoints to select from authenticated, path-aware routes rather than following a single BGP-computed path — giving verified path control and built-in protection against route hijacking. The speaker's research institute (NCSR Demokritos) is active in SCION research in Greece.
- **Where applicable**: Broadly applicable as architecture knowledge; nothing here appears tied to a specific operator's setup. The value is in the adoption status ("who's using it") — worth attending to gauge whether SCION is graduating from research to something a network PM should track in roadmaps.

### Building Network Resilience in an Age of Fragile Systems: Operational Lessons for Greece

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/193/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Olena Lutsenko (RETN)

- **Why**: A resilience talk from a pan-European transit carrier (RETN) focused on the Greek market, coming in an era of repeated physical and geopolitical disruptions to infrastructure. Operational lessons from a real carrier — diversity, restoration, failure modes — transfer across environments in a way product talks don't.
- **What**: Operational lessons on building network resilience, with Greece as the case study (from title only). Slides are published on the event site, so substance can be checked directly.
- **How**: Presumably carrier-style resilience engineering: physical path/route diversity, SPOF elimination in a country with constrained cable routes and island geography, and incident-driven hardening — but the specific mechanisms cannot be confirmed without the slides.
- **Where applicable**: RETN-specific operational experience in the Greek/Southeast-European market — the lessons are meant to transfer, but the specific constraints (Greek terrestrial and submarine cable geography) are regional.

### AWS expansion in Greece: AWS Local Zone in Athens and Design Patterns for Combining Local and Multi-Region Cloud Deployments

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/198/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/198/attachments/130/216/02.%20Andreas%20Kitsios%20-%20AWS%20expansion%20in%20Greece_%20AWS%20Local%20Zone%20in%20Athens%20and%20Design%20Patterns%20for%20Combining%20Local%20and%20Multi-Region%20Cloud%20Deployments.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Andreas Kitsios (AWS)

- **Why**: The new AWS Local Zone in Athens changes the practical calculus for low-latency cloud deployments in Greece — the difference between single-digit-millisecond local access and 20-40 ms to the nearest full region. The second half of the title — design patterns for combining Local Zone and multi-region deployments — is the part with transferable content for anyone running hybrid latency-sensitive + region-anchored architectures.
- **What**: A talk on the Athens Local Zone launch and design patterns for architectures that mix local edge capacity with full-region (and multi-region) deployments (from title only).
- **How**: Local Zones place a slice of AWS compute/storage near a metro area while remaining API-consistent with the parent region; typical patterns involve latency-critical tiers in the Local Zone with stateful/analytic tiers in regions — but the specific patterns presented are not verifiable from the title.
- **Where applicable**: AWS-specific, and vendor-delivered, so expect an adoption pitch rather than a neutral evaluation. Note also: per the event site, this session is delivered **in Greek**. Still relevant to anyone evaluating edge/local presence options for Greek workloads.

### One bad device, a hundred blocked neighbours: NAT pools on reputation lists

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/202/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Matej Pavelka (FLOWCUTTER)

- **Why**: Shared-egress reputation is a real, under-documented operational problem: when many subscribers share a small NAT pool, one compromised device can get the pool's addresses onto blocklists, and every neighbour inherits the block. This is the same class of problem as shared egress IPs in any multi-tenant cloud — collateral blocking at scale.
- **What**: An operational talk on how CGNAT/NAT pool addresses end up on reputation (block) lists and what that does to the hundred uninvolved customers behind the same addresses (from title only; slides are published on the event site).
- **How**: Presumably analysis of reputation-list dynamics for NAT pools — detection, remediation, delisting, and possibly pool sizing — but the specific method is not stated without the slides.
- **Where applicable**: Applies to any operator running CGNAT or shared egress addressing — consumer ISPs first, but the same failure mode hits any multi-tenant platform where tenants share egress IPs. Speaker is from FLOWCUTTER, a small independent operation, so expect practitioner experience rather than hyperscaler scale.

### Coherent Metro Optical Lambda-Switched Network Modeling

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/205/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/205/attachments/128/214/coherent-metro-optical-lambda-switched-network-modelling-blake-willis.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Blake Willis (L33 Networks)

- **Why**: Directly in the PM's core: coherent DWDM optics, lambda switching, and metro topology modeling. Blake Willis is a long-standing optical networking speaker (NANOG/peering circuit), which is a strong signal this is practitioner-grade rather than vendor deck. Modeling coherent reach versus cost in a lambda-switched metro is exactly the kind of work that informs DC/metro interconnect design.
- **What**: A modeling approach for coherent metro optical networks built on lambda switching rather than point-to-point transponder chains (from title only; slides are published on the event site).
- **How**: Coherent pluggables have made metro DWDM a design space (which line rate, which modulation, switched via ROADM/reconfigurable optical add-drop versus fixed spans) — modeling tools that answer "what does this topology actually cost and reach" are the contribution. Specifics of the model cannot be confirmed from the title.
- **Where applicable**: Metro optical transport generally — carriers, DC interconnect, and any operator building its own dark-fiber-based connectivity. The technique should be broadly applicable since it is about modeling, not a specific vendor's platform, but confirm against slides whether it assumes particular coherent speeds/standards.

### BGP-related software in the Debian ecosystem

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/197/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Marco d'Itri (Seeweb | DHH)

- **Why**: For anyone running Linux-based route reflectors, looking-glasses, automation hosts, or containerized BGP daemons, the packaging layer decides what you can actually deploy and at what quality. Marco d'Itri is a veteran Debian developer and the maintainer of the relevant packages, so this is a talk from the person who makes the software work in production distributions.
- **What**: A survey of BGP-related software (daemons, tooling) as packaged in Debian — what's available, how it's maintained, and its quirks (from title only; slides are published on the event site).
- **How**: Covers the BGP daemon landscape (FRR, BIRD, and predecessors) from a Debian packaging and lifecycle perspective — versions, support horizons, integration — rather than protocol internals.
- **Where applicable**: Broadly applicable to any operator using Debian/Ubuntu-family Linux for BGP. Speaker's day job is at hosting provider Seeweb/DHH, so expect real production context rather than an abstract packaging overview.

### Next-gen data management platform for Design-Driven Automation

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/192/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Wim Van Deun (Opsmill)

- **Why**: Network automation is bottlenecked less by scripting and more by source-of-truth data quality — schema, validation, relationships, drift. This talk targets exactly that layer, which is where the PM's automation interest lives.
- **What**: A talk on a next-generation data management platform intended to drive "design-driven" automation — managing the data that represents network design and intent, rather than just configs (from title only; slides are published on the event site).
- **How**: The expected mechanism is a graph-oriented source of truth with schema/validation at the data layer, from which automation is generated — but this cannot be confirmed from the title alone.
- **Where applicable**: Vendor caveat: the speaker is from Opsmill (maker of InfraHub), so treat this as a product-shaped session. The problem framing (data management for automation) is broadly applicable across any network automation stack; the proposed solution is tied to their platform. Worth watching the slides to extract the generalizable design lessons even if you skip the product.

### Pharos AI Factory: Large Scale AI Infrastructures for SMEs, Research and Education

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/207/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Panos Louridas

- **Why**: This is the Greek entry in the European "AI factory" wave — large-scale shared AI infrastructure aimed at SMEs, research, and education rather than hyperscalers. For a PM working on AI infrastructure and GPU cluster fabrics, a national-scale AI factory is a chance to see how the same problems (GPU capacity, fabric, scheduling, multi-tenancy across institutions) are being solved outside hyperscaler context.
- **What**: A talk on the Pharos AI Factory — building and running large-scale AI infrastructure to serve SMEs, research, and education (from title only; no slides posted yet at time of review).
- **How**: Unknown in detail from the title; the model implied is shared national AI infrastructure with allocation mechanisms serving heterogeneous users (research, education, SMEs) rather than a single tenant.
- **Where applicable**: Greece/EU research-infrastructure specific in its funding and governance, but the architectural problems (shared GPU cluster, multi-tenant access, national access network integration via GRNET-style NRENs) generalize. Speaker Panos Louridas is a well-known Greek software/infrastructure figure; expect an architecture-and-program overview rather than silicon-level detail.

### ASPA - Autonomous System Provider Authorisation

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/199/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Fernando de Peroy Rodriguez (RIPE NCC)

- **Why**: ASPA is the next step of RPKI-based routing security after ROAs: it lets an AS cryptographically attest which providers it buys transit from, enabling detection of route leaks and malicious-origin AS paths at the receiving end. For a PM whose core includes BGP operations, this is protocol-level work with direct operational impact.
- **What**: A talk by RIPE NCC on ASPA — presumably covering the object format, verification, and — critically — the registration/deployment side, since RIPE NCC runs the resource certification infrastructure for the region (from title only; slides are published on the event site).
- **How**: ASPA (Autonomous System Provider Authorization) is an RPKI-signed object listing an AS's authorized providers; BGP speakers performing ASPA verification can detect route leaks (announcements via unauthorized providers) and reject or downgrade them — complementing ROA-based origin validation, which only fixes the origin AS.
- **Where applicable**: Broadly applicable to any AS operator; the constraint is ecosystem adoption — verification only becomes useful as registrations accumulate, and support depends on implementation (e.g., FRR's support status). RIPE-region-focused in terms of registry tooling, but the protocol is IETF-standard.

## Adjacent

### Colt updates – Network Expansion to Greece

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/195/) · [Slides](https://grnog.indico.nogalliance.org/event/14/contributions/195/attachments/131/217/03.%20Thomas%20Karakoulias%20-%20Colt%20updates%20%E2%80%93%20Network%20Expansion%20to%20Greece.pptx) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

Thomas Karakoulias (Colt)

- **Why**: Changes the interconnection options in the Greek market — Colt is a major European enterprise/carrier network, and its expansion into Greece affects DC interconnect, enterprise connectivity, and transit choices available locally.
- **What**: A network expansion update — where Colt is extending into Greece, what services become available (from title only).
- **How**: Carrier expansion announcements; the mechanics are the network build itself.
- **Where applicable**: Org-specific and, per the event site, a short 10-minute slot including Q&A — signals a commercial update rather than a deep technical session. Relevant only if Greek interconnect options matter to your footprint; otherwise skim.

## Wildcard

### IPduh – Request for Comments

**Links:** [Abstract](https://grnog.indico.nogalliance.org/event/14/contributions/206/) · [Recording](https://www.youtube.com/watch?v=mMmSErFYNsY)

George Paitaris (IPduh)

- **Why**: IPduh is a long-running, independent, small-operator-built internet intelligence effort (free IP/address lookup and probing tools) — the antithesis of big-vendor tooling. A talk framed as a "Request for Comments" is the operator community's grassroots way of shaping shared infrastructure, and it's a useful counterweight to how IP intelligence is usually bought (commercial geolocation/reputation feeds).
- **What**: Unclear from the title — appears to be a presentation of the IPduh project's current state and an open solicitation of feedback on its direction (from title only; slides are published on the event site).
- **How**: Cannot be determined from the title without speculating.
- **Where applicable**: Community/NOG context; of practical interest if you consume or produce IP address intelligence. Caveat: with no published abstract, the actual scope is genuinely unknown — this pick is a bet that a grassroots tools talk is worth20 minutes, and the slides on the event site are the way to verify.

## Themes

- **A regional market being built out in real time**: AWS Local Zone in Athens, Colt's expansion, and the Pharos AI Factory together show Greece moving from transit-through territory to a place with local cloud, carrier, and AI capacity — the program is a snapshot of edge/AI-factory investment diffusing outward from hyperscaler cores.
- **National AI factories as a new infrastructure tier**: Pharos represents the EU's answer to GPU access — shared, publicly-anchored AI infrastructure for SMEs and research, which raises the same fabric/multi-tenancy design problems hyperscalers face, at a different scale.
- **Routing security moving past ROAs**: ASPA's presence at a small regional NOG signals that provider-authorization verification is now considered deployment-track, not research — the question shifts from "what is it" to "when do I register."
- **Physical resilience as a first-class topic**: A dedicated carrier talk on operational resilience for Greece reflects a period where cable cuts, outages, and infrastructure fragility are prominent concerns for regional operators.
- **Automation's bottleneck is data, not scripts**: The Opsmill session (and the industry current it rides) frames source-of-truth data modeling as the next automation frontier — though in this program it appears only in vendor-voiced form.
- **Meta-note on program transparency**: No session in this program published an abstract. The slide decks are all posted on the event site, so the primary material is available — but this digest's picks rest on titles, speakers, and affiliations, and should be re-checked against the slides or the GRNOG video archive before drawing conclusions. A GRNET session is still listed as "TBD" with no speaker or title.
