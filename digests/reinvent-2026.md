<!--
conference: AWS re:Invent 2026
source_url: https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog
generated: 2026-12-13
registry_key: reinvent-2026
written_by: ToFaRev (zai-org/GLM-5.3)
-->

# AWS re:Invent 2026

*Note on sources: the re:Invent session pages are JavaScript-rendered and returned no additional content when fetched, so every write-up below is grounded in the session abstracts from the program text only. Numbers cited are the presenters' claims, not independently validated.*

## Core

### Owning atoms to bits: How AWS accelerates network innovation at scale

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441479257001GWPL)

Speakers: Stephen Callaghan (AWS), Giacomo Bernardi (Amazon)

- **Why**: This is the physical-fabric talk of the conference. AWS's Senior Principal Engineers covering "random graph fabrics" — the current rethink of data center topology orthodoxy beyond rigid CLOS — plus highly available systems for planet-scale ML, is exactly where the PM's DC-fabric and AI-networking interests converge.
- **What**: How AWS's end-to-end ownership of its infrastructure (buildings, fiber, routers, protocols) lets it drive performance and resilience improvements into production quickly; specifically its application to random graph fabrics reshaping data center topologies and HA systems for ML at planet scale, plus the practice of refreshing, upgrading, and re-architecting live infrastructure without interrupting customer workloads. (from abstract only)
- **How**: Not detailed in the abstract — the mechanism is full-stack ownership removing the coordination barriers that slow operators who depend on vendor silicon, optics, and software cycles. (from abstract only)
- **Where applicable**: The ownership model is AWS-specific at a scale few can replicate; the transferable content is the operational discipline around live re-architecture and the design rationale for non-CLOS topologies.

### EFA deep dive: Architecture, evolution, and scaling with OpenAI

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780442221452001ckfr)

Speakers: Sujith Katakam (OpenAI), John Pangle (Amazon), Brian Barrett (Amazon Web Services)

- **Why**: EFA is AWS's RDMA-class answer to networking for AI at scale, and OpenAI presenting its production adaptation on EC2 UltraServers — including disaggregated inference and expert parallelism — makes this the rare AI-networking session with a top-tier operator's deployment experience attached.
- **What**: The EFA architecture and its evolution: multi-tenant, elastic, high-performance networking portable across instance types and accelerators via Libfabric; multipath packet spraying with out-of-order delivery and encryption of every byte in transit; scaled from HPC to today's largest AI training clusters; now evolving for disaggregated inference and expert parallelism. OpenAI covers adapting its production inference stack to EFA on UltraServers: Reliable Datagram semantics for GPU-to-GPU collectives, NCCL tuning, and topology-aware communication patterns. (from abstract only)
- **How**: Packet spraying across multipath with reassembly tolerating out-of-order delivery (sidestepping classic ECMP flow-collapse concerns), per-byte encryption, and Libfabric as the portability layer; on the OpenAI side, collective and NCCL tuning matched to UltraServer topology. (from abstract only)
- **Where applicable**: EFA/EC2 UltraServer-specific; the NCCL tuning and topology-aware communication lessons transfer to any large GPU training or disaggregated-inference cluster regardless of fabric.

### The fastest tokens on AWS: Inside Trn3SR

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441471229001GBZO)

Speakers: Ron Diamant (Amazon), Serina Tan (Amazon)

- **Why**: Decode is the bottleneck for agentic and long-context workloads, and purpose-built SRAM decode silicon is a genuine architectural shift in inference economics — with knock-on effects for how prefill/decode disaggregation shapes cluster and network design.
- **What**: AWS Trainium3SR, an SRAM-based accelerator designed from the ground up for decode, and the architecture that separates prefill and decode onto purpose-matched hardware; how Trainium3SR fits into a disaggregated inference system alongside Trainium3. (from abstract only)
- **How**: SRAM-centric design optimized for token-by-token generation (memory-bandwidth-bound decode), with workload-level prefill/decode disaggregation across Trainium3 and Trainium3SR. (from abstract only)
- **Where applicable**: The AWS Trainium ecosystem; the prefill/decode-disaggregation system pattern generalizes to any inference platform, including GPU-based ones.

### Reduce LLM inference cost with Amazon ElastiCache for Valkey

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441469106001G8jt)

Speakers: Larry Im (AWS), Madelyn Olson (AWS), Chai Nuthalapati (AWS)

- **Why**: Agents resend long, repeated prompts every turn, so KV-cache reuse across turns is a real cost lever for self-hosted inference — and serving multi-megabyte KV tensors over RDMA from a distributed cache is a pattern the PM can evaluate beyond the AWS product wrapper.
- **What**: Distributed KV caching via ElastiCache for Valkey for self-hosted LLM inference: claimed cuts of up to 40% in cost per million tokens and up to 80% in time-to-first-token; Valkey stores multi-megabyte tensors as native large objects, tiers them to NVMe, and serves them over RDMA at 220 Gbps per instance; production design patterns with open-weight models and vLLM. (from abstract only)
- **How**: KV tensors are cached as Valkey large objects (avoiding serialization overhead), tiered between memory and NVMe, and fetched by inference instances over RDMA rather than recomputed. (from abstract only)
- **Where applicable**: Self-hosted inference (vLLM plus open-weight models) on AWS; the KV-tiering-over-RDMA pattern is general, but the 220 Gbps figure is per-instance on AWS instance types.

### Make every GPU count: Maximizing GPU efficiency for inference at scale

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441465319001G3IT)

Speakers: Meng Dong (OpenAI), Erik Anderson (AWS), Archana Balakrishnan (Amazon Web Services)

- **Why**: At NVL72 granularity, a badly placed job fragments a capacity block or strands GPUs behind a topology boundary — scheduling across NVLink domains is now a first-order operational problem, and OpenAI sharing production bin-packing strategies on UltraServers is exactly the kind of operator experience that transfers.
- **What**: Scheduling and bin-packing strategies developed for production inference on Amazon EC2 UltraServers: rack-aware placement respecting 72-GPU NVLink domains, handling mixed workload profiles (prefill vs. decode vs. batch), maximizing capacity-block utilization, and Kubernetes scheduling primitives that enforce topology constraints. (from abstract only)
- **How**: Topology-aware placement and bin-packing that treats the NVLink domain as the atomic scheduling unit, with K8s primitives (topology hints/constraints) enforcing it. (from abstract only)
- **Where applicable**: NVIDIA NVL72-rack-based fleets (EC2 UltraServers, OpenAI + AWS production context); the placement principles apply to any topology-bounded GPU fleet, including Trainium UltraServers.

### GPU cluster failure patterns on AWS: observe, diagnose, recover

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780442224610001cWDT)

Speakers: Harish Rao (Amazon), SooJung Lee (AWS), Keita Watanabe (Amazon Web Services), Natarajan Chennimalai Kumar (AWS), Daisuke Miyamoto (Amazon Web Services Japan)

- **Why**: At fleet scale, failure signatures invert: NCCL timeouts that are really storage problems, health-check-passing GPUs that corrupt results. Hard-won triage knowledge delivered in runbook form is immediately reusable by anyone operating GPU clusters.
- **What**: Failure modes that only appear at cluster scale, and how to diagnose them on NVIDIA EC2 instances with EFA: reading NCCL debug logs, interpreting all-reduce bus bandwidth against per-instance baselines, and running open-source health checks that catch faults early; the session provides a failure-signature runbook and triage method drawn from operating large GPU fleets. (from abstract only)
- **How**: Hands-on diagnosis of reproduced failures, baseline comparison of collective busbw, and pre-emptive health checks rather than post-failure debugging. (from abstract only)
- **Where applicable**: NVIDIA GPU + EFA clusters on AWS; the triage method generalizes to any NCCL-based fleet — the specific baselines are per-instance-type.

### How to think about NUMA: Optimizing AI inference on EC2

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441493818001G8WE)

Speakers: Tyler Jones (AWS), Kinnar Sen (AWS)

- **Why**: NUMA misalignment silently costs throughput on CPU inference and bites GPU workloads too (preprocessing, KV-cache offload on the host). A distinguished-level chalk talk on hardware-topology-aware inference is practical across any deployment, cloud or on-prem.
- **What**: Why NUMA topology shapes how model weights reach compute cores; what changes across Graviton-, Intel-, and AMD-based instances; deliberate thread-to-data alignment for CPU inference where SIMD/AMX amplify per-core bandwidth demands; host-side NUMA effects on GPU instances. (from abstract only)
- **How**: Understanding per-instance topology and aligning threads, memory allocation, and data placement to NUMA nodes. (from abstract only)
- **Where applicable**: Any multi-socket inference deployment on EC2 or bare metal; a general technique, not AWS-specific.

### See the routes change: Live BGP with AWS Direct Connect

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780442257039001cTAG)

Speakers: Harold Lotz (Amazon Web Services), Josh Dean (Amazon)

- **Why**: Watching a Direct Connect maintenance unfold live from both sides of the BGP session — including how AWS signals maintenance ahead of time so traffic shifts before any route is withdrawn — is a rare concrete demonstration of maintenance choreography done without paging anyone.
- **What**: A live show-and-tell of a Direct Connect maintenance from the AWS side and the customer's on-prem router: how AWS signals maintenance via AS path prepending and graceful shutdown, how traffic shifts to the backup path before route withdrawal, and the policy/checklist to survive a maintenance without an incident. (from abstract only)
- **How**: BGP traffic engineering — prepending to de-prefer a path ahead of time, graceful shutdown ordering failover before withdrawal — observed live on both endpoints. (from abstract only)
- **Where applicable**: Direct Connect customers from 1G to hundreds of 100G ports; the prepending/graceful-shutdown sequencing is a general eBGP maintenance technique applicable to any operator's practice.

### Managing and monitoring AWS Direct Connect at scale: customer lessons

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441479561001GfXl)

Speakers: Dave Gadling (Meta), Robin Rodriguez (AWS), Pratik Mankad (AWS)

- **Why**: Meta operating one of the world's largest Direct Connect footprints — spanning regions and supporting AI training workloads — sharing monitoring practice (BGP session health metrics, prefix counts, VIF rate limiting, synthetic path monitoring) is hyperscaler interconnect operations experience, directly in the PM's DC/WAN interconnect space.
- **What**: Customer best practices for operating a hyperscale Direct Connect estate: new monitoring capabilities including CloudWatch metrics for BGP session health and prefix counts, VIF rate limiters preventing bandwidth contention across shared connections, and Network Synthetic Monitor for proactive path-level diagnostics; strategies for alerting, capacity planning, and unified cross-Region dashboards. (from abstract only)
- **How**: Layered monitoring (session-level metrics, prefix-count tracking, per-VIF rate limits, synthetic path probing) with unified dashboards for cross-Region visibility. (from abstract only)
- **Where applicable**: Large multi-region Direct Connect footprints; Meta-specific scale, but the monitoring categories and rate-limiter rationale generalize to any substantial interconnect estate.

### Five-nines network availability with multipath resilience

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780442261056001c8FF)

Speakers: Jorge Vasquez (AWS)

- **Why**: A 99.999% packet-delivery SLA implemented by replicating traffic across diverse AWS backbone paths — first-arriving packet wins, duplicates discarded — is a notable new resilience primitive that turns backbone path diversity into an SLA product.
- **What**: A new VPC capability delivering five-nines packet delivery over the AWS backbone by replicating traffic across multiple diverse paths, delivering the first arriving packet and discarding duplicates, so traffic keeps flowing if one path degrades; enabled with a single setting on cross-Region VPC peering and Transit Gateway connections with no application changes. (from abstract only)
- **How**: Path-level replication with duplicate suppression at the receiver, exposing bandwidth and path diversity as a simple toggle for region-to-region traffic. (from abstract only)
- **Where applicable**: Cross-Region VPC peering and Transit Gateway on the AWS backbone — inherently AWS-specific since it depends on AWS's owned path diversity; the concept (replication-over-diverse-paths as a managed SLA) is a design idea worth watching elsewhere.

### How Amazon Ads Built a Service Mesh Without a Control Plane Service

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780442256737001cYLc)

Speakers: Garry Galinsky (AWS), Yiwen Luo (Amazon), Soham Kale (Amazon)

- **Why**: A service mesh whose control plane is fully serverless (Lambda + S3) yet manages hundreds of Envoy proxies at 100K+ RPS with 2ms p99 overhead is a genuinely different mesh operating model — relevant to anyone weighing Envoy/mesh control-plane costs.
- **What**: Amazon Ads' mesh architecture: Envoy sidecars on Amazon ECS for service-to-service traffic, an edge proxy for external ingress, and a fully serverless xDS control plane built on AWS Lambda and S3 — no long-running control plane servers — serving hundreds of Envoys at 100K+ RPS with 2ms p99 overhead. (from abstract only)
- **How**: xDS state served statelessly out of Lambda/S3 rather than a dedicated controller deployment; Envoy sidecars pull configuration and keep the data plane independent of control-plane uptime. (from abstract only)
- **Where applicable**: Amazon Ads-specific deployment, but the architecture is reproducible with open components (Envoy xDS + serverless functions); a useful contrast to Istio/Cilium control-plane models.

### Deep dive into networking architectures for Amazon EKS Hybrid Nodes

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780442238827001cdLF)

Speakers: YoungJoon Jeong (AWS), Sheng Chen (AWS)

- **Why**: Squarely in the PM's Kubernetes-networking wheelhouse: IPAM and routing strategies for hybrid pod networks, Cilium BGP control-plane integration with on-prem infrastructure, load balancing and Service networking options for hybrid nodes, and the EKS Hybrid Nodes gateway.
- **What**: Hybrid networking design patterns for EKS Hybrid Nodes: IPAM and routing strategies for hybrid pod networks, Cilium BGP control-plane integration with on-premises infrastructure, load balancing and Kubernetes services networking options, and a deep dive on the new EKS Hybrid Nodes gateway for pod-to-pod communication, webhook connectivity, and AWS service integration across cloud and on-prem — without changes to existing network infrastructure. (from abstract only)
- **How**: Advertising pod reachability on-prem via Cilium's BGP control plane with deliberate IPAM design, plus a gateway component abstracting the cloud/on-prem boundary. (from abstract only)
- **Where applicable**: EKS Hybrid Nodes (on-prem nodes joining a cloud-hosted control plane); the Cilium BGP + IPAM patterns generalize to any hybrid Kubernetes setup.

### Scale, optimize and deploy inference with Karpenter and EKS Auto Mode

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780442238943001cHVK)

Speakers: Sheetal Joshi (AWS), Erez Zarum (AWS)

- **Why**: For accelerated compute, the wrong instance choice, scheduling constraint, or disruption policy directly costs GPU utilization; this covers how EKS provisions and scales accelerated nodes for real inference workloads — practical K8s capacity engineering.
- **What**: How EKS Auto Mode and self-managed Karpenter provision and scale accelerated compute for inference: instance selection across GPU and accelerator families, topology-aware scheduling, NodePool and disruption settings that keep utilization high without hurting latency-sensitive serving, Dynamic Resource Allocation and GPU sharing to squeeze more inference per device, and accelerator-aware node repair for long-running jobs. (from abstract only)
- **How**: NodePool/disruption-budget tuning plus DRA-based GPU sharing, with topology awareness in scheduling. (from abstract only)
- **Where applicable**: EKS on AWS; the disruption-policy and topology-aware-provisioning reasoning transfers to any K8s cluster running inference.

### From 1 to 20,000: Scale reliably on AWS Trainium with AWS EKS

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780442234564001c6Fm)

Speakers: Chelsie Zhang (Amazon), Yahav Biran (AWS)

- **Why**: A concrete, named resiliency stack for distributed training and inference on Kubernetes — DRA topology scheduling, sub-second fault detection, taint-based automated recovery — scaling from one accelerator to 20,000 is a transferable operational blueprint.
- **What**: The resiliency stack for Trainium on EKS: Neuron DRA Driver for topology-aware scheduling, UltraServer Operator for provisioning UltraServer workloads, Neuron Observer for sub-second fault detection, and Device Taint for automated recovery — patterns supporting fault-tolerant training and inference from a single accelerator to 20,000. (from abstract only)
- **How**: Kubernetes DRA for topology-aware allocation, an operator to manage UltraServer-scale workloads, a fast-fault detector, and taint-driven eviction/recovery closing the loop. (from abstract only)
- **Where applicable**: AWS Trainium + EKS; the detect → taint → recover operator pattern generalizes directly to NVIDIA-based fleets.

### State of the art Fairness and Admission Control

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441494940001Gt5u)

Speakers: Colm MacCarthaigh (AWS)

- **Why**: Colm MacCarthaigh's fairness/admission-control material — back-pressure, PID control loops, shuffle sharding, floodgates — is the definitive practical treatment of preventing metastable failures, thundering herds, and noisy neighbors; it transfers to any large distributed system, networks included.
- **What**: Practical techniques that prevent or mitigate long outages, metastable events, thundering herds, DoS, resource/concurrency starvation, and noisy neighbors: back-pressure, PID control loops, shuffle sharding, floodgates, and other techniques developed at AWS, plus common industry mistakes. (from abstract only)
- **How**: Interactive chalk talk on the mechanisms: shuffle sharding (per-client isolated resource slices), admission floodgates, and control-theory framing of load management. (from abstract only)
- **Where applicable**: General — any high-scale service or platform; AWS-derived but not AWS-specific.

### AWS Nitro System deep dive: Security, isolation, and innovation

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441467781001GJgx)

Speakers: Alexander Graf (Amazon Web Services Development Center Germany GmbH), Scott Peterson (Amazon)

- **Why**: Nitro is the canonical hyperscale DPU/offload architecture; the sixth generation adding the Nitro Isolation Engine — formal verification applied to cloud isolation, extended to containers — matters both as DPU reference architecture and as verification reaching production infrastructure.
- **What**: Nitro architecture from custom silicon and modular card design to networking and storage offload; the sixth-generation Nitro Isolation Engine bringing formal verification to cloud isolation and extending Nitro-level isolation to containers; how Nitro enables enhanced networking and confidential computing. (from abstract only)
- **How**: Purpose-built hardware/firmware offloads network and storage virtualization away from instance CPUs; formal verification is applied to the isolation properties of that offload path. (from abstract only)
- **Where applicable**: AWS-specific silicon and firmware; as a design pattern it is the industry reference point for DPU-based multi-tenant offload.

### AWS AI Factories: Bring production scale AI to your data center

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441463863001G5Cr)

Speakers: Pranav Chachra (AWS), Gareth Tucker (Amazon Web Services), Daniel Xu (Anthropic)

- **Why**: Strategically significant for the PM's private-cloud/AI-infrastructure scope: AWS's answer to sovereignty, data gravity, and latency constraints — fully AWS-operated AI infrastructure in customer data centers, with Anthropic participating. More product/program than engineering, but it defines where the on-prem AI line is being drawn.
- **What**: AWS AI Factories: AWS and NVIDIA AI infrastructure deployed directly into the customer's data center, fully operated, maintained, and continuously updated by AWS, running leading foundation models on-premises for training and inference without separately negotiated model-provider agreements; positioning around sovereignty, control, and time-to-value. (from abstract only)
- **How**: Program-level architecture (operated service in customer facilities) rather than deep technical mechanism in the abstract. (from abstract only)
- **Where applicable**: Organizations with sovereignty, data-gravity, or latency constraints; the model is AWS-operated rather than self-built — essentially the opposite of DIY on-prem AI, and the scale of an individual factory is not stated.

### Agentic network operations with AWS Ops Agent for networking

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441472451001GXrN)

Speakers: Neil Yajnik (Amazon Web Services), Vishwas Puttasubbappa (Amazon Inc.)

- **Why**: An early, concrete look at agentic AI applied to network operations — unifying observability across hundreds of thousands of resources and thousands of accounts, and correlating findings that today arrive in separate consoles — directly in the PM's ML-for-operations space.
- **What**: AWS Ops Agent for networking as an "AWS networking expert alongside the team": unified network observability in a single agentic experience, topology and reachability visibility, security posture assessment, and analysis; demos include detecting a Network Firewall inspection bypass and investigating a Transit Gateway event; aimed at enterprises managing huge multi-account estates with no single view of monitoring coverage. (from abstract only)
- **How**: An agent that correlates findings across network consoles and accounts into unified incident analysis, working within existing operations experiences. (from abstract only)
- **Where applicable**: AWS enterprise networking estates; a product session — the transferable value is the demonstration of what agentic netops can and cannot yet do.

### Teaching Telemetry to Think: From Raw Signals to Root Cause

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441494533001GKz1)

Speakers: Shiva Kasiviswanathan (AWS), Krishna Balasubramanian (Amazon)

- **Why**: A distinguished-level chalk talk on the architecture of agentic observability — how to give an AI incident investigator the context it starts cold without — squarely in the PM's ML-for-infrastructure-operations interest.
- **What**: An intelligence layer for agentic observability: streaming detectors and a live service graph distill billions of signals into incident observations, then fine-tuned reasoning models built on open-weight LLMs correlate them into ranked root causes; explicit discussion of what to teach a model (fine-tune) versus retrieve at inference, how domain fine-tuning beats frontier scale, and where reasoning models still fail. (from abstract only)
- **How**: A distillation pipeline (streaming detectors + live service graph) feeding fine-tuned open-weight reasoning models that rank causes, rather than an agent rebuilding context from raw documents every time. (from abstract only)
- **Where applicable**: Any large telemetry estate; AWS-flavored, but the fine-tune-vs-retrieve design question is general for ML-for-ops.

## Adjacent

### An Epic Tale: Hyperscale Storage & Compute for the Fortnite Ecosystem

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441477430001GdX8)

Speakers: Paul Sharpe (Epic Games, Inc.), Dan Backhaus (AWS), Mattias Jansson (Epic Games, Inc.)

- **Why**: Not networking per se, but a serious multi-region platform-engineering reference architecture — distributed version control for petabyte-scale binaries, an ephemeral multi-region compute orchestrator, EKS control planes with durable workflows — with lessons on tenant isolation and sovereignty that transfer to any large platform.
- **What**: The AWS architecture behind Epic's Lore (distributed version control for massive binary repositories) and Overmind (multi-region ephemeral compute orchestrator): self-managed scheduling on EC2, S3/DynamoDB/Keyspaces/Aurora for the data plane, EKS-hosted control planes running durable workflows, and MSK for replayable event streams; lessons on tenant isolation, regional sovereignty, and global platform scale. (from abstract only)
- **How**: Event-sourced orchestration with replayable streams (MSK), durable workflow control planes on EKS, and a serverless data plane. (from abstract only)
- **Where applicable**: Large multi-tenant content and gaming platforms; Epic-specific, but the orchestration and data-plane patterns generalize.

### Democratizing precision time on EC2: make clocks work for you

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441498191001GgTK)

Speakers: Josh Levinson (Amazon Web Services), Shamik Chakraborty (Amazon)

- **Why**: Microsecond-accurate time on instances changes what is safely buildable in distributed systems — and precise time sync is a long-standing networking topic (PTP/GNSS distribution). The open-source ClockBound error-bound interface is a portable idea.
- **What**: Amazon Time Sync now delivering microsecond accuracy on EC2, making wall-clock precision a usable design feature; how customers in databases, AI, financial services, and media design differently with precise clocks; open-source ClockBound work exposing the clock error bound as a standard application interface. (from abstract only)
- **How**: Precise time distribution to instances plus an error-bound API so applications can reason about clock trustworthiness rather than pretending clocks are exact. (from abstract only)
- **Where applicable**: EC2 (and comparable precise-time clouds); the ClockBound error-bound pattern is open-source and portable to other environments.

## Wildcard

### Agents need names too: Open standards for agent discovery

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441479834001Gqmr)

Speakers: Bhargav Talluri (Amazon Web Services), Jeffrey Damick (AWS)

- **Why**: Not about the PM's core infrastructure, but a signal of where the internet's naming layer is heading: as AI agents become infrastructure, they need decentralized naming, discovery, and trust — built on DNS of all things. Standards-first, no vendor lock-in.
- **What**: Open standards for naming, discovering, and trusting AI agents: AWS contributions to DNS-AID (IETF/Linux Foundation) and AI-Catalog (Linux Foundation) defining an agent discovery layer atop existing DNS; the specs include SVCB records, W3C DIDs, Verifiable Credentials, and HTTP Message Signatures, enabling anyone to resolve and verify an agent with off-the-shelf libraries and a single DNS query. (from abstract only)
- **How**: Layer agent identity and discovery onto existing DNS infrastructure using SVCB records plus DIDs/Verifiable Credentials for trust and HTTP Message Signatures for authenticity. (from abstract only)
- **Where applicable**: Early-stage, general internet infrastructure rather than AWS-specific; worth tracking for anyone who runs DNS or builds agent platforms.

### Verifying Post-Quantum Cryptography at Speed

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441494710001GCwo)

Speakers: Hanno Becker (Amazon Web Services)

- **Why**: A surprising inversion of the performance/assurance trade-off: automated reasoning used to *superoptimize* post-quantum crypto at the assembly level, then formally verify the result — assurance enabling speed rather than costing it. A genuinely novel technique direction in production at cloud scale.
- **What**: mlkem-native and mldsa-native, open-source post-quantum cryptography libraries co-maintained by AWS and deployed in AWS-LC (Amazon's crypto library): constraint-solving-based automated superoptimization at the assembly level with formal verification vetting the output — deployed at cloud scale. (from abstract only)
- **How**: Automated reasoning (constraint solving) searches the assembly-level optimization space, and formal verification checks the result, replacing the handwritten-assembly-vs-clean-code trade-off. (from abstract only)
- **Where applicable**: Cryptographic libraries generally; open-source and usable beyond AWS. The technique (verified superoptimization) extends well beyond crypto.

### The Evaluator Is the Algorithm: Evolving SOTA for $15

**Links:** [Abstract](https://registration.awsevents.com/flow/awsevents/reinvent2026/eventcatalog/page/eventcatalog/session/1780441494589001GmFd)

Speakers: Rohit Malshe (Amazon.com), Michael Wagner (Amazon and University of Washington)

- **Why**: A provocative claimed result — that evaluator quality, not model choice, determines whether LLM-guided evolutionary search finds SOTA — from experiments at 20× the scale of Google's AlphaEvolve, plus a production vehicle-routing deployment. Not the PM's domain, but it changes how to think about AI-driven optimization of infrastructure problems.
- **What**: A claimed "evaluator-dominance principle": when the evaluation function provides smooth gradient signal, SOTA emerges automatically regardless of model choice; when it doesn't, no compute compensates. Derived from stress-testing evolutionary search across 403 problems in 27 domains on Amazon Bedrock (claimed 20× AlphaEvolve's scale), achieving 96% SOTA-matching at $15/problem median cost; includes a Bedrock-native architecture (MAP-Elites, staged evaluation cascade, Opus/Haiku phase routing) and a production vehicle-routing deployment claiming 1.28% savings on 100,000-customer routes at $530 total spend. (from abstract only)
- **How**: Evolutionary search (MAP-Elites) with a staged evaluation cascade and model phase routing, where evaluator design determines success or failure. (from abstract only)
- **Where applicable**: Optimizable domains with cheap, informative evaluation (routing, scheduling — infrastructure-adjacent); all magnitudes are the presenters' claims and warrant caution until independently validated.

## Themes

- **AI inference is re-architecting the entire stack**: purpose-built decode silicon (Trainium3SR), prefill/decode disaggregation, KV caches served over RDMA at 220 Gbps, EFA evolving for expert parallelism, and topology-aware scheduling over NVLink domains — inference is now a systems-design problem spanning silicon to orchestrator.
- **Kubernetes has become the control plane for accelerator fleets**: DRA for topology-aware GPU allocation, Karpenter/Auto Mode provisioning across accelerator families, GPU sharing, taint-based automated recovery, and Trainium resiliency operators — K8s scheduling primitives now encode rack and interconnect topology as first-class constraints.
- **Operating live infrastructure without downtime is a discipline of its own**: atoms-to-bits refresh of running fabrics, BGP maintenance choreography (prepend, then gracefully shut down), five-nines multipath replication over the backbone, and admission control against metastable failure.
- **Agentic AI is turning inward on operations**: an agentic network-operations experience over multi-account AWS estates, and reasoning models that turn raw telemetry into ranked root causes — ML-for-ops is graduating from anomaly dashboards to agents that investigate.
- **Hybrid and sovereign deployments are back**: AI Factories (AWS-operated AI infrastructure in customer data centers) and EKS Hybrid Nodes (on-prem nodes with Cilium BGP and gateway-based cloud integration) — the cloud/on-prem boundary is being redrawn around AI data gravity.
- **Formal methods are reaching production**: the Nitro Isolation Engine (formal verification of cloud isolation) and verified superoptimized PQC — assurance is increasingly delivered at speed rather than traded against it.
