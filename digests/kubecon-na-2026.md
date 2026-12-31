<!--
conference: KubeCon + CloudNativeCon North America 2026
source_url: https://sessionize.com/api/v2/svi82w6c/view/All
generated: 2026-12-31
registry_key: kubecon-na-2026
written_by: ToFaRev (zai-org/GLM-5.3)
-->

# KubeCon + CloudNativeCon North America 2026

This program is heavily dominated by AI infrastructure: topology-aware gang scheduling, GPU/NIC placement, RDMA tenant isolation, KV-cache serving architectures, and control planes straining at tens of thousands of nodes. Physical datacenter and silicon realities (NVL72 racks, PCIe roots, NUMA-exposed HBM, ToR switches, BMCs) are no longer adjacent topics here — they are the scheduling and networking APIs themselves. 24 picks below; one pre-selected sponsor demo-theater item (Isovalent/Cisco Nexus One) was dropped as a vendor pitch despite its relevant EVPN/fabric subject matter.

## Core

### Here be DRAgons: Bringing native zero-copy networking to Pods with Cilium and netkit

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1244000) · [Slides](https://sessionize.com/download/flaxjegtapzesvaz~WYx2KqFdfLcwUYtTHua9YB.pdf~cilium_dra_netkit.pdf) · [Recording](http://www.youtube.com/watch?v=0Jt75OfvFBw)

Daniel Borkmann (Isovalent at Cisco), Aaron Campbell (Cisco)

- **Why**: Pods have been locked out of NIC hardware acceleration by namespace isolation and the veth model. This is the talk that closes that gap inside Cilium — squarely at the intersection of eBPF, kernel datapath, and hardware offload.
- **What**: Cilium v1.21 ships two DRA drivers giving Pods hardware networking: an SR-IOV VF driver, and a netkit "queue leasing" driver (merged in Linux v7.1) that carves a physical NIC RX queue out and proxies it to a virtual netdev inside the Pod — enabling native io_uring zero-copy in Pods for the first time, with 100G+ single-stream TCP. The slides also carry the best public write-up of netkit itself: it eliminates the veth backlog-queue traversal, accounts softirq time to the application instead of ksoftirqd, and Meta reports P99 reductions from >12s to 0.1s in their container platform after adopting it.
- **How**: cilium-agent discovers node hardware into StateDB and publishes devices as DRA ResourceSlices; the scheduler binds Pods via ResourceClaims; a kubelet-embedded DRA plugin prepares the claim (IPAM, VLAN, queue reservation) and an NRI plugin moves the prepared device into the Pod netns. Queue leasing uses NIC header/data split so payload buffers ("memory providers") are DMA-mapped into Pod memory, charged to the Pod's cgroup. A detailed SR-IOV vs netkit comparison covers multicast (SR-IOV only, via eSwitch), VLAN offloads, and the big tradeoff: SR-IOV VF traffic bypasses Cilium's datapath entirely — no policy, no Hubble visibility — while leased-queue traffic stays fully visible and load-balanceable.
- **Where applicable**: Queue leasing needs Linux ≥ v7.1 and a NIC supporting queue lease + HDS + ntuple steering — explicitly mlx5, bnxt, and gve today, so silicon-constrained. SR-IOV flavor needs VFs enabled in firmware, and resizing sriov_numvfs tears down all VFs on the PF. Requires Cilium ≥ 1.21 and Kubernetes ≥ 1.34. Broadly applicable to any Cilium deployment with modern NICs; the zero-copy path specifically to the three named driver families.

### Two Drivers, One Topology: GPU:NIC Rail Alignment for RDMA VMs with KubeVirt DRA

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1334848) · [Slides (PPTX)](https://sessionize.com/download/lsaqpehqazopge~LeQeKgp3v2kAyQRYBteUcK.pptx~kubecon-na-2026-cloud-native-mysql.pptx) · [Slides (PDF)](https://sessionize.com/download/cvaxvedyahzekyay~RTF6h4qbATXPmK8nvZ6Yay.pdf~slides.pdf) · [Recording](http://www.youtube.com/watch?v=ozNm287638s)

Jian Li (SK Telecom), Kazuki Sato (NTT DOCOMO BUSINESS, Inc.)

- **Why**: A VM can get the GPUs and RDMA NICs it asked for and still get a fraction of the bandwidth it paid for — because each GPU needs its NIC on the same rail under the same PCIe root. This is the physical-placement problem of multi-tenant GPU clouds expressed in Kubernetes API terms.
- **What**: A demonstration, from a production multi-site GPU cloud, of KubeVirt's DRA support requesting a VM with GPU and NIC aligned on the PCIe-root attribute, served by two drivers within a single ResourceClaim. Device plugins allocate GPUs and SR-IOV VFs independently and cannot express relative placement between devices; DRA can. (from abstract only)
- **How**: One ResourceClaim references both drivers with a shared PCIe-topology attribute so the scheduler co-selects aligned devices; the talk also surfaces gaps in Multus DRA networking and proposes a fix that keeps the existing CNI chain intact.
- **Where applicable**: KubeVirt-based GPU clouds with RDMA-accelerated VMs (distributed training, disaggregated inference, GPUDirect Storage). SK Telecom / NTT DOCOMO production environment; requires DRA with topology attributes — the pattern generalizes to any rail-optimized fabric.

### From Pod Creation to First Packet

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1247552) · [Slides](https://sessionize.com/download/iwyaykeblarpeto~E9p71tUAoaq8iUtT7B3ooF.pdf~kubeconna-2026_-from-pod-creation-to-first-packet.pptx.pdf) · [Recording](http://www.youtube.com/watch?v=rQY8--37GYk)

Surya Seetharaman (Red Hat)

- **Why**: Most of this is a novice-track walkthrough of pause container → CNI ADD → veth → IPAM → routes → first ARP, which an experienced networking PM can skim. The reason it's here is the final third: the clearest map yet of the emerging post-CNI "Kubernetes Network Driver" model.
- **What**: A packet-traced lifecycle of Pod startup with a per-layer debug checklist (no IP = CNI/IPAM never came; IP but no egress = veth/route; cross-node failures = underlay vs overlay; reachable-but-blocked = NetworkPolicy), plus a survey of how kindnet, Flannel, Calico, Cilium, and OVN-Kubernetes each answer "is the Pod IP real on the wire?". The forward-looking part covers KEP-6313 `defaultNetwork: None` — a Pod with only lo, skipping the pod-network CNI entirely — and the DRA + NRI network-driver path (reference driver DraNet) where the scheduler places the NIC by topology and an NRI hook attaches it, replacing serial CNI chaining.
- **How**: Sandbox creation via CRI, CNI plugin binary wiring veth + host-local IPAM, then contrasted with the DRA flow: ResourceClaim ⇄ ResourceSlice allocation, NodePrepareResources, and NRI moving the prepared netdev (or SR-IOV VF) into the Pod netns.
- **Where applicable**: The DRA network-driver model is alpha (KEP-6313 explicitly subject to change) and cited to a SIG-Network paper (arXiv 2506.23628). Novice-track talk — valuable as the reference diagram for where Pod networking is heading and how it connects to the DRA talks above.

### Extending NetworkPolicy to RDMA: Hardware-Enforced Tenant Isolation for AI Clusters

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1249358) · [Slides](https://sessionize.com/download/wosixzaniwqe~NkEAqghBhWr3mPjvBuRYiL.jpg~kubecon2026_rdma_networkpolicy_poster-4.jpg) · [Slides (PDF)](https://sessionize.com/download/cvaxvedyahzekyay~RTF6h4qbATXPmK8nvZ6Yay.pdf~slides.pdf)

Pavani Panakanti (AWS), Jayanth Varavani (AWS)

- **Why**: Every Kubernetes policy engine — NetworkPolicy, Cilium, Calico — runs in the kernel, and RDMA bypasses the kernel entirely. On multi-tenant AI clusters sharing GPU nodes, nothing software-layer can police RDMA traffic. This is a real, unsolved isolation gap for exactly the clusters this PM cares about.
- **What**: A production-validated pattern: a namespace-scoped CRD with NetworkPolicy-shaped selectors makes each Pod the subject of a tenant policy; a controller resolves selectors at admission time and programs the NIC's hardware access-control lists before the first RDMA verb fires. Same-tenant pods communicate freely; cross-tenant traffic is dropped at the NIC, with enforcement inside1 second and no throughput degradation. (from abstract only)
- **How**: Selector-to-hardware translation at admission; live demo applies the CRD, starts cross-tenant RDMA traffic, watches it drop at the NIC, then permits it via a selector change. The talk covers failure modes and how the pattern could inform NetworkPolicy extensions for kernel-bypass transports generally.
- **Where applicable**: AWS-validated on multi-tenant GPU clusters; requires NIC hardware ACL support, so silicon-dependent. Poster-session format — depth is limited, but the pattern (policy resolved at admission, enforced in hardware) is the right shape for any RoCE deployment.

### New Traffic, New Rules: Standardizing AI-Aware Networking in Kubernetes

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1289716) · [Slides](https://sessionize.com/download/irbackefdaxzerwa~3oi92p1pXpZK4cxAobdcaJ.pdf~kubecon-cloudnativecon-na-2026-wg-ai-gateway-nir-rozenbaum-keith-mattix.pdf) · [Recording](http://www.youtube.com/watch?v=kwJTUGK4FPM)

Nir Rozenbaum (NVIDIA), Keith Mattix (Solo.io)

- **Why**: This is where AI-aware Kubernetes networking gets standardized — Gateway API extension design that will shape how inference traffic is routed for the next several years.
- **What**: The WG AI Gateway's current proposals. GEP-5224 pre-routing filters: an ordered filter list on the Listener that runs before route matching, closing the gap that today forces everyone to build bespoke ext_proc/Lua/Wasm. GEP-5293 dynamic headers: `valueFrom: json(request.body).model` — together the two enable in-process, portable body-based routing to an InferencePool. A consumer-owned `Backend` splits the Service's two jobs (frontend discovery vs connection), fixing the ExternalName hack for external LLM/MCP egress. `EndpointSelector` gives gateway/inference controllers direct, maintained endpoint sets without a Service VIP — important because a second load-balancing decision (kube-proxy) actively defeats an inference picker's chosen pod. `Routability` gives addresses explicit reachability scopes; GEP-5250 Multi-Stage-Route models prefill/decode/tokenizer pipelines as composable stages with payload passing between them.
- **How**: All built on Gateway API extension points; stages reference ordinary HTTPRoutes, `stage()` filters read earlier stages' responses, and each stage keeps its own backend, timeouts, and retries. Syntax shown is explicitly illustrative, not final.
- **Where applicable**: Standardization-track work (GEPs, not shipped APIs); broadly relevant to anyone operating gateways in front of inference pools or doing external model egress. The Backend/EndpointSelector split is a generic Kubernetes networking fix that AI egress exposed, not an AI-only problem.

### Anthropic’s Kubernetes Scheduler for Frontier AI: What Worked, What Broke

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1228453) · [Slides](https://sessionize.com/download/ckakfeblawfevnao~gDjxfSyCG74A7fJMThqRj.pdf~anthropics-kubernetes-scheduler-for-frontier-ai-what-worked-what-broke-5.pdf) · [Recording](http://www.youtube.com/watch?v=Gw1kY1vp21k)

Decheng Dai (Anthropic)

- **Why**: Frontier training makes placement a first-class scheduling problem — a TPU on the wrong torus coordinate or a GPU outside its NVLink island is worthless — and this is the most complete public account of building that scheduler and keeping it fast at 65K-node scale.
- **What**: A custom scheduler that replaces only the default scheduler (via `schedulerName`) and decides for whole jobs, not pods. It models interconnect topology as scheduling domains: TPU v5e 4x4/8x8/16x16 slices, TPU v7 Ironwood 4x4x4 cubes with dynamic slicing, Trainium2 UltraServers (4 nodes, 64 chips in rings), GB200 NVL72 racks split into cliques, and the network layers above them (Google Jupiter superblocks, AWS's 3–4 EC2 network layers). Gang admission with all-or-nothing placement, binpacking-scored preemption that deliberately evicts low-priority work to keep large shapes intact, continuous defragmentation (moving small jobs to free whole slices), TPU soft-slicing around failed nodes, and a JobGroup CRD for co-placed jobs. Performance: under 3ms average per job via cheap predicates gating expensive affinity checks, minimal decoded object types, persistent-map snapshots, serial-decisions/parallel-scoring, same-shape scan reuse, and fingerprint-based plan replay. Honest upstream wishlist: no API transactions for gang binding (64 pods = 64 independent writes), no way to shorten a drain, and DRA being too heavy for the common case.
- **How**: Watches feed an in-memory cluster view; planning is fully decoupled from writes; one binary in leader/standby/debug roles; multiple schedulers coordinate via `nominatedNodeName`. Much of this now exists upstream: PodGroup/gang scheduling and workload-aware preemption are beta in Kubernetes 1.37, multi-level topology-aware scheduling is alpha.
- **Where applicable**: Anthropic-specific multi-cloud fleet (AWS primary, plus GCP, Azure, xAI; TPU, Trainium, NVIDIA, AMD silicon). The design lessons and the upstream API mapping transfer directly; the silicon-specific topology modeling is per-platform by definition.

### Quota Isn't Enough: Topology Aware Scheduling on Modern GPU Clusters

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1236394) · [Slides](https://sessionize.com/download/kgawtenpabdej~HdPa7udyZ7DvKezkfk2jaP.pdf~quota-isnt-enough_-topology-aware-scheduling-on-modern-gpu-clusters.pdf) · [Recording](http://www.youtube.com/watch?v=_njXLk28JT0)

Amy Chen (CoreWeave), JJ Jordan (Cohere)

- **Why**: On GB200/GB300 NVL72 hardware, quota no longer predicts whether a job runs or how fast it is — the rack is the unit of compute, and crossing it costs an 18x bandwidth cliff (900 GB/s NVLink vs 50 GB/s InfiniBand, vs a 4.5x cliff on H100s). Placement is now worth real money.
- **What**: Kueue's Topology Aware Scheduling (KEP-2724) in production on NVL72 clusters: configuration choices that matter (preferred vs required topologies, PodSet slices), how placement affects collective performance (a single misplaced GPU forces every all-reduce round across the fabric instead of one round in four), and the production lessons off the happy path — sticky scheduling, quota debugging ("why won't it preempt?"), fragmentation ("mostly unsolved for now"), and node hot swaps coordinated with checkpointing. The awkward arithmetic: ML jobs want powers of two, an NVL72 rack gives 72, so 64 is the practical unit and 8 GPUs strand per rack. Slides claim good placement is worth 2.7x on identical hardware, and fragmentation destroys it over time.
- **How**: Kueue TAS makes topology a scheduling request (required, preferred, sliced), plus configurable preemption for topology (kueue#13396: bigger jobs may move smaller ones; defrag happens on demand, not on a schedule). Includes a technique for testing placement without burning GPUs.
- **Where applicable**: Kueue on NVL72-class NVIDIA racks (CoreWeave/Cohere production). The power-of-two-vs-72 fragmentation issue and the preemption/defrag behaviors are specific to this hardware generation and to Kueue's implementation, but the "topology as a scheduling request" framing is general.

### One Workload to Rule Them All: Workload Aware Scheduling for Distributed AI Training on Kubernetes

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1250239) · [Slides](https://sessionize.com/download/cwawkeowbahlenpa~X12j4qP9jui29zi4gVBcRX.pdf~one_workload_to_rule_them_all_workload-aware_scheduling_for-distributed_ai_training_on-kubernetes.pdf) · [Recording](http://www.youtube.com/watch?v=3O1MewPx8oA)

Andrey Velichkevich (Apple)

- **Why**: The ecosystem previously solved gang scheduling four separate ways (Kueue, Volcano, KAI, CoScheduling plugin), each with its own APIs. Kubernetes 1.36/1.37's Workload and PodGroup APIs (KEP-4671) unify this in the scheduler itself — the structural fix for deadlock, piecemeal preemption, and disconnected roles in distributed training.
- **What**: The new API surface: `Workload` (declarative intent, PodGroupTemplate), `PodGroup` (runtime gang primitive with scheduling policy, topology constraints, disruption mode, DRA claim templates), and `CompositePodGroup` (hierarchical multi-group placement — e.g., prefill gang + decode gang under one composite). Workload-aware preemption with `DisruptionMode: Single/All` fixes piecemeal eviction; hierarchical topology levels in Kubeflow Trainer map TrainJob → zone → block → rack → nodes. TrainJob (KEP-3015) owns Workload composition through a plugin architecture, with JobSet and LeaderWorkerSet converging on the same APIs.
- **How**: The PodGroup scheduling cycle snapshots cluster state and runs a feasibility check over the group before any pod-by-pod binding; time-based scheduling (ETA-driven backfill) is on the roadmap via Trainer status callbacks.
- **Where applicable**: Broadly applicable — this is upstream Kubernetes, though alpha/beta staged (Workload/PodGroup/CompositePodGroup available in 1.37, off by default; Trainer v2.4 supports PodGroup). For anyone currently choosing between Kueue, Volcano, and KAI, this is the convergence path to track.

### Topograph - Your AI Cluster's Missing Live Transit Map

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1234985) · [Slides](https://sessionize.com/download/czaskechazdetzac~HgNn7CT41cS8qvvsm3bwfq.pdf~kubecon-na-2026-topograph.pdf) · [Session recording](http://www.youtube.com/watch?v=dPVKgyxce7g) · [Materials](https://github.com/dsx-ai-factory/topograph)

Dmitry Shmulevich (NVIDIA)

- **Why**: Every topology-aware scheduler — Kueue TAS, KAI, Slinky/Slurm — assumes accurate, current topology data exists in the cluster, and none of them solve that prerequisite. Collectives crossing spine boundaries and tensor-parallel workers split across fabrics are direct performance losses.
- **What**: Topograph (open source, dsx-ai-factory/topograph): discovers cluster network topology across cloud (GCP topology blocks, AWS, OCI, Crusoe, Nebius, Lambda, and more) and on-prem environments (NVIDIA DSX, InfiniBand via ibnetdiscover, SpectrumX, LLDP, NVML accelerator domains), normalizes it into a provider-independent canonical graph, and translates it into the format each consumer understands — Kubernetes node labels/annotations, NFD topology updater (KEP-2549), Slinky bridge ConfigMaps. Dynamic regeneration triggers pipeline updates on cluster change.
- **How**: "Providers discover, engines translate": pluggable discovery sources feed the canonical core model; per-engine translators emit scheduler-specific outputs. Roadmap extends to device-level topology — GPU-to-NIC paths across network rails and accelerator clique membership.
- **Where applicable**: Lightning-talk depth, but the gap it fills is universal for anyone deploying TAS on Kueue or Slurm. Works across heterogeneous sources because it deliberately decouples discovery from consumption — broadly applicable rather than NVIDIA-fabric-specific.

### When GPUs Become NUMA Nodes: Challenges Running Kubernetes with Memory-Coherent Hardware

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1229671) · [Slides](https://sessionize.com/download/flalopseizvanze~pW2ujMYKo5VmXnZbweriCF.pdf~kubecon-na-2026-when-gpus-become-numa-nodes_-challenges-running-kubernetes-with-memory-coherent-hardware.pdf) · [Recording](http://www.youtube.com/watch?v=s8iVl8zx8dk)

Kevin Klues (NVIDIA), Balbir Singh (NVIDIA)

- **Why**: GB200/GB300 exposed GPU HBM as standard NUMA nodes in one coherent address space — and it broke Kubernetes in ways nobody anticipated: CPU-only pods silently consuming GPU memory, pod memory limits firing on CUDA allocations, pods scheduling past memory pressure. This is the definitive account of what coherent memory does to the cluster stack.
- **What**: The failure catalog and the fix. NUMA mode's benefits (unified pointers — malloc valid on GPU, cudaMalloc valid on CPU; automatic OS migration; numactl placement) came at the cost of kubelet memory over-reporting (node capacity became 697Gi on a 512Gi DRAM box), a broken Pod API contract (memory.limit now bounding GPU HBM), and zero isolation (any container could malloc any GPU's memory). Two failed workarounds — memoryManager reservedMemory (fragile, breaks under dynamic MIG, must be added after driver load) and an NRI plugin restricting NUMA sets (extra component, doesn't fix limits) — preceded the real solution: CDMM (Coherent Driver-based Memory Management), a driver mode that keeps GPU memory off the OS NUMA tree while retaining NVLink-C2C coherence. CDMM became the driver default across coherent platforms in R615 (Oct 2026). Residual issue: phantom 0-byte NUMA nodes (34 nodes on one GB200) triggered a 2^34 ≈ 17B-iteration state explosion in kubelet's TopologyManager — fixed in Kubernetes 1.36 by iterating only NUMA nodes that actually host the device being allocated.
- **How**: Driver-level mode switch (`NVreg_CoherentGPUMemoryMode=driver|numa`); K8s-side patch to TopologyManager; long-term work continues under k/enhancements#5726.
- **Where applicable**: Specifically NVIDIA GB200/GB300/Vera Rubin-class hardware-coherent platforms (NVLink-C2C, not PCIe); GPU Operator defaults to CDMM on GB200. The pattern — coherent memory pools breaking cgroup/limits assumptions — will recur on any memory-fabric platform, so worth reading beyond the NVIDIA specifics.

### Fine-Tuning a Vision Language Model Across Hundreds of GPUs on Kubernetes

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1249812) · [Slides](https://sessionize.com/download/iovjahwecixhav~LVp5QMPYiXfiAXNjbsdmam.pptx~kubecon-vlm-kubernetes-v19.pptx) · [Recording](http://www.youtube.com/watch?v=Pf3Us20bfow)

Phelipe Fabres (AWS)

- **Why**: A full production blueprint for a 252-GPU (32-node B200) fine-tuning run over 50–80 TB of data — with two real, AWS-confirmed incident postmortems (one network, one hardware) rather than a happy-path architecture slide.
- **What**: The organizing insight: a training job is one group of 256 ranks, not 32 Pods, and one weak member stalls the other 255. The blueprint covers gang admission (Volcano, group placed within one network domain — one AZ for EFA), the crucial separation of Pod-network attachments (Multus) from the collective transport (NCCL, AWS OFI plugin, libfabric, EFA devices — EFA doesn't need Multus and Multus doesn't choose the transport), data pipeline (KEDA-bounded Jobs with idempotent publication, S3 + FSx for Lustre sized for overlapping bandwidth), and recovery (checkpoint-resume, health-check sidecars, NoSchedule taints, a single recovery owner that both stops the attempt and blocks new placement). The two incidents: an April network issue where collective behavior changed with message size (large-message benchmarks passed while real gradient-bucket sizes were slow — AWS confirmed), and an August thermal-throttling fault where a GPU passed every EC2 status check while running at 720MHz/88°C — "reachable isn't the same as useful."
- **How**: Test the transport from inside the training Pod, at your real message sizes, in your real image and placement (fi_info for provider availability, NCCL logs for the selected path, then one real application step, watching for the slowest rank not the average). Rehearse pulling one node on purpose and measure time-to-first-useful-step.
- **Where applicable**: AWS-specific services (EFA, FSx for Lustre, B200) but the failure taxonomy — fail to start, talk slow, starve, get sick — and the single-owner recovery pattern transfer to any large training fleet. Real-deployment signal is strong.

### Inside the Inference Load Balancer: Proxy/Controller Patterns for LLM Serving on Kubernetes

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1244501) · [Slides](https://sessionize.com/download/iymasqexxafxeki~n7W2Lmd7RRs1yguZjf72R3.pdf~kubecon-na-2026-inside-the-inference-load-balancer-final.pdf) · [Recording](http://www.youtube.com/watch?v=wNJVJ8PhFO0)

Qianru Lao (OpenAI), Lu Zhang (OpenAI)

- **Why**: LLM inference routing across clusters, accelerator-backed engines, capacity limits, and geography is a cloud-native systems problem, and this gives the reusable architecture rather than OpenAI internals.
- **What**: A generalized Inference Load Balancer split into a low-latency proxy data plane (applies routing weights, request-path signals, retries-with-cap, error penalties, load shedding) and a Kubernetes-operated control plane (computes source-cluster→engine weights from demand, engine capacity, TTFT/TBoT profiles, error rates, and network distance). The slides trace the evolution from the "early days" periodic feedback loop — EWMA/PID-like weight updates that "just worked" but oscillated slowly and hurt KV-cache hit rates — to an optimizer that minimizes expected end-to-end latency subject to hard constraints (route all demand, stay within effective engine capacity, non-negative weights). Three clean paths through the system: synchronous request path, async engine-signal feedback, async routing-weight pull — no request is ever blocked by the control plane, mirroring the kube-proxy/controller split.
- **How**: The control plane solves a constrained allocation problem per CPU-cluster/model; the data plane keeps local routing state refreshed asynchronously. A worked example shows why nearest-only routing fails (geographic demand/capacity mismatch with20 RPS spillover at one engine, 40 RPS spare at another).
- **Where applicable**: Explicitly generalized patterns, not OpenAI-specific metrics — multi-cluster, mixed-engine-fleet serving. Broadly applicable to anyone building inference gateways; the KV-cache-aware implications of routing oscillation connect directly to the cache-aware routing talk below.

### From GPU to Fleet. The llm-d KV Cache Hierarchy

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1334866) · [Slides (PPTX)](https://sessionize.com/download/lsaqpehqazopge~LeQeKgp3v2kAyQRYBteUcK.pptx~kubecon-na-2026-cloud-native-mysql.pptx) · [Slides (PDF)](https://sessionize.com/download/cvaxvedyahzekyay~RTF6h4qbATXPmK8nvZ6Yay.pdf~slides.pdf) · [Recording](http://www.youtube.com/watch?v=gC7GfYxrZgI)

Vita Bortnikov (IBM Research), Nishtha Jain (Google)

- **Why**: KV cache is the most constrained resource in LLM serving; keeping it only in HBM means every eviction discards expensive computation. The largest cache tier may already be the rest of the fleet.
- **What**: The full multi-tier hierarchy now in llm-d and vLLM: multi-tier offloading moves evicted KV blocks from GPU HBM to CPU memory to storage, extending effective capacity without recomputation; peer-to-peer sharing goes further, with llm-d tracking cluster-wide locations of reusable prefix data and a P2P tier in vLLM transferring KV blocks directly between pods — the fleet itself becomes a distributed cache. Concrete numbers: P2P transfer beats recomputation beyond ~2,000 shared tokens (up to 11x for reused prefixes); multi-tier caching gave 1.77x capacity and 2.15x throughput on a saturated 16-server deployment. (from abstract only)
- **How**: Tiered eviction with locality tracking at the router, and pod-to-pod KV block transfer for prefixes already resident elsewhere; the decision framework is locality vs transfer cost vs recomputation when choosing tiers.
- **Where applicable**: llm-d/vLLM serving stacks, multi-replica deployments with shared prefixes (agent workloads that resend conversation history are the canonical case). Benchmarks cited are on a16-server deployment — moderate scale, but the tradeoff framing transfers.

### What the Docs Don't Tell You: A Telecom's Year Operating Cache-Aware LLM Inference on Kubernetes

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1250865) · [Slides](https://sessionize.com/download/ffamweozqadjepu~hfh65a6hEfnjZYyzhZ4uEZ.pdf~kubeconna2026_what-the-docs-dont-tell-you.pdf) · [Recording](http://www.youtube.com/watch?v=5zMMBlLl_kg)

YoungJoon Jeong (AWS), Seol Heo (LG Uplus Corp.)

- **Why**: A year of production operating cache-aware inference routing across a dozen live services — the failure modes, cliffs, and numbers that maintainer talks omit. Strong real-deployment signal, unusually candid (several figures are still marked "to be updated" in the slides).
- **What**: The core decomposition: KV hit rate = ceiling (prompt layout) × placement (routing) × survival (KV tiers) — three factors with three different owners, and to reach 95% each must average above 98%. LG U+'s measured climb on 16 vLLM replicas (32 GPUs): load-aware71.6% → precise prefix routing on KV events 87.7% (TTFT 5.34s → 2.95s) → +240GB DRAM CPU tier 95.4% (2.20s) → self-describing KV events (EPP prediction accuracy 63% → 82%, pod switches per turn 24% → 16%) → max-num-seqs tuned 16 → 24 by watching preemptions (TTFT 0.39s). The cliffs the docs don't mention: load balancing splits one session across pods, duplicating prefix blocks and halving effective HBM; a block-size change or a variable field (working directory) early in the prompt collapses the hash-chain prefix ceiling; promoting a routing policy needs the same evaluation gate as promoting a model.
- **How**: Gateway (Bifrost) → Envoy + llm-d Router with precise prefix index and affinity filter → vLLM with CPU offloading; calibrated prefill throughput (19,000 tok/s) feeds the routing decisions. P/D disaggregation with RDMA strongly recommended over TCP for KV transfer.
- **Where applicable**: LG Uplus production stack on AWS; the playbook (measure your ceiling, own placement at the router, own survival at the tiers, gate every routing change on hit-rate/TTFT before shipping) transfers to any vLLM/llm-d deployment. Stack: Bifrost gateway, llm-d v1.0, Inference Extension v1.6.2, LMCache.

### Groundhog Pod: Scaling AI Inference with Kata Pod Snapshots

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1250683) · [Slides](https://sessionize.com/download/vxamzevsaofzeb~wd2UCYcWSbzKqKeTyvNRDr.pptx~groundhog-pod-kubecon-2026-rev2.pptx) · [Recording](http://www.youtube.com/watch?v=4FzdSErl41M)

David Justice (Microsoft), Roaa Sakr (Microsoft)

- **Why**: When a cluster needs another inference replica, image pull + model download + CUDA init + tensor loading takes minutes; pre-warming trades latency for cost. Neither scales — and this replaces both with VM snapshot/restore.
- **What**: Extensions to Kata Containers and Cloud Hypervisor that snapshot an entire pod VM, including GPU state, after model initialization; new pods restore in seconds. Because Kata runs each pod in a VM, the snapshot captures everything at once — a clean boundary process-level checkpointing can't match. The slides' timeline: cold start ~21s+ (with skipped steps for image/model/init) vs restore in roughly half a second to a second, with copy-on-write keeping density high. Also a path to confidential containers, keeping model weights invisible to infrastructure operators.
- **How**: GPU state coordination before the pod-VM snapshot; restore replays the saved CPU and GPU state onto new (compatible) hardware. Tradeoffs covered: snapshot size vs restore latency, and compatible CPU/GPU choices for restores.
- **Where applicable**: Requires Kata/VM-isolated pods with GPU snapshot support — Microsoft context (Azure Container Compute platform territory). The technique is broadly interesting to any serving fleet with bursty scaling; the confidential-inference angle adds a security use for the same machinery.

### Simulate, Evolve, Validate, Ship: AI-Discovered Algorithms for LLM Serving Stacks

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1245937) · [Slides](https://sessionize.com/download/fiwgaxxezlabmev~wvW1TdSGCGrLdpEnRZBkTF.pdf~simulate-evolve-validate-ship_-ai-discovered-algorithms-for-llm-serving-stacks.pdf) · [Recording](http://www.youtube.com/watch?v=UooQd0QU7go)

Jing Chen (IBM), Mert Toslali (IBM)

- **Why**: GPU-cluster experiments cost days and thousands of dollars per sweep, so promising serving strategies go untried. This is ML-for-infrastructure applied to the serving stack itself — with algorithms actually discovered, validated, and shipped upstream rather than proposed.
- **What**: An AI-assisted evolution loop: a CPU-based discrete-event simulator (BLIS, 200x faster than hardware — an hour of real serving runs in seconds) evaluates serving policies against SLO objectives; agentic evolution (Nous) searches policy variants offline; winners are validated on real GPU clusters and translated into production llm-d code. Three shipped llm-d contributions: a probabilistic admission controller (rejection probability = saturation⁵ × 300 — the exponent and constant were discovered, not hand-tuned) that cut critical-class p90 TTFT up to 97% at the cost of shedding 5–19 points more low-priority traffic; a soft-reflective flow-control ceiling with zero free parameters that rate-limits rather than hard-blocks sheddable requests (p99 TTFT13.6s → 263ms at near capacity, zero rejections, reasoning throughput +64%); and residency-aware LoRA routing. All three are merged upstream and enable via a single YAML change.
- **How**: Inner loop (plan → experiment in BLIS → learn → evolve) promotes candidates to an outer Sim2Real loop where agent-built mappers translate simulator signals to llm-d signals, Tekton pipelines run build+test gates, and only hardware-validated winners become PRs — full provenance from discovered-in-simulation to merged.
- **Where applicable**: llm-d/vLLM stacks today; the methodology (reserve hardware for validation, not discovery) transfers to any serving or infrastructure control problem. Validation scale is modest (2–4x H100, Qwen3-14B) — treat magnitudes as directional, directions as confirmed.

### How Anthropic Almost Melted GKE (And the PRs That Saved It)

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1247612) · [Slides](https://sessionize.com/download/icranqeiumfaqye~4hLi7jR1wGapRpfqmTXsrM.pdf~kubecon-na-2026-how-anthropic-almost-melted-gke-flattened-hd-lossless.pdf) · [Recording](http://www.youtube.com/watch?v=QuoQlCSXQbA)

Maciek Różacki (Google), Jian Cheung (Anthropic)

- **Why**: At 50,000 nodes, component failure is a statistical certainty — but total control-plane collapse shouldn't be. The most valuable content here is the pattern: localized anomalies turning into cascading fleet-wide stalls because Kubernetes' self-healing lost graceful degradation, and the upstream PRs that restored blast-radius isolation.
- **What**: Six joint Google/Anthropic war stories from running production AI workloads on GKE at50K nodes, including a CNI startup probe that couldn't outlast its own informer sync and an APF (API Priority and Fairness) cost-misestimation that triggered master OOMs. For each: the exact failure mode, the joint debugging path, and the upstream PR that enforced isolation. Forward-looking community work: queue isolation and stateless controllers. (from abstract only)
- **How**: The failures share a shape — feedback loops between controllers, probes, and the API server where each participant's defensive behavior amplifies the others'. Fixes land as upstream Kubernetes PRs, not GKE patches.
- **Where applicable**: Hyperscale (tens of thousands of nodes) with dense AI workload objects — GKE/Anthropic specific in detail, but the upstream fixes benefit every large cluster. Pair with the linked-runners talk below: this is the "fix Kubernetes in place" path; that one is the "step outside Kubernetes" path.

### Pushing Beyond the Breaking Point: Linked Runners and TEEs for Frontier AI

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1250522) · [Slides (PPTX)](https://sessionize.com/download/lsaqpehqazopge~LeQeKgp3v2kAyQRYBteUcK.pptx~kubecon-na-2026-cloud-native-mysql.pptx) · [Slides (PDF)](https://sessionize.com/download/cvaxvedyahzekyay~RTF6h4qbATXPmK8nvZ6Yay.pdf~slides.pdf) · [Recording](http://www.youtube.com/watch?v=0J5SqBQwcTU)

David Porter (Google), Evan Sheng (Anthropic), Ning Liao (Google)

- **Why**: The radical alternative when fixing Kubernetes in place isn't enough: at massive node scale the explosion of Nodes, Pods, and Leases melts the API server and bottlenecks etcd — and strict enclaves for multi-billion-dollar model weights make privileged Kubelets a liability in the first place.
- **What**: A production-tested rethinking of Kubernetes architecture for frontier training and serving: complete separation of the control plane from the execution data plane. Compute is abstracted into "linked runners," the CRI protocol is extended, Kubelet overhead is eliminated, and traditional Node objects are bypassed entirely — while retaining dynamic multi-host topology scheduling and a zero-trust environment for the most critical AI workloads. (from abstract only)
- **How**: Control plane operates on runner abstractions rather than Nodes; topology scheduling spans multiple hosts dynamically; TEE-based enclaves protect weights from insider threats including the infrastructure operators themselves.
- **Where applicable**: Google/Anthropic production-tested at extreme scale with strict enclave requirements — an org-specific architecture today. Signals where frontier-AI operators think Kubernetes' Node-centric model stops working, which matters for anyone planning multi-thousand-GPU platforms.

### From Zero to GPU Cloud: 12 months building Mistral Compute on top of Open Source

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1238395) · [Slides](https://sessionize.com/download/czaolgegbafzerna~NFVmAsfST39GVymruu2C1e.pdf~from-zero-to-gpu-cloud.pdf) · [Recording](http://www.youtube.com/watch?v=-5gmLoBnfWw)

Léonard Suslian (Mistral AI)

- **Why**: A sovereign GPU cloud built from empty racks to5,000 hosts in ~16 months entirely on CNCF open source — the deepest physical-ops retrospective in the program, and a reference architecture for Kubernetes-as-a-service on bare metal.
- **What**: One NVL72 rack = 18 Kubernetes nodes (Grace arm64), one NVLink domain, shared power and liquid cooling; 90% GPU hosts across GB200/GB300 NVL72 and B300 HGX, growing toward 200MW. The stack: Cluster API + Metal3 + Kamaji hosted tenant control planes (dedicated etcd per tenant, via etcd-druid) + Sveltos/Argo CD + Cilium + NetBox + Kea DHCP + Slinky (Slurm). They replaced Ironic with their own provisioner ("Unironic," 350K events/day) after hitting Ironic's scaling and debuggability limits, and put BMC behavior in CI with real vendor firmware running in QEMU. The surprises are gold: the first 4,000-host scaling problem was SNAT port exhaustion (98,269 NAT mappings, 99.96% of the table) not etcd; one slow disk's32s fsync stalls restarted two tenant control planes four times in four minutes; 5M DHCP DISCOVERs from BMC and DPU ports flooded Kea and sent 857 GB300 nodes Unknown in a way that looked exactly like a control-plane outage; arm64 broke every x86 assumption in iPXE, UEFI entries, and efibootmgr; per-model Redfish boot-order quirks (accepted, never applied) forced per-hardware boot profiles; on NVL72, capacity, power budgeting, telemetry, and break-fix (4 GPUs, all 72 NVLinks up) are per-rack, and 21 of 144 alert rules watch coolant. Also: a scoped AI agent for last-resort BMC break-fix (184 runs/week, one pod per host, 30-minute kill switch, can't mark a host fixed itself).
- **How**: Everything declarative and in Git; racks and devices as Kubernetes objects (RackAssignment, DeviceAssignment) with topology labels parsed from NetBox; each BMC quirk encountered in production became a CI test; NVSentinel automates GPU failure → quarantine → OOB reboot → break-fix ticket with no human in the loop.
- **Where applicable**: Mistral-specific in detail, but explicitly offered as a reference architecture — the potholes (SNAT, DHCP sizing, etcd disk isolation, arm64, Redfish variance, rack-granular ops) apply to any bare-metal GPU fleet build. Deep physical datacenter content delivered from a cloud-native starting point.

### Beyond Provisioning: Multi-Tenancy, Rack Awareness, and Declarative Networking in Metal3

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1289661) · [Slides](https://sessionize.com/download/cwanyeugxayjerga~sSxDWE1TtxqhFvLUgVqTFW.pdf~beyond-provisioning_-multi-tenancy-rack-awareness-and-declarative-networking-in-metal3-kashif-khan-sunnatillo-samadov.pdf) · [Recording](http://www.youtube.com/watch?v=10Ft8fkDpr0)

Kashif Khan (Ericsson), Sunnatillo Samadov (Ericsson)

- **Why**: Bare metal became declarative, but tenancy, placement, and switch wiring stayed manual. This closes all three gaps inside Metal3 — including the rare talk that automates ToR switch VLANs as part of host provisioning.
- **What**: Three Metal3 extensions: (1) Multi-tenancy via `HostClaim` + `HostDeployPolicy` — tenants claim hosts by capability selector from a shared pool, admins approve namespaces, BMC credentials and hardware details never leak across namespace boundaries; binding requires both sides' agreement, default deny. (2) Failure domains — one rack label per BareMetalHost plus declared failure domains on the Metal3Cluster, and Cluster API semantics spread control-plane nodes across racks so losing a rack doesn't lose quorum. (3) ToR automation — `BareMetalSwitch` (address, driver, credentials) and `HostNetworkAttachment` (access mode, native VLAN) as Kubernetes resources; LLDP-discovered host-to-switch-port mapping lets Metal3 configure the port VLAN at provisioning and revert it at decommission, with no manual switch CLI.
- **How**: Ironic drives networking-generic-switch (Netmiko SSH/CLI or NETCONF/OpenConfig) at provision/deprovision time; the operator declares intent once and Metal3 applies and restores it. Live demos of all three flows.
- **Where applicable**: Metal3 v0.14.0+ (networking feature-gated; tenancy alpha). Works with any switch supported by the networking-generic-switch drivers — broadly applicable to shared bare-metal fleets for AI, edge, and sovereign platforms.

### From Packets to Paychecks: eBPF-Based Network Cost Attribution at Scale

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1247749) · [Slides](https://sessionize.com/download/cbanvehochauco~GKVmafFAGpT4uEmyV83Arq.pdf~kubecon-na-26-from-packets-to-paychecks.pdf) · [Recording](http://www.youtube.com/watch?v=n_Zgd7lAeqU)

Aanchal Khandelwal (Adobe), Brian Ugie (Adobe)

- **Why**: Cloud bills show egress as one line item across 85+ multi-tenant clusters; chargeback only works if teams trust the attribution. An eBPF production pipeline making per-tenant network cost explainable — and an honest account of the scaling pain.
- **What**: Retina eBPF agents (packetparser plugin, one advanced bytes-per-flow metric) capture pod-level flows across 400K pods in 31K namespaces; a classifier maps destination IPs to billing categories via most-specific-CIDR matching against VPC route-table snapshots (Local, Internet, Transit Gateway, Peering, VPC Endpoint, cross-AZ/cross-region modifiers that mirror how AWS actually bills); the billing team splits each category's bill by namespace byte share. Spend distribution from one month: Internet 45.5%, shared AWS services 20.9%, TGW 18.3%, cross-AZ 14.1%, ~0% same-AZ. Why Hubble wasn't enough: egress-only view, one-ended ownership, flow counts rather than bytes (flow-count split would charge the wrong team — 90% of flows, 1GB, vs 10% of flows, 49GB). The scaling truth: ~630 Prometheus shards, ~31 TiB memory, 1M active series per shard, a 15-minute classification budget that runs overflow when queries slow, and per-cluster hand-tuning of shard counts/memory/disk that remains open.
- **How**: hashmod-sharded Prometheus scraping (1–25 shards per cluster, 2h retention, recording rules every 3 min) → classification CronJob pulling shard outputs against a topology ConfigMap → S3 → billing join. Every cost traces back to a flow and a route — explainability is a first-class design requirement.
- **Where applicable**: Adobe multi-tenant AWS at fleet scale; the CIDR classifier copies the cloud's own routing logic, so the pattern ports to other providers by swapping the category map. Not a victory lap — the metrics-backend scaling problem is explicitly unsolved and community input invited.

## Adjacent

### Cloud Native Infrastructure in the AI Era: A TAG Infrastructure Panel

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1289642) · [Slides](https://sessionize.com/download/cpaqreophacfeyka~BxL2r3ApS8yYZuh13eBiBC.pdf~final-2026-kubecon-na-tag-infrastructure-panel.pdf) · [Recording](http://www.youtube.com/watch?v=WQ1q68vETAY)

Dylan Page (SFCompute), Kashif Khan (Ericsson), Xing Yang (VMware by Broadcom), Mesut Oezdil (MC Modern Containers GmbH), Alexa Griffith (Red Hat)

- **Why**: The frame for the whole program: AI workloads are dragging cloud native back down the stack, into GPUs, bare metal, and datacenter realities the ecosystem spent a decade abstracting away. This panel is where the community turns operator pain into priorities — useful context on which gaps become next year's projects.
- **What**: TAG Infrastructure co-chairs and tech leads on where operators report the stack falling short and how that becomes community work. Current initiatives from the slides: Data Storage in Cloud Native AI (published — data lakes, caching, vector DBs for training/inference/agents), CNCF Storage Landscape V3 (published), Infrastructure Lifecycle Framework for provisioning across public/private/hybrid (in progress), Telco AI Native (new), and AI for Science reference architecture (in progress).
- **How**: Panel format — bring production gaps, they become initiatives; the Infrastructure Lifecycle work is the one most directly relevant to the bare-metal/provisioning themes above.
- **Where applicable**: Community-direction session, not a technique; relevant to anyone deciding where to spend upstream contribution effort.

## Wildcard

### Maintaining at Agent Speed with Hive Commons

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1331660) · [Slides (PPTX)](https://sessionize.com/download/lsaqpehqazopge~LeQeKgp3v2kAyQRYBteUcK.pptx~kubecon-na-2026-cloud-native-mysql.pptx) · [Slides (PDF)](https://sessionize.com/download/cvaxvedyahzekyay~RTF6h4qbATXPmK8nvZ6Yay.pdf~slides.pdf) · [Recording](http://www.youtube.com/watch?v=TidpxLvNwFU)

Andy Anderson (IBM Research)

- **Why**: 5,292 PRs merged in 90 days across 17 repositories —3,772 of them opened by autonomous agents that triage, fix, and merge through the same CI gates as humans. Whatever you think of AI agents, this is a data point on where open-source maintenance is heading.
- **What**: A five-minute maintainer's account of what actually changes: what the agents handle well, what they consistently get wrong, and — the interesting claim — why the failures are almost never the code they write.
- **How**: Agents run the full human-contributor pipeline: issue triage, fix, CI gates, merge.
- **Where applicable**: One project's (Hive Commons) experience in a lightning-talk format — a signal, not a study. Relevant to anyone who maintains or consumes open-source infrastructure, which is to say everyone in this digest.

### No Network? No Problem: How We Designed for Kubernetes nodes Running in Air-Gapped VPCs

**Links:** [Abstract](https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1241594) · [Slides](https://sessionize.com/download/hjaxbepjatteno~ag3sFDMbwUYGYrMuSTEeBG.pdf~kubeconna26.pdf) · [Recording](http://www.youtube.com/watch?v=vnYfzOENEDQ)

Shachar Tal (Palo Alto Networks)

- **Why**: A genuinely surprising transport design: Kubernetes node connectivity without any network path — over cloud object storage. Not something you'd search for, but a memorable exercise in what "control-plane connectivity" actually requires.
- **What**: For zero-egress VPCs running security-scanning workloads (disk side-scanning of VMs and PVs for SBOMs, malware, agent harnesses, MCP servers), Konnectivity's gRPC agent→server channel is unusable — there's no route to the API server at all. A fork replaces the gRPC link with cloud object storage accessed via private endpoints as a rendezvous medium: kubectl exec and kubectl logs sessions are multiplexed as sequenced bucket objects, with the proxy-server and proxy-agent coordinating ordered, reliable delivery with no persistent connection. Measured results from the slides: sub-second interactive latency, ~$5.20 per instance-month, ~4% of compute costs, with truncated exponential backoff and regional-bucket polling as the cost optimizations.
- **How**: Store-and-forward messaging over bucket objects with polling agents per region where VMs run; the design tradeoffs (latency, cost, cluster networking) are covered explicitly.
- **Where applicable**: Palo Alto Networks' air-gapped scanning use case; niche by definition, but the bucket-as-transport pattern is a legitimately novel answer for any zero-egress or highly constrained-connectivity environment. The speaker notes KEP-6313 ("hermetic pods") as the upstream future of this space.

## Themes

- **Topology is now a scheduling requirement, and it went upstream fast.** Anthropic's custom scheduler, Kueue TAS, and the Workload/PodGroup APIs (beta in 1.37) all treat the interconnect — NVLink domains, TPU torus slices, PCIe roots, rack boundaries — as the scheduling domain. Three years ago this was HPC niche; it is now core Kubernetes API surface, with placement worth 2.7x on identical NVL72 hardware.
- **DRA is replacing device plugins and Multus as the hardware integration point.** NIC queues, SR-IOV VFs, GPU:NIC rail alignment, and RDMA devices are all moving into ResourceClaims with topology-aware scheduler placement — and `defaultNetwork: None` (KEP-6313) points at Pods skipping the CNI entirely. Watch this space: three of the picks are early snapshots of one architectural shift.
- **AI dragged cloud-native back down to the physical layer.** NUMA-exposed GPU HBM breaking kubelet accounting, NVL72 racks as the unit of capacity/power/break-fix, ToR switch VLANs as provisioning steps, Redfish BMC quirks in CI, coolant alerting — the ecosystem is re-learning datacenter operations it spent a decade abstracting away.
- **Kernel-bypass traffic breaks Kubernetes assumptions, and hardware enforcement fills the gap.** RDMA is invisible to every policy engine (solved at the NIC); coherent GPU memory breaks cgroup limits (solved in the driver with CDMM). Expect more of this pattern as accelerators and fabrics bypass the stack Kubernetes was designed around.
- **LLM serving matured into a distributed-systems discipline inside Kubernetes.** KV-cache hierarchies with fleet-wide P2P sharing, cache-aware routing with measured production numbers (71.6% → 95.4% hit rate, 12.5s → 0.39s TTFT), proxy/controller inference load balancers, and routing policies that now need evaluation gates like models — plus AI-discovered serving algorithms validated in simulation before touching GPUs.
- **Control planes at 4K–65K nodes fail in unglamorous ways, and the postmortems are landing upstream.** SNAT table exhaustion before etcd, one slow disk restarting two control planes, DHCP floods masquerading as outages, APF cost misestimates causing master OOMs — the fixes arrive as upstream PRs (blast-radius isolation, queue isolation, stateless controllers) or as radical exits (linked runners with no Node objects at all).
