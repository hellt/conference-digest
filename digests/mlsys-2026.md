<!--
conference: MLSys 2026
source_url: https://mlsys.org/virtual/2026/papers.html?filter=titles
generated: 2027-01-01
registry_key: mlsys-2026
written_by: ToFaRev (zai-org/GLM-5.4)
-->

# MLSys 2026

MLSys this year is dominated by AI infrastructure, so most of the value for a networking and identity PM is in how training and inference systems use the fabric: RDMA point-to-point transports, Ethernet/RoCE fabrics, interconnect-aware placement and collectives. The identity and cloud-native networking coverage is thin. The only eBPF paper is a profiler, and there is nothing on service mesh, Kubernetes networking or workload identity.

All write-ups below are from abstract only. Every attempt to open the paper pages was blocked by the host's browser check, so methodology and limitation details are not verified beyond what the authors state in their abstracts. The program text does not list author affiliations; where one is named, it is because the abstract states it.

## Core

### fabric-lib: RDMA Point-to-Point Communication for LLM Systems

**Links:** [Abstract](https://openreview.net/forum?id=SjVa05wEiY) · [Paper](https://openreview.net/pdf?id=SjVa05wEiY)

Nandor Licker, Kevin Hu, Vladimir Zaytsev, Lequn Chen (the code is published under the Perplexity AI GitHub organisation; author affiliations are not listed in the program)

- **Why**: LLM serving is moving from collectives to ad hoc, one-sided transfers between specific GPUs. KV-cache handoff in disaggregated inference, MoE expert dispatch and RL weight updates all need this. Today those transfers are tied to one NIC vendor, which is a portability problem for anyone buying or operating fabrics.
- **What**: A library that presents one uniform point-to-point interface over different NICs, shown at 400 Gbps on both NVIDIA ConnectX-7 and AWS Elastic Fabric Adapter (EFA). It is positioned as a complement to collectives, not a replacement. (from abstract only)
- **How**: It exposes one-sided `WriteImm` operations with an `ImmCounter` primitive for completion notification. It makes no ordering assumptions about the underlying transport and manages several NICs per GPU transparently.
- **Where applicable**: The three demonstrations are production systems: KV-cache transfer with dynamic scaling, RL weight updates for trillion-parameter models in 1.3 seconds, and MoE dispatch/combine that beats DeepEP decode latency on ConnectX-7. Only two NICs are shown, and EFA is specific to AWS. It is open source, so it is broadly usable rather than tied to one operator.

### SAKURAONE: An Open Ethernet–Based AI HPC System and Its Observed Workload Dynamics in a Single-Tenant LLM Development Environment

**Links:** [Abstract](https://openreview.net/forum?id=n7o6C3p3wk) · [Paper](https://openreview.net/pdf?id=n7o6C3p3wk)

Fumikazu Konishi, Yuuki Tsubouchi, Hirofumi Tsuruta (SAKURA Internet Research Center, as stated in the abstract)

- **Why**: This is a top-100 class GPU cluster built entirely on an open networking stack: 800 GbE, SONiC and RoCEv2. It is useful as a worked reference for a vendor-neutral Ethernet fabric at a modest scale, with measured numbers.
- **What**: A 100-node system with eight H100 GPUs per node and a 2 PB all-flash Lustre filesystem. It is ranked 49th on the ISC 2025 TOP500 list. The abstract gives 33.95 PFLOP/s on HPL, 396.295 TFLOP/s on HPCG and 339.86 PFLOP/s on HPL-MxP with FP8. It is described as the only top-100 system on a fully open networking stack. (from abstract only)
- **How**: The fabric is a rail-optimized 800 GbE leaf–spine design running RoCEv2 over SONiC, on the KOKARYOKU PHY bare-metal GPU platform. On the workload side, a single research project had exclusive use of the cluster. Small jobs dominated by count while a few large jobs took most GPU time, and use shifted from large to mid-scale jobs as the project moved from initial training to iterative refinement.
- **Where applicable**: The fabric design is general and vendor-neutral. The utilization findings come from one single-tenant LLM project on 100 nodes, so they do not necessarily hold for multi-tenant fleets or larger clusters.

### SHIP: SRAM-Based Huge Inference Pipelines for Fast LLM Serving

**Links:** [Abstract](https://openreview.net/forum?id=IZaXDwDtL1) · [Paper](https://openreview.net/pdf?id=IZaXDwDtL1)

Andrew Bitar, Aravind Vayalapra, Boarui Zhou, et al. (Groq, as stated in the abstract)

- **Why**: It is a production account of a scale-up design that gives up HBM for SRAM and depends entirely on its interconnect. It is a useful contrast to GPU clusters where the network carries collectives.
- **What**: A review of Groq's first-generation system, running as a public cloud serving hundreds of billions of tokens daily. It reports low latency with efficiency held across different prefill-to-decode ratios and context lengths. (from abstract only)
- **How**: Three parts are described: a synchronous, low-diameter interconnect that scales to thousands of chips; serving optimizations that work within a small memory capacity; and a large pipeline design that stays efficient as traffic mix changes.
- **Where applicable**: Specific to Groq's own silicon and interconnect. The transferable part is the design point, where the fabric is synchronous and the memory is small, not a technique you can apply to GPU hardware.

### NEST: Network- and Memory-Aware Device Placement for Distributed Deep Learning

**Links:** [Abstract](https://openreview.net/forum?id=jpIoO2zSKA) · [Paper](https://openreview.net/pdf?id=jpIoO2zSKA)

Irene Wang, Vishnu Venkata, Arvind Krishnamurthy, Divya Mahajan (affiliations not listed in the program)

- **Why**: Placement decisions decide how much traffic a training job puts on the fabric. This is one of the few papers that treats the network as an input to placement rather than an afterthought, and it aims at joint design of parallelism and interconnect.
- **What**: A framework that chooses hybrid parallelism strategies using network, compute and memory constraints together. It reports up to 2.43x higher throughput than existing baselines, with better memory efficiency and scalability. (from abstract only)
- **How**: Structured dynamic programming runs over an operator graph annotated with per-layer parallelism choices (tensor, expert, sequence, context), explicit allreduce latencies for hierarchical or arbitrary networks, and memory and compute profiles. Pipeline, data and ZeRO partitioning are composed on top, so co-location, network latency and memory feasibility are optimized together.
- **Where applicable**: It is a general technique, evaluated on several hardware and network configurations, and the code is open source. Its quality depends on how accurate the supplied allreduce latency and memory profiles are for your fabric.

### TokenWeave: Efficient Compute-Communication Overlap for Distributed LLM Inference

**Links:** [Abstract](https://openreview.net/forum?id=rh2Ylffkq6) · [Paper](https://openreview.net/pdf?id=rh2Ylffkq6)

Raja Gond, Nipun Kwatra, Ramachandran Ramjee (affiliations not listed in the program)

- **Why**: Even on NVLink, the abstract puts tensor-parallel communication overhead at 20%. The usual overlap tricks are not enabled by default in vLLM, SGLang or TensorRT-LLM because they hurt low-latency serving at small batch sizes. This paper claims to close that gap.
- **What**: A method for overlapping communication with computation at token counts as small as 1024. It reports up to 1.28x lower latency and up to 1.19x higher throughput. In some settings it performs better than a comparable model with all communication removed. (from abstract only)
- **How**: It identifies RMSNorm as the operation to fuse with communication, and implements a fused AllReduce–RMSNorm kernel. The kernel uses the NVSHARP/Multimem multicast feature of recent GPUs so that communication and normalisation together need only 2–8 streaming multiprocessors, leaving the rest for compute.
- **Where applicable**: It depends on NVLink SHARP and Multimem support, demonstrated on an 8xH100 DGX system, and the abstract names Hopper and Blackwell as the supporting generations. It does not carry over to scale-out Ethernet or RoCE fabrics. The source code is available.

### CSLE: A Reinforcement Learning Platform for Autonomous Security Management

**Links:** [Abstract](https://openreview.net/forum?id=QGuRWjFsnm) · [Paper](https://openreview.net/pdf?id=QGuRWjFsnm)

Kim Hammar (affiliation not listed in the program)

- **Why**: Autonomous control of defensive actions (segmentation, flow control, recovery) is a recurring goal in network security, and most reinforcement-learning work in this area never leaves the simulator. This paper tries to close that gap.
- **What**: A platform that combines an emulation system, which reproduces parts of a target system in a virtualized environment, with a simulation system, where the defensive strategies are learned. It reports near-optimal security management in an environment that approximates a real system. (from abstract only)
- **How**: Measurements and logs from the emulation are used to identify a system model, such as a Markov decision process. Strategies are trained cheaply in simulation on that model, then evaluated and refined in emulation.
- **Where applicable**: The four use cases are flow control, replication control, segmentation control and recovery control. The results are from an emulation that approximates a real system, not from a production deployment, so the value in a live network is not yet shown.

## Adjacent

### Unleashing Scalable Context Parallelism for Foundation Models Pre-Training via FCP

**Links:** [Abstract](https://openreview.net/forum?id=MPVycRsIn6) · [Paper](https://openreview.net/pdf?id=MPVycRsIn6)

Yilong Zhao, Xiaonan Nie, Kan Zhu, et al. (affiliations not listed in the program)

- **Why**: Context parallelism normally assumes a fixed ring communication pattern. This paper shows what changes when the communication pattern is freed from that topology.
- **What**: A context-parallelism scheme that shards and schedules sequences at block granularity, to handle wide variation in sequence length. It reports near-linear scaling to 256 GPUs and 1.13x–2.21x higher attention MFU. (from abstract only)
- **How**: Sequence blocks from short and long sequences are bin-packed across workers, and blocks are exchanged by arbitrary peer-to-peer communication instead of a ring.
- **Where applicable**: Shown on up to 256 NVIDIA GPUs. The flexible peer-to-peer pattern makes more demands of the fabric than a fixed ring, which matters on Ethernet or RoCE designs; the abstract does not say which network it was tested on.

### DreamDDP: Accelerating Low-Bandwidth Geo-Distributed LLM Training with Layer-wise Partial Synchronization

**Links:** [Abstract](https://openreview.net/forum?id=cnvw0mbZQp) · [Paper](https://openreview.net/pdf?id=cnvw0mbZQp)

Zhenheng Tang, Zichen Tang, Junlin Huang, et al. (affiliations not listed in the program)

- **Why**: It is aimed directly at training across data centers where bandwidth between sites is the bottleneck.
- **What**: A training framework that syncs only some layers per iteration instead of the whole model, with convergence guarantees comparable to synchronous SGD. It reports 1.49x–3.91x speedups over leading baselines. (from abstract only)
- **How**: Local SGD is relaxed so that a subset of layers is synchronised after a given number of iterations. Parameter synchronisation is overlapped with computation without extra GPU memory, using a schedule derived from fine-grained per-layer profiling.
- **Where applicable**: Evaluated on 32 GPUs with ResNet-18, ResNet-50, GPT-2 and Llama-2. That is a small test for the data-center-to-data-center scenario it targets, so treat the scaling claims with caution.

### ProfInfer: An eBPF-based Fine-Grained LLM Inference Profiler

**Links:** [Abstract](https://openreview.net/forum?id=tYHWS7YPof) · [Paper](https://openreview.net/pdf?id=tYHWS7YPof)

Bohua Zou, Debayan Roy, Dhimankumar Airao, et al. (affiliations not listed in the program)

- **Why**: It is not a networking paper, but it shows the same eBPF technique the PM knows from network observability, attaching probes to running code without changing it, applied to a new target.
- **What**: A profiling tool for LLM inference engines that gives operator-level visibility without recompiling, at under 4% runtime overhead. It produces views of operators, graphs, timelines and hardware counter trends. (from abstract only)
- **How**: eBPF probes are attached dynamically to runtime functions at several layers. It is demonstrated on llama.cpp and intended for resource-constrained edge devices.
- **Where applicable**: Requires a runtime whose functions can be probed, demonstrated on llama.cpp-style engines. It is a general technique for userspace profiling.

### ADR: AN AGENTIC DETECTION SYSTEMFORENTERPRISE AGENTIC AI SECURITY

**Links:** [Abstract](https://openreview.net/forum?id=7B91Naeszw) · [Paper](https://openreview.net/pdf?id=7B91Naeszw)

Chenning Li, Pan Hu, Justin Xu, et al. (deployed at Uber, as stated in the abstract; author affiliations are not listed in the program)

- **Why**: Securing AI agents that act through the Model Context Protocol is becoming an enterprise security problem. This is a large production deployment, which is rare for this topic.
- **What**: A detection and response system for AI agents that collects agent-level telemetry, red-teams itself before deployment and runs a two-stage online detector. It reports over ten months in production, 7,200 unique hosts and 10,000 agent sessions daily. On its own benchmark of 302 tasks it reports zero false positives and detection of 67% of attacks. (from abstract only)
- **How**: A sensor captures agentic telemetry including reasoning and the causal chain from intent to action. An explorer generates hard attack examples for testing. The detector runs fast triage first and context-aware reasoning second, to keep inference cost down.
- **Where applicable**: Production results are specific to Uber's environment and MCP-based agents. The benchmark and the two-tier detection design are reusable elsewhere.

### GUARD: SCALABLE STRAGGLER DETENTION AND NODE HEALTH MANAGEMENT FOR LARGE-SCALE TRAINING

Guanliang Liu, Abhinandan Patni, Congzhu Lin, et al. (affiliations not listed in the program)

- **Why**: Slow-but-working nodes are hard to tell apart from network problems, and both waste large training runs. This paper reports what continuous health management delivered on production pretraining.
- **What**: A system that finds slow nodes and qualifies machines before they join production jobs. The abstract reports up to 1.7x higher mean FLOPs utilization, step-time variance falling from 20% to 1%, and longer mean time to failure. (from abstract only)
- **How**: Lightweight monitoring runs online during training, alongside an offline sweep that systematically tests and qualifies nodes. Together these are said to catch long-running slowdowns that NCCL tests and GPU burn-in miss.
- **Where applicable**: The numbers come from large foundation-model pretraining at one operator. The approach is general, though the thresholds are likely to be specific to its hardware.

### MLCommons Chakra: Advancing Performance Benchmarking and Co-design using Standardized Execution Traces

**Links:** [Abstract](https://openreview.net/forum?id=s2WcSv2Hzt) · [Paper](https://openreview.net/pdf?id=s2WcSv2Hzt)

Srinivas, Andrey Balogh, Brad B, et al. (industry-wide collaboration adopted by MLCommons, as stated in the abstract; author affiliations are not listed in the program)

- **Why**: A common format for what a distributed job actually does (compute, memory, communication and their dependencies) lets network designers evaluate fabric options against real workloads instead of synthetic collectives.
- **What**: An open format for execution traces of distributed AI/ML workloads, plus tools to collect, analyse, generate and replay them. It includes analysis of traces from production AI clusters and case studies. NVIDIA, AMD, Meta, Keysight and HPE are named among the contributors. (from abstract only)
- **How**: Workloads are represented as graphs of compute, memory and communication operations with their data and control dependencies, timing and resource constraints. Simulators, emulators and replay tools consume the same traces.
- **Where applicable**: It is a vendor-neutral open standard meant for broad use across simulators and hardware vendors.

### Optimizing Deployment Configurations for LLM Inference

**Links:** [Abstract](https://openreview.net/forum?id=gEbKQeIdxB) · [Paper](https://openreview.net/pdf?id=gEbKQeIdxB)

Sungmin Cho, Jaewon Lee, Chunqiang Tang, et al. (Meta, as stated in the abstract)

- **Why**: The choice of parallelism and runtime is really a choice about how much traffic the deployment puts on each tier of the interconnect. This is operating experience from serving nearly one billion monthly active users.
- **What**: A systematic method for searching millions of deployment configurations for the highest throughput that still meets latency SLOs. It covers trade-offs between runtime designs, why the best parallelism differs between prefill and decode, hardware heterogeneity across H100, H200 and MI300X, and the system effects of MoE architectures. (from abstract only)
- **How**: The abstract does not describe the method in detail beyond a systematic analysis of millions of configurations on Llama models.
- **Where applicable**: Production experience at Meta. The method is transferable, but the specific conclusions depend on its hardware mix and workloads.

### Sparing Strategies to Minimize Reliability Impact On Large Training Jobs

**Links:** [Abstract](https://openreview.net/forum?id=18jPgte2tM) · [Paper](https://openreview.net/pdf?id=18jPgte2tM)

Kevin Quirk, Matthew Lennie, Ehsan K. Ardestani, et al. (Meta, as stated in the abstract)

- **Why**: How many spares to hold, and in what block size, is a topology and capacity question for every large training cluster.
- **What**: An analytical model with closed-form expressions for choosing spare compute block size, the number of spare blocks and spare GPU trays. A simulation cross-checks the model. (from abstract only)
- **How**: The abstract does not describe the model's assumptions or the input failure rates it needs.
- **Where applicable**: Applied in Meta's infrastructure. The paper describes the recommendations as first-order, so they should be re-derived for a different cluster size or topology.

### Blueprint, Bootstrap, and Bridge: A Security Look at NVIDIA GPU Confidential Computing

**Links:** [Abstract](https://openreview.net/forum?id=t9RDCO1aL7) · [Paper](https://openreview.net/pdf?id=t9RDCO1aL7)

Zhongshu Gu, Enriquillo Valdez, Salman Ahmed, et al. (affiliations not listed in the program)

- **Why**: If confidential computing on GPUs is to be trusted for multi-tenant or cross-organisational workloads, someone has to check that data is protected on every path, including the CPU-to-GPU link. The system is proprietary and hard to inspect.
- **What**: A security analysis that pieces together how NVIDIA GPU Confidential Computing is built, how its protections are set up at boot, and whether data stays protected on each transfer path between the trusted CPU and GPU. All findings were reported to NVIDIA's Product Security Incident Response Team. (from abstract only)
- **How**: The authors reconstruct the architecture, focusing on the specialised hardware engines behind the security mechanisms, then run targeted experiments on data transfers across the CPU–GPU bridge.
- **Where applicable**: Specific to NVIDIA GPUs that support confidential computing. The abstract does not say which findings, if any, are still unpatched.

## Wildcard

### Hawkeye: Reproducing GPU-Level Non-Determinism

**Links:** [Abstract](https://openreview.net/forum?id=JnmgsTFQQv) · [Paper](https://openreview.net/pdf?id=JnmgsTFQQv)

Erez Badash, Dan Boneh, Ilan Komargodski, Megha Srivastava (affiliations not listed in the program)

- **Why**: An outside party normally cannot check what a GPU actually computed. This makes GPU matrix multiplications exactly reproducible on a CPU, which is a step towards auditing a model's training or inference without trusting the hardware owner.
- **What**: A method for re-executing on a CPU, with no loss of precision, the exact matrix multiplications a model ran on an NVIDIA GPU. It was tested on Ampere, Hopper and Lovelace GPUs with FP16, BFP16 and FP8. (from abstract only)
- **How**: A sequence of tests characterises how the GPU's Tensor Cores round, handle subnormal numbers and order non-associative accumulation. A CPU then reproduces that behaviour exactly.
- **Where applicable**: It is tied to specific NVIDIA architectures and precisions, and new hardware would need to be characterised again.

### REPARO: LOSS-RESILIENT GENERATIVE CODEC FOR VIDEO CONFERENCING

**Links:** [Abstract](https://openreview.net/forum?id=GaBGzA7fpe) · [Paper](https://openreview.net/pdf?id=GaBGzA7fpe)

Tianhong Li, Vibhaalakshmi Sivaraman, Pantea Karimi, Lijie Fan, Mohammad Alizadeh, Dina Katabi (affiliations not listed in the program)

- **Why**: It replaces a classic network answer to packet loss (retransmission or forward error correction) with generating the missing content, which changes how much redundancy a real-time service needs to send.
- **What**: A video conferencing system that reconstructs lost frames or parts of frames. On public video conferencing datasets it reports better quality (PSNR, SSIM, LPIPS) and fewer freezes than FEC-based systems. (from abstract only)
- **How**: A generative model fills in the missing part of a frame, conditioned on what has been received so far. The abstract notes that FEC struggles because Internet losses are bursty and hard to predict.
- **Where applicable**: Demonstrated on public datasets, not on a live conferencing service. The abstract does not give the compute cost of generation on the receiving device.

### A Lightweight High-Throughput Collective-Capable NoC for Large-Scale ML Accelerators

**Links:** [Abstract](https://openreview.net/forum?id=VDuS8N9RCx) · [Paper](https://openreview.net/pdf?id=VDuS8N9RCx)

Luca Colagrande, Lorenzo Leone, Chen Wu, Tim Fischer, Raphael Roth, Luca Benini (affiliations not listed in the program)

- **Why**: Multicast and reduction are moving into the interconnect on chip, in the same way that in-network aggregation has moved into switches. The paper makes the point that on-chip and distributed systems now blur together.
- **What**: An on-chip network for accelerators with hardware support for barrier synchronisation, multicast and reduction. It reports 2.9x and 2.5x speedups on multicast and reduction for 1–32 KiB messages, and estimated gains of 2.1x on GEMM workloads. (from abstract only)
- **How**: A design called Direct Compute Access lets the interconnect use the cores' compute units to perform reductions in the network, at a stated 16.5% router area overhead.
- **Where applicable**: This is accelerator silicon design, and the GEMM gains are estimates rather than measurements from a manufactured chip.

### Shannonic: Efficient Entropy-Optimal Compression for ML Workloads

**Links:** [Abstract](https://openreview.net/forum?id=NhMxI0GbB8) · [Paper](https://openreview.net/pdf?id=NhMxI0GbB8)

Kareem Ibrahim, Mohammadjavad Maheronnaghsh, Andreas Moshovos (affiliations not listed in the program)

- **Why**: Lossless compression of tensors that is close to the theoretical limit, with almost no state, is useful wherever model data crosses a slow link.
- **What**: A lossless codec for ML tensors. On 8-bit quantised models it uses 530 bytes of state and gets within 1% of the Shannon limit. It reports 1.3–3.1x faster federated learning over bandwidth-constrained networks and 29–32% lower latency for edge–cloud LLM inference. (from abstract only)
- **How**: An offline step splits the tensor value range into subranges and builds encoding tables. Each value is coded as a range index, compressed with asymmetric numeral systems (ANS), plus an offset. The authors claim it compresses better than standard ANS.
- **Where applicable**: The results are for quantised model tensors. The abstract does not say how it performs on other data.

## Themes

- **Point-to-point RDMA is joining collectives**: fabric-lib, FCP and the MoE papers all move beyond allreduce and all-to-all toward one-sided, flexible transfers, and want NIC portability to go with it.
- **Open Ethernet fabrics are proving themselves for AI**: SAKURAONE shows a top-100 system on 800 GbE, SONiC and RoCEv2, while vendor-locked scale-up designs such as Groq's show the opposite approach.
- **Overlapping communication with compute is the main optimisation**: TokenWeave, DreamDDP and the others work by hiding transfer time, and the gains depend on hardware features such as NVLink multicast.
- **The network is becoming an input to placement and scheduling**: NEST, the Meta deployment-configuration paper and the sparing model all decide how jobs are laid out with the interconnect in mind.
- **Fleet operations for AI clusters is its own discipline**: Guard and Chakra address slow nodes, health checks and standard workload traces as operational problems.
- **Security is shifting toward AI workloads**: papers cover agents, GPU confidential computing and auditing of GPU computation. Identity, service mesh and Kubernetes networking are absent from this part of the program.
