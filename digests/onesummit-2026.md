<!--
conference: ONE Summit Japan 2026
source_url: https://onesummit2026.sched.com/list/descriptions/
generated: 2026-12-15
registry_key: onesummit-2026
written_by: ToFaRev (zai-org/GLM-5.3)
-->

# ONE Summit Japan 2026

ONE Summit Japan 2026 (Linux Foundation Networking + Edge, Tokyo) is heavily weighted toward telco/RAN autonomy (OpenAN, A2A-T, OCUDU, NTN) and Physical AI at the edge. Below are the ~20 items that matter for a practitioner whose core is DC/WAN networking, cloud platforms, Kubernetes, and AI infrastructure. The RAN-heavy majority of the program is intentionally skipped, as are the OpenAN mini-summit slots (agenda links only, no abstracts).

## Core

### The Network at T−5 Minutes: Temporal State for Autonomous Operations - Shuva Jyoti Kar, Palo Alto Networks & Aditi Gupta, JioHotstar

**Links:** [Abstract](https://onesummit2026.sched.com/event/2Z3iN/the-network-at-t5-minutes-temporal-state-for-autonomous-operations-shuva-jyoti-kar-palo-alto-networks-aditi-gupta-jiohotstar)

Shuva Jyoti Kar, Principal Engineer, Palo Alto Networks; Aditi Gupta, Software Engineer II, JioHotstar

- **Why**: The correctness problem at the heart of agentic network operations: config, BGP state, topology, and telemetry arrive at different times, and naive "current state" assembly can describe a network that never existed. If you are building or evaluating AIOps agents, this is the foundational failure mode.
- **What**: A reproducible BGP incident (FRRouting + Containerlab) where delayed latency telemetry makes an agent blame and reset the healthy backup peer; then a versioned state manifest built from gNMI, OpenTelemetry, Kafka, and Apache Iceberg that binds every decision to config/route/topology/telemetry versions, supports point-in-time replay, and dictates when uncertainty forces read-only diagnosis or abstention (from abstract only).
- **How**: Event-time vs ingestion-time handling, ordering and late-data analysis, bounded point-in-time views over the versioned manifest — the goal is reproducible, auditable autonomous decisions, not atomic snapshots.
- **Where applicable**: Fully general technique for any telemetry-driven automation; the demo stack (FRR, Containerlab, gNMI, OTel, Kafka, Iceberg) is entirely open source and reproducible, so nothing is org-specific.

### No Signal Is Not Healthy: Safe Autonomous Networking During Telemetry Brownouts - Shuva Jyoti Kar, Palo Alto Networks & Aditi Gupta, JioHotstar

**Links:** [Abstract](https://onesummit2026.sched.com/event/2Z3iQ/no-signal-is-not-healthy-safe-autonomous-networking-during-telemetry-brownouts-shuva-jyoti-kar-palo-alto-networks-aditi-gupta-jiohotstar)

Shuva Jyoti Kar, Principal Engineer, Palo Alto Networks; Aditi Gupta, Software Engineer II, JioHotstar

- **Why**: The companion failure mode to temporal skew: partial observability. An agent that treats missing evidence as health will mutate a perfectly good peer. This is the safety-rail half of agentic NetOps.
- **What**: A reproduced BGP incident where collector backpressure (a cardinality spike saturating an OpenTelemetry Collector) causes a telemetry brownout; a comparison of a naive agent vs a guarded agent that detects partial observability; an "evidence contract" covering freshness, completeness, provenance, sampling, and delivery health; and a deterministic gate that selects bounded automation, more observation, read-only diagnosis, human approval, or abstention — and cannot be overridden by the model (from abstract only).
- **How**: Evidence requirements are built from collector self-telemetry plus cross-signal checks; the enforcement is an explicit deterministic gate, deliberately not an LLM "confidence score".
- **Where applicable**: General for any OTel-based pipeline feeding autonomous network tooling. Pairs directly with the T−5 Minutes talk — together they form the most rigorous agentic-NetOps safety methodology at this event.

### OperAID: Benchmarking LLM Agents for Autonomous 5G Core Fault Remediation on Kubernetes - Andreas Spanner & Klaus Raizer, Ericsson

**Links:** [Abstract](https://onesummit2026.sched.com/event/2Z3i8/operaid-benchmarking-llm-agents-for-autonomous-5g-core-fault-remediation-on-kubernetes-andreas-spanner-klaus-raizer-ericsson)

Andreas Spanner, Chief Architect, Red Hat; Klaus Raizer, Master Researcher, Ericsson Research; co-authors from Ericsson, Red Hat, UNICAMP

- **Why**: Rare for this conference: a rigorous, reproducible empirical evaluation of LLM agents doing real operations work, with success verified by execution rather than plausibility. This is the benchmark the "AI ops agent" space currently lacks.
- **What**: OperAID, an open-source testbed that injects faults into a live Open5GS deployment on a real Kubernetes cluster, lets an LLM agent investigate via kubectl-based tools, propose remediation commands, and scores success by whether the fix actually worked. Headline results: diagnostic tool access is the dominant success factor, lifting average success from 10.9% to 61.1%; a 3B-active-parameter open-weight model matches much larger models at a fraction of the cost (from abstract only).
- **How**: Tool-centric agent loop (kubectl-based inspection), real fault injection, execution-verified scoring, empirical comparison across open-weight models.
- **Where applicable**: The workload is 5G-core-specific (Open5GS), so absolute numbers are testbed-specific — but the methodology (fault-inject → tool-access → execute → verify) transfers directly to any Kubernetes-ops agent evaluation.

### 53 Years of Ethernet: Evolving with Open Standards for AI Infrastructure - Kapil Mehta & Frank Brockners, Cisco Systems

**Links:** [Abstract](https://onesummit2026.sched.com/event/2d0mn/53-years-of-ethernet-evolving-with-open-standards-for-ai-infrastructure-kapil-mehta-frank-brockners-cisco-systems) · [Slides](https://hosted-files.sched.co/onesummit2026/43/ONS%20Japan-26-53%20Years%20of%20Ethernet-%20Evolving%20with%20Open%20Standards%20for%20AI%20Infrastructure.pdf)

Kapil Mehta, Technical Leader, Cisco Systems; Frank Brockners, Distinguished Engineer, Cisco (LFN board member)

- **Why**: The definitive map of how Ethernet is being reinvented for AI datacenters across three standards fronts — directly the PM's networking-for-AI territory, and essential context for AI-fabric procurement and roadmap decisions.
- **What**: A survey and comparison of the open initiatives converging on a unified AI fabric: the Ultra Ethernet Consortium's UET spec 1.1 (released Oct 26, a Linux Foundation project), the SUE-T protocol from the UA Link initiative, and OCP's Ethernet for Scale-Up Networking (ESUN) work-stream, plus the LF/OCP/IEEE collaboration stitching them together — all against the workload requirements of deterministic behavior and low latency across scale-up and scale-out fabrics for tightly coupled accelerators/xPUs (from abstract only).
- **How**: Standards-landscape talk rather than a single technique: what each initiative covers, where they overlap or compete, and how they compose.
- **Where applicable**: Vendor-presented but standards-level with no single-operator dependency; useful as a neutral-ish orientation to UEC vs UA Link vs OCP for anyone planning AI cluster fabrics.

### From Kernel Module To DPU-Native: A Case Study in Offloading Storage Onto SmartNICs - Yash Bhatnagar & Tom Leibu IL, Nvidia

**Links:** [Abstract](https://onesummit2026.sched.com/event/2Z3io/from-kernel-module-to-dpu-native-a-case-study-in-offloading-storage-onto-smartnics-yash-bhatnagar-tom-leibu-il-nvidia) · [Slides](https://hosted-files.sched.co/onesummit2026/f6/From%20Kernel%20Module%20to%20DPU-Native.pdf)

Yash Bhatnagar, Senior Software Engineer, Nvidia; Tom Leibu, Team Leader, NVMesh Management, Nvidia

- **Why**: DPU/SmartNIC offload is core infrastructure territory, and this is a working, end-to-end case study of what "move work onto the DPU" actually costs and buys — not a roadmap slide.
- **What**: NVMesh, originally a Linux kernel module, now runs its storage client natively on NVIDIA BlueField DPUs: the host sees an ordinary NVMe drive while the DPU's cores do the distributed-storage work. The talk covers the operational case (isolation from host crashes, lifecycle decoupling from the host OS, freeing host CPU for real workloads), the enabling architecture, and the tradeoffs to weigh before adopting a similar approach (from abstract only).
- **How**: Storage client relocation from host kernel to DPU, presenting a standard NVMe device to the host while the DPU handles the distributed logic.
- **Where applicable**: NVIDIA-specific stack (BlueField + NVMesh), so product-specific — but the tradeoff framework (isolation, lifecycle, host CPU economics) generalizes to any DPU offload decision.

### Green AI Factory: More Tokens per Watt with Multi Cluster Controller with HAMi GPU Slicing - Kenji Shimizu, Midokura Japan

**Links:** [Abstract](https://onesummit2026.sched.com/event/2fG2A/green-ai-factory-more-tokens-per-watt-with-multi-cluster-controller-with-hami-gpu-slicing-kenji-shimizu-midokura-japan) · [Slides](https://hosted-files.sched.co/onesummit2026/5e/Green_AI_Factory_More_Tokens_per_Watt_video_OUT.pdf)

Kenji Shimizu, Senior Applied Research Scientist, Midokura Japan

- **Why**: Multi-cluster Kubernetes scheduling for AI workloads with energy as a first-class signal, plus vendor-neutral GPU slicing — squarely the intersection of the PM's K8s and GPU-infrastructure interests.
- **What**: A multi-datacenter AI workload router built from existing CNCF pieces: one CRD (`PlacementRequest`) covering fourteen workload types, scoring clusters on load, carbon, power, latency, and locality, routing batch to MultiKueue and services to Karmada. Key insight: in a busy fleet, utilization hardly differentiates clusters, but energy does — hence "tokens per watt" as the metric. On the sharing side, HAMi slices accelerators by memory and compute with per-tenant budgets, and the team upstreamed AMD Instinct support (per-pod memory limits, CU partitioning), demonstrating HAMi's device architecture carries across vendors (from abstract only).
- **How**: CRD-driven placement controller over MultiKueue/Karmada; HAMi device-plugin extension for per-vendor partitioning; live demo on five clusters.
- **Where applicable**: Composed entirely of open-source CNCF components, so broadly reusable for multi-cluster AI fleets; the AMD support is new/upstream, worth tracking for maturity.

### Secure Vendor Agnostic GPU Multi-Tenancy for Edge AI - Dan Mihai Dumitriu, Midokura (Sony Group)

**Links:** [Abstract](https://onesummit2026.sched.com/event/2Z3hD/secure-vendor-agnostic-gpu-multi-tenancy-for-edge-ai-dan-mihai-dumitriu-midokura-sony-group) · [Slides](https://hosted-files.sched.co/onesummit2026/2a/Midori_LF_ONE_Summit_Japan_2026_20min.pptx)

Dan Mihai Dumitriu, CTO, Midokura (Sony Group)

- **Why**: GPU sharing with real isolation between untrusted tenants is a problem most fleets wave away with MIG or time-slicing; this explains what each option actually enforces, with measured vLLM numbers and a disclosed attack.
- **What**: GPU slicing between mutually-untrusting containers where every limit is enforced in the gVisor sandbox — outside the tenant's reach — covering NVIDIA compute scheduling in time, AMD CU-mask partitioning in space, and per-tenant memory quotas presented to the container as a smaller device. Real vLLM inference runs under these limits with measured throughput, fairness, honest overheads, and a share-theft attack they found and closed (from abstract only).
- **How**: Enforcement moved out of the container (where library-based limiters can be switched off by the workload) into the gVisor sandbox layer; vendor-specific scheduling knobs abstracted behind one interface.
- **Where applicable**: Targets commodity/embedded GPUs without MIG — i.e., edge sites — but the isolation analysis and measured results are useful anywhere untrusted inference workloads share one card. Results are specific to their testbed GPUs.

### When AI Becomes the Network Operator: Intent Meets Ontology - Kunihiro Ishiguro, Hash-Set

**Links:** [Abstract](https://onesummit2026.sched.com/event/2Z3hw/when-ai-becomes-the-network-operator-intent-meets-ontology-kunihiro-ishiguro-hash-set) · [Slides](https://hosted-files.sched.co/onesummit2026/1f/ONE-Summit-2026-When-AI-Becomes-the-Network-Operator.pdf)

Kunihiro Ishiguro, CTO, Hash-Set (creator of GNU Zebra, the ancestor of Quagga and FRRouting)

- **Why**: The most credible demo of AI-agent-driven routing configuration at the event, from the person who wrote the routing stack involved. It shows the concrete shape of intent + MCP + agents for network config.
- **What**: zebra-rs, an open-source Rust routing stack with a native Model Context Protocol interface. From an eleven-router IS-IS/SR-MPLS backbone with no FlexAlgo config, the operator states one intent — "constrained traffic must never cross the trans-Pacific link" — and the AI agent reads a lightweight ontology of router regions, inspects live IS-IS topology and running config, generates an RFC 9350 FlexAlgo policy, assigns link affinities and algorithm-specific Prefix-SIDs, commits across the network, and verifies the resulting paths. A public demo is referenced in the abstract (from abstract only).
- **How**: Topology provides connectivity, ontology provides meaning, AI does the reasoning between business intent and device config, with verification closing the loop.
- **Where applicable**: IS-IS/SR-MPLS environment; early-stage demo work, but the MCP-native routing stack + ontology pattern is general and worth tracking as it matures.

### SONiC Workshop: New Routing Stack zebra-rs on SONiC - Kunihiro Ishiguro, Hash - Set

**Links:** [Abstract](https://onesummit2026.sched.com/event/2jx9T/sonic-workshop-new-routing-stack-zebra-rs-on-sonic-kunihiro-ishiguro-hash-set) · [Slides](https://hosted-files.sched.co/onesummit2026/b5/New%20routing%20stack%20zebra-rs%20on%20SONiC.pdf)

Kunihiro Ishiguro, CTO, Hash-Set

- **Why**: SONiC's routing architecture modernization from the FRR lineage — declarative, YANG-based, cloud-native management on the dominant open NOS. Core DC-switching territory.
- **What**: A two-stage plan to adopt zebra-rs as SONiC's routing stack. Stage one: in-place replacement of FRR, with native YANG-based configuration and commit/rollback semantics spanning L3, L2, and services (DHCP, DNS, VRRP, IPsec) — "kubectl apply for routers" with YAML. Stage two: native SAI API integration to cut the translation layers FRR-based pipelines need, simplifying the control-to-dataplane path and making graceful restart easier to implement (from abstract only).
- **How**: Declarative idempotent management model in the daemon itself; direct SAI integration instead of adaptation layers.
- **Where applicable**: Any SONiC deployment; note this is a proposed direction/roadmap rather than shipped production experience — but from an author with three decades of routing-stack credibility.

### SONiC Workshop: NSF Upgrade Validation Infrastructure, Thinesh V S & Mohamed Ismayil, Google

**Links:** [Abstract](https://onesummit2026.sched.com/event/2jxAW/sonic-workshop-nsf-upgrade-validation-infrastructure-thinesh-v-s-mohamed-ismayil-google) · [Slides](https://hosted-files.sched.co/onesummit2026/65/NSF%20Upgrade%20Validation%20Infrastructure.pdf)

Thinesh V S & Mohamed Ismayil, Google

- **Why**: How Google achieves negligible upgrade failure rates with zero packet loss on its SDN-enabled SONiC fleet — production validation practice that transfers to any large fabric, and the strongest ops-content in the SONiC workshop.
- **What**: The NSF (non-stop forwarding) test infrastructure behind Google's production SONiC upgrades: capture complex production routing states and replay them onto a testbed with dynamically generated traffic to verify uninterrupted forwarding during upgrade; component validators for switch software/hardware state (Syncd, P4RT, etc.); and probabilistic NSF injection into standard CI functional tests so a huge diversity of switch states gets exposed to upgrade paths early (from abstract only).
- **How**: Production state replay + traffic verification; per-component integrity validators; upgrade-path fuzzing baked into CI.
- **Where applicable**: Google-hyperscale-specific in scale, but the three techniques (state replay, component validation, probabilistic upgrade injection in CI) are directly adoptable in any DC fabric CI pipeline.

### SONiC Workshop: Zero-Touch Topology Assurance for SONiC - Sneha Singh & Balachandar Rajarathinam, Nokia

**Links:** [Abstract](https://onesummit2026.sched.com/event/2jxMs/sonic-workshop-zero-touch-topology-assurance-for-sonic-sneha-singh-balachandar-rajarathinam-nokia) · [Slides](https://hosted-files.sched.co/onesummit2026/d7/Zero-Touch%20Topology%20Assurance%20for%20SONiC.pdf)

Sneha Singh & Balachandar Rajarathinam, Nokia

- **Why**: Automates the least-glamorous, most error-prone part of DC turn-up — cabling and QoS validation — directly in the NOS, before BGP even peers. Cabling + rack turn-up automation is a core pain point this solves cheaply.
- **What**: `topovalid`, integrated into SONiC's existing lldp container with zero added overhead: it compares `TOPOLOGY_INTENT` in CONFIG_DB (ingested via ZTP) against the live `LLDP_NEIGH_TABLE` using Redis Pub/Sub, validates strict IEEE 802.1AB TLVs and Type 127 OUI extensions (chassis/port IDs, port description, VLAN, LAG membership, 802.3 MTU, DCBX TLVs for PFC/ETS audit), publishes results to STATE_DB, and triggers orchagent to administratively down mismatched links *before* BGP peering. The POC is an end-to-end prototype including ZTP ingestion, port-down enforcement, and OpenConfig gNMI telemetry (from abstract only).
- **How**: Intent-vs-reality matching over LLDP in the existing container, with enforcement via orchagent.
- **Where applicable**: SONiC-specific (POC status), but the design pattern — declare topology intent at ZTP time, validate against LLDP, quarantine mismatches pre-peering, and audit PFC/ETS config from DCBX — generalizes to any NOS with LLDP and an intent store.

### eBPF-Powered Agentic Network Steering: Dynamic L7 Traffic Allocation for Multi-Agent Swarms - Anmol Krishan Sachdeva & Ayo Salawu, Google

**Links:** [Abstract](https://onesummit2026.sched.com/event/2fG0S/ebpf-powered-agentic-network-steering-dynamic-l7-traffic-allocation-for-multi-agent-swarms-anmol-krishan-sachdeva-ayo-salawu-google) · [Slides](https://hosted-files.sched.co/onesummit2026/0a/eBPF-Powered%20Agentic%20Network%20Steering%20%28Revised%29%20%28updated%20Dec%2011%29.pdf)

Anmol Krishan Sachdeva, Staff Architect and Delivery Executive, Google; Ayo Salawu, Senior Software Engineer, Google

- **Why**: The exact stack the PM works on — eBPF + Kubernetes Gateway API + Envoy — applied to the newest workload class (multi-agent AI swarms) whose L7 traffic breaks static load balancing.
- **What**: An AI-native steering architecture: kernel-level eBPF fast-path interception of inter-agent traffic without sidecars (socket-map bypassing to cut TCP latency on intra-node hops), plus an L7 routing layer that evaluates live queue depth and model context-window saturation and dynamically steers requests to underutilized agent endpoints. Claims a multi-agent swarm moving from severe queue bottlenecks to balanced, low-latency execution on standard Kubernetes (from abstract only).
- **How**: eBPF socket-level interception for the fast path; Gateway API + Envoy for L7 allocation driven by endpoint state (queue depth, context saturation) rather than static hashing.
- **Where applicable**: Standard Kubernetes, open-source components, broadly applicable — but the abstract gives no quantitative results, and the speakers are architect/consulting roles, so treat the outcome claims as demo-level until the numbers are seen.

### Keynote: Lessons from Moving a Live Mobile Network to Kubernetes - Ryota Mibu, General Manager, Cloud Platform Department, Rakuten Mobile, Inc.

**Links:** [Abstract](https://onesummit2026.sched.com/event/2e2Cx/keynote-lessons-from-moving-a-live-mobile-network-to-kubernetes-ryota-mibu-general-manager-cloud-platform-department-rakuten-mobile-inc)

Ryota Mibu, General Manager, Cloud Platform Department, Rakuten Mobile, Inc. (former OpenStack/OPNFV contributor)

- **Why**: Five years of running a production mobile network on an on-prem Kubernetes platform — the platform-ownership lessons ("integration, stabilization and performance tuning stopped coming with the product; they became ours") are exactly what any private-cloud platform team lives through.
- **What**: The Rakuten Mobile story of leaving vertically integrated systems for a shared platform across five years and 5.9x server growth on a very live network: what broke, what organizational capability they had to build, and the operating habits that let them change faster than before. Explicitly framed as transferable to on-prem operators in any industry (from abstract only).
- **How**: Operations-culture and platform-engineering narrative rather than a specific mechanism — expect org design, ownership boundaries, and stabilization practice.
- **Where applicable**: Rakuten-mobile-specific deployment, keynote depth (no paper), but the lesson set generalizes to any private cloud platform at scale.

## Adjacent

### We Measured Server-Side Post-Quantum Readiness Across Cloud Native Data Planes. One Was Missing - Sea Jung, Kakaopay Insurance

**Links:** [Abstract](https://onesummit2026.sched.com/event/2Z3iH/we-measured-server-side-post-quantum-readiness-across-cloud-native-data-planes-one-was-missing-sea-jung-kakaopay-insurance) · [Slides](https://hosted-files.sched.co/onesummit2026/60/seajung-onesummit-2026.pdf)

Sea Jung, DevOps Engineer, Kakaopay Insurance

- **Why**: An empirical, immediately actionable finding about the K8s data planes the PM operates: client defaults (Chrome, Go 1.24, OpenSSL 3.5) have already switched to PQ hybrid key exchange, so the server side now decides quantum resistance.
- **What**: Identical TLS listeners stood up on official images of nginx, HAProxy, Caddy, Traefik, Envoy, and agentgateway, tested across four client configurations. Five of six negotiated X25519MLKEM768 with zero configuration (inherited from OpenSSL/Go/aws-lc-rs defaults). The exception: Envoy downgrades PQ-first clients to X25519 and fails PQ-only handshakes — BoringSSL supports PQ, so a single `ecdh_curves` line enables it, but it is off by default. Since Istio, Envoy Gateway, and Contour all sit on Envoy, the widest mesh footprint runs the furthest-behind default (from abstract only).
- **How**: Direct negotiation measurement with a public harness, plus a 15-minute audit procedure using only `openssl s_client` and containers; upstream issues filed.
- **Where applicable**: Broadly applicable to any service-mesh/gateway deployment; the fix is one line, the check is 15 minutes — do this on your own stack.

### Remote Mount or Replicate? Designing the Edge-to-Cloud Data Path for Physical AI - Rui Su, Juicedata Inc.

**Links:** [Abstract](https://onesummit2026.sched.com/event/2ePHO/remote-mount-or-replicate-designing-the-edge-to-cloud-data-path-for-physical-ai-rui-su-juicedata-inc) · [Slides](https://hosted-files.sched.co/onesummit2026/fa/physical-ai-data-path-en.pdf)

Rui Su, Co-founder, Juicedata Inc. (JuiceFS)

- **Why**: Physical-AI pipelines (robots, industrial systems) need a deliberate edge-to-cloud data-path strategy; this gives a framework for deciding rather than a default. Relevant to anyone moving AI training/replay data across a WAN.
- **What**: A comparison of three open data-path patterns — local-first capture with async replication, remote shared-file access with client caching, and object-native access with dataset manifests — analyzed against small-file metadata load, WAN latency/loss, consistency, limited edge capacity, data reuse, and recovery requirements. JuiceFS Community Edition serves as one reproducible implementation of the shared-file pattern, explicitly not pitched as the universal answer. Attendees leave with a decision matrix and test plan (from abstract only).
- **How**: Pattern comparison driven by workload characteristics; reproducible OSS implementations.
- **Where applicable**: General edge-to-cloud data-path design; vendor co-founder presenting but structured around a decision matrix with an honest "where remote mounts fail" section.

### Cloud Native Configuration for Yang Based Devices - The SDC Project - Gergely Csatari, Nokia

**Links:** [Abstract](https://onesummit2026.sched.com/event/2Z3h7/cloud-native-configuration-for-yang-based-devices-the-sdc-project-gergely-csatari-nokia) · [Slides](https://hosted-files.sched.co/onesummit2026/9b/Cloud%20Native%20Configuration%20for%20Yang%20Based%20Devices%20-%20The%20SDC%20Project%20-%20Gergely%20Csatari.pdf)

Gergely Csatari, Senior Open Source Specialist, Nokia

- **Why**: Brings KRM/Kubernetes-reconciliation-style intent configuration and GitOps to YANG-based network devices (NETCONF/gNMI) — the PM's config-management world applied to physical gear.
- **What**: The Schema Driven Configuration (SDC) open-source project: use KRM and the Kubernetes control plane to configure devices over NETCONF/gNMI, enabling GitOps for network devices. The talk covers concepts, components, roadmap, and how SDC introduces GitOps to device fleets (from abstract only).
- **How**: Kubernetes reconciliation engine as the intent/config substrate, with schema-driven translation to device protocols.
- **Where applicable**: Aimed at YANG-modeled devices broadly (telco-heavy but not telco-only); a project-intro talk, so expect architecture over production war stories.

### Reinventing Nephio - Timo Perala, Nokia & Liam Fallon, Ericsson Software Technology

**Links:** [Abstract](https://onesummit2026.sched.com/event/2d0mt/reinventing-nephio-timo-perala-nokia-liam-fallon-ericsson-software-technology) · [Slides](https://hosted-files.sched.co/onesummit2026/7a/Reinventing%20Nephio%2C%20ONE%20Summit%20Japan%202026.pdf)

Timo Perala, Head of Open Source Services and Network Automation, Nokia (Nephio TSC vice chair); Liam Fallon, Principal Engineer, Ericsson Software Technology (kpt maintainer)

- **Why**: Nephio is the CNCF's flagship network-automation project; its repositioning matters to anyone tracking Kubernetes-based intent automation for network functions.
- **What**: Nephio (started 2022 for carrier-grade, K8s-based intent automation of multi-vendor infra/NFs at edge scale) is being repackaged from a monolithic all-in-one deployment into a modular set of independently deployable packages — deploy only what you need, lower the barrier to entry, and allow independent component lifecycles. The TSC leadership explains the new direction and its motivation: matching ambition to available developer resources (from abstract only).
- **How**: Project-architecture restructuring (modular packaging, per-component lifecycle) rather than a new technical mechanism.
- **Where applicable**: Telco-edge-automation focus; note the abstract says the TSC chair and vice chair present, while the listed speakers are Perala and Fallon — details may have shifted. Most relevant as ecosystem-direction context.

### On the Economics of AI Inference Placement - Abake Adenle, Cantor Analytics Advisory

**Links:** [Abstract](https://onesummit2026.sched.com/event/2Z3hA/on-the-economics-of-ai-inference-placement-abake-adenle-cantor-analytics-advisory)

Abake Adenle, Managing Principal, Cantor Analytics Advisory

- **Why**: Translates the cloud-vs-edge inference question into quantified tradeoffs (compute cost, power, latency, model performance) — useful input to capacity planning and AI infrastructure investment decisions.
- **What**: An empirical and economic framework: benchmark representative AI workloads across cloud and edge environments, model the relationship between inference resource requirements and model performance per deployment context, and use scenario modelling to show how workload/model/infrastructure assumptions move the answer. Benchmark dataset and framework to be released as open-source artifacts for reproducibility (from abstract only).
- **How**: Measurement-based workload characterization + scenario/economic modelling.
- **Where applicable**: Advisory research rather than a production deployment; conclusions are scenario-dependent, but the open dataset would make it a reusable planning tool. Numbers were not yet public at abstract time.

### Keynote: Exploring Advanced Use Cases Enabled by IOWN & Edge Computing - Yukio Ito, Representative Director, Okinawa Open Laboratory

**Links:** [Abstract](https://onesummit2026.sched.com/event/2gKnH/keynote-exploring-advanced-use-cases-enabled-by-iown-edge-computing-yukio-ito-representative-director-okinawa-open-laboratory)

Yukio Ito, Representative Director, Okinawa Open Laboratory

- **Why**: The only photonics-infrastructure item in the program. IOWN's All-Photonics Network is a live signal of where optical networking (the PM's optics interest) is heading beyond DC transceivers — photonics end-to-end including edge.
- **What**: Okinawa Open Laboratory (OOL) is a research organization where members jointly develop, validate, and openly showcase use cases on open-source and proprietary tech. The keynote highlights state-of-the-art IOWN APN use cases: V2X, wide-area distributed environments, and advanced remote services (from abstract only).
- **How**: Use-case showcase of the APN's low-latency, high-capacity optical paths rather than a protocol or architecture deep-dive.
- **Where applicable**: NTT/IOWN ecosystem, Japan-centric; keynote-level depth, so treat as trend signal (photonics as a programmable, edge-reaching substrate) rather than transferable technique.

## Wildcard

### Watt-Bit Collaboration: A Next-Generation Infrastructure Strategy - Haruhisa Fukano & Mina Kusano, 1Finity; Keiichi Sato, TAKAOKA TOKO CO, LTD; Masaharu Takano, MESH-X Inc

**Links:** [Abstract](https://onesummit2026.sched.com/event/2Z3hh/watt-bit-collaboration-a-next-generation-infrastructure-strategy-haruhisa-fukano-mina-kusano-1finity-keiichi-sato-takaoka-toko-co-ltd-masaharu-takano-mesh-x-inc)

Haruhisa Fukano, Manager, 1Finity; Mina Kusano, Engineer, 1Finity; Keiichi Sato, General Manager, TAKAOKA TOKO (ex-TEPCO/JEPIC background); Masaharu Takano, CEO, MESH-X Inc

- **Why**: Not a networking/K8s/AI technique, but a credible signal of the next constraint: AI compute growth colliding with grid capacity. If your AI DC plans don't yet model power supply, grid constraints, and renewables distribution, this is the conversation starting without you.
- **What**: The "Watt-Bit Collaboration" concept: unify power (watts) and compute (bits) into a single infrastructure, evolving datacenters from compute hubs into "intelligent, distributed infrastructure" that dynamically adapts to power supply/demand, grid constraints, and renewable distribution — minimizing transmission losses, maximizing renewable utilization, and enabling distributed BCP. Utilities (Takaoka Toko), edge architects (1Finity), and ecosystem players explain the concept, the required technologies, and the LF Edge community path (from abstract only).
- **How**: Concept/PoC-stage co-design of energy and compute placement — the same energy-aware-scheduling idea the Midokura talk implements, elevated to a grid-level strategy.
- **Where applicable**: Japan utility/edge ecosystem-specific today; conceptual rather than validated. Worth20 minutes for the framing alone — it is the macro version of "tokens per watt".

### Finding Bugs Is Not Enough: Evaluating OSS-CRS for AI-Assisted Open Source Remediation - Sarah Evans & Sam Doyle, Dell Technologies

**Links:** [Abstract](https://onesummit2026.sched.com/event/2Z3hY/finding-bugs-is-not-enough-evaluating-oss-crs-for-ai-assisted-open-source-remediation-sarah-evans-sam-doyle-dell-technologies) · [Slides](https://hosted-files.sched.co/onesummit2026/21/Finding%20Bugs%20is%20Not%20Enough%20ONE%202026.pdf)

Sarah Evans, Distinguished Engineer, Dell Technologies; Sam Doyle, Applied Security Research Scientist, Dell Technologies

- **Why**: Not a networking topic, but a preview of a load-bearing problem for everyone running open-source infrastructure: AI accelerates vulnerability *discovery* faster than maintainers can *fix*, and this is one of the first enterprise evaluations of systems that close that loop.
- **What**: Cyber Reasoning Systems (CRSs) go beyond finding bugs — they validate findings, generate proof-of-vulnerability artifacts, and propose candidate patches. The OSS-CRS framework provides a reusable orchestration platform for these capabilities; the talk shares lessons from a large-enterprise evaluation of OSS-CRS against real-world open-source projects, marking where AI-assisted validation/remediation works, where humans remain essential, and how CRSs complement OpenSSF's Project Glasswing (from abstract only).
- **How**: Orchestrated find→validate→PoV→patch loop evaluated empirically on real OSS projects.
- **Where applicable**: Security-supply-chain focused and enterprise-eval-specific; but the find→validate→fix agent pattern (and its human-in-the-loop boundaries) generalizes to any AI-assisted remediation domain, including network change.

### The Role of Open Source and Networking Standards in the AI Era - Frank Brockners, Cisco

**Links:** [Abstract](https://onesummit2026.sched.com/event/2Z3iE/the-role-of-open-source-and-networking-standards-in-the-ai-era-frank-brockners-cisco)

Frank Brockners, Distinguished Engineer, Cisco; LFN board member; active IETF participant

- **Why**: The sharpest strategic thesis at the event about what AI does to the standards/open-source ecosystem — relevant to any PM whose products depend on open specs and OSS.
- **What**: The argument: standards establish stable contracts; open source shares the cost of common code with fast feedback. AI coding changes the economics — prototypes and adaptation code get cheap, but correctness, security, interoperability, review, and consensus do not. As implementation accelerates, precise specs, conformance tests, reference behavior, integration blueprints, and neutral governance become the scarce assets — so the ecosystem should shift from sharing code to sharing contracts, evidence, and trust (from abstract only).
- **How**: Conceptual analysis with concrete prescriptions (tighten implementation feedback loops; treat specs and validation artifacts as first-class engineering outputs; bring AI-native companies to the SDO table).
- **Where applicable**: Ecosystem-level rather than a deployable technique; presented by a Cisco DE with LFN/IETF standing, and notably consistent with the UEC-style "spec + conformance" activity visible elsewhere in this program.

## Themes

- **Agentic network ops is everywhere; the credible work is about safety, not autonomy.** The rigorous contributions (T−5 Minutes, No Signal, OperAID) build temporal correctness, evidence contracts, deterministic gates, and execution-verified benchmarks — while the telco L4 programs (OpenAN, A2A-T, Essedum, the whole mini-summit) are largely architecture announcements without published evidence. The gap between the two is the story of the year.
- **Ethernet is being reinvented for AI fabrics on three standards fronts simultaneously** (UEC's UET 1.1, UA Link's SUE-T, OCP's ESUN), with SONiC emerging as the open NOS underneath AI backends — even the *cancelled* SONiC GPU-backend-fabric talk (DLB over VXLAN, QP-aware UDF hashing) signals where SONiC operators are heading.
- **Energy is becoming a first-class scheduling and planning input.** Tokens-per-watt as a metric (Green AI Factory), energy/carbon-aware cluster scoring, and the grid-level Watt-Bit concept all point the same direction: utilization alone no longer differentiates a busy fleet, power does.
- **Kubernetes as the substrate for network functions *and* network configuration**: Rakuten's five-year production migration keynote, Nephio's modularization, SDC's GitOps-for-YANG-devices, and zebra-rs's "kubectl apply for routers" — declarative config management is absorbing the network layer.
- **GPU sharing without MIG is getting solved in userspace** (gVisor-enforced limits, HAMi slicing across NVIDIA and now AMD) because edge economics force multiple untrusted tenants per card — with honest measurements including attacks and overheads.
- **Empirical security work is surfacing real gaps in the cloud-native default posture** — Envoy-based meshes shipping without PQ key exchange while five of six data planes negotiate it out of the box is exactly the kind of measured, reproducible finding that should change default configs.
