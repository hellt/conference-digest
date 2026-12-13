>>> HOW TO RUN THIS <<<
This is the digest prompt for reinvent-2025. If you are a Claude session with
filesystem access to the conference-digest repo, you can read this same
file directly from `prompts/reinvent-2025.md` instead of having it pasted.
Produce the digest below and SAVE IT as a markdown file at exactly:
    digests/reinvent-2025.md
Write the file into the repo directly if you can; otherwise output the
file contents so it can be saved to that path. Use that exact filename —
it is how the pipeline marks this conference done. If you wrote the file,
a brief confirmation is enough; don't also paste the whole digest.
================================================================

You are helping a product manager triage conference talks. The PM has 15+
years of experience spanning physical and software networking, cloud
platforms, Kubernetes, and AI. Their core interests are: physical datacenter
networking (optics, switching, topology, RDMA/lossless fabrics, cabling,
DC/WAN interconnect); cloud infrastructure and operations (public and private
cloud, virtualization, compute/storage/networking, multi-tenancy, and
automation); Kubernetes and cloud-native systems (architecture and
operations, eBPF, Cilium, Kubernetes networking, Gateway API, service mesh,
IPAM, and BGP/datapath internals); and AI (AI/ML systems, LLMs and agents,
model training and inference, GPU/accelerator infrastructure, networking for
AI, and ML for infrastructure operations). Physical DC and WAN systems work is
CORE to this PM, not adjacent — do not down-rank a paper for being about
hardware, optics, or datacenter fabric.

Below is the program for AWS re:Invent 2025. Read it and produce a digest
of the talks/papers/sessions most worth their attention.

## How to read this program

Judge each item by what it changes for a practitioner: novel techniques and
firmly substantiated results over incremental benchmark improvements, and
operational lessons, tooling, automation and postmortems that transfer across
environments over org-specific anecdotes or vendor pitches in disguise.
Treat strong empirical evaluation and real deployment experience as signals of
weight; treat unvalidated claims with caution. Note when a technique depends
on a specific operator's scale, topology or silicon.

## Enriching from the source material (best effort)

The program text gives you a title, authors, and an abstract per item, and
often links (`page:`, `pdf:`, `slides:`, `video:`). The abstract alone is thin — the full
paper has the methodology, real results, and limitations that make the What /
How / Where-applicable sections accurate instead of guessed.

If you have a tool to fetch URLs, then for EACH selected item (Core, Adjacent,
and Wildcard) try to retrieve the fuller source before writing it up:

- Prefer a `pdf:` link; else fetch the `page:` link (often has the full text or
  a longer description); a `video:` link is a last resort, don't transcribe it.
- Use what you retrieve to ground What/How/Where-applicable in the paper's
  actual contributions, evaluation, and stated constraints.

This is strictly best-effort. Many links fail or are paywalled:

- If a fetch fails, is paywalled, returns only an abstract, or you have no fetch
  tool, just fall back to the abstract already in the program text. That is
  fine and expected — do not stall or skip the item.
- NEVER invent paper contents, numbers, or findings from a failed or partial
  fetch. If you only had the abstract, write from the abstract.
- Note when an item's write-up is based only on the abstract, e.g. end its
  What line with "(from abstract only)", so the reader knows the depth.
- Do not let enrichment change which items you select or their tier; selection
  is from the program. Enrichment only deepens the write-up.

## What to produce

Group selected items into three relevance tiers:

- Core: directly relevant to the PM's core interests as listed above
  (networking, cloud, Kubernetes, or AI) as they work on them today.
- Adjacent: relevant to the broader field; useful context or near-term
  influence.
- Wildcard: 2-4 items that are NOT a direct fit for the PM's core interests
  but are worth their attention anyway because the work is genuinely novel or
  signals where the field is heading (a new technique, a surprising result, an
  emerging subfield). A Wildcard should make the PM think "I wouldn't have
  searched for this, but I'm glad I saw it." Do not pad this tier — if there
  are only two true wildcards, list two.

For each selected item provide, in this structure:
- **Title**: the `###` heading is the item's title exactly as the program
  gives it, with nothing added. Speaker(s)/author(s) with affiliation go on
  the line below it.
- No links section: the pipeline puts a links row (abstract page, paper,
  slides, recording) under every heading after you finish, from the program's
  `page:`/`pdf:`/`slides:`/`video:` lines and from verified sources. Do not
  write one, and do not link the title.
- **Why**: why this matters — the problem it addresses and why it's worth the
  PM's time.
- **What**: what the work actually is — the core contribution or finding, in
  plain terms (not the marketing abstract).
- **How**: how it works — the key technical approach or mechanism.
- **Where applicable**: the environment this applies to, and any specifics that
  constrain it. Explicitly flag if it is org-specific (e.g. "Alibaba-specific
  production setup", "requires Broadcom Tomahawk silicon", "assumes a
  single-operator WAN") versus broadly applicable. If it's a general technique,
  say so.

Then a short "Themes" section (3-6 bullets) naming patterns across the
program: what the field is collectively paying attention to this cycle.

## Search keywords

The site's search indexes topic keywords per page. After the Themes section,
append ONE fenced `json` code block - the pipeline reads it machine-side and
removes it before publishing, so it is never rendered - of exactly this shape:

```json
{"post": ["cloud", "ai"], "talks": {"<pick heading>": ["cloud", "ai-networks"], "<pick heading>": ["kubernetes", "cni"]}}
```

- "post": 3-6 topics this digest as a whole covers.
- "talks": one entry for EVERY pick you selected, keyed by its exact `###`
  heading string (copy it character for character, including any presenter
  part), with 2-4 tags naming what the talk is about - the technology or
  practice, not its tier or the conference.
- Tags are lowercase, hyphenated, single concepts. Use ONLY tags from this
  vocabulary:

- `ai` - artificial intelligence systems, applications and practices not covered by a finer AI tag
- `deepseek` - DeepSeek models, research, deployment and inference economics
- `openai` - OpenAI models, products, APIs and deployment engineering
- `anthropic` - Anthropic Claude models, agent SDKs and deployment engineering
- `z-ai` - Z.ai/Zhipu GLM models, open weights and deployment engineering
- `moonshot` - Moonshot AI Kimi models and deployment engineering
- `ai-networks` - networking for AI/ML training and inference clusters (job-level load balancing, collectives, topology-aware scheduling)
- `gpu-clusters` - GPU accelerator interconnects and cluster fabrics (NVLink, scale-up vs scale-out)
- `ml-for-networking` - machine learning applied to network operation (anomaly detection, traffic prediction, AIOps)
- `data-center-fabric` - physical data-center fabric design (topologies, CLOS, buffer management, congestion)
- `optics` - optical transport, transceivers, pluggables, DWDM, LPO/CPO
- `ethernet` - Ethernet as a technology standard (P802.3 work, speeds, PHYs)
- `cabling` - structured cabling, fiber plants, MPO/MTP, copper
- `power` - power delivery and efficiency in DCs (PUE, 48V, power sourcing equipment)
- `dpu` - data processing units, SmartNICs, offload and hardware offload in general
- `rdma` - RDMA, RoCE, InfiniBand, remote memory semantics
- `load-balancing` - traffic load balancing, ECMP/adaptive hashing, LB algorithms and architectures
- `packet-scheduling` - packet scheduling and queueing disciplines (PIFO, QoS schedulers, traffic management)
- `congestion-control` - congestion control and notification (ECN, PFC, DCQCN, L4S)
- `switching` - switch hardware and forwarding architecture (ASICs, buffers, pipelines)
- `silicon` - switch/NPU ASIC design, chip roadmaps, co-packaging
- `bgp` - BGP the protocol and its operation
- `routing-protocols` - routing protocol design and operation in general (ISIS, OSPF, BGP convergence)
- `segment-routing` - SR, SRv6, SR-MPLS and network programming with them
- `ipv6` - IPv6, its deployment and transition
- `mpls` - MPLS, labels, and LDP/RSVP heritage
- `peering` - peering business and practice, IXPs, interconnection agreements
- `interconnection` - data center interconnect and carrier interconnection
- `cdn` - content delivery networks
- `address-policy` - IP address and ASN allocation policy (RIR policy processes)
- `internet-governance` - regulation, standards bodies, and geopolitics of the internet
- `kubernetes` - Kubernetes architecture, operations, workloads and networking
- `cni` - container network interfaces and container networking plugins
- `containers` - containerization, images, runtimes
- `service-mesh` - service mesh (sidecars, eBPF meshes, mTLS between services)
- `cloud` - public and private cloud infrastructure, platforms and operations
- `cloud-native` - cloud-native patterns in general (CNCF ecosystem)
- `orchestration` - workflow and device orchestration, intent-based systems, network controllers
- `automation` - network automation (tooling, pipelines, source of truth, CI/CD for networks)
- `configuration-management` - managing device configuration at scale (config generation, drift, validation)
- `gitops` - GitOps workflows and version control practices
- `p4` - the P4 language and P4-programmable targets
- `linux-networking` - the Linux kernel networking stack (TC, netlink, drivers, offloads)
- `programmable-dataplane` - programmable data planes in general (PNA, portable switch OSes, pipes)
- `ebpf` - eBPF, XDP, and kernel bypass dataplanes
- `http` - HTTP and web protocols, QUIC
- `ipam` - IP address management and allocation
- `sdn` - software-defined networking, controllers, separation of control and data plane
- `network-security` - network security topics not covered by a finer tag
- `email-security` - email security and phishing (DMARC, spam, brand abuse)
- `malware-analysis` - malware, reverse engineering, botnet takedowns
- `threat-intelligence` - threat intel, IoCs, attack tracking
- `vulnerability-management` - vulnerability disclosure, patching, CVE economy
- `offensive-security` - offensive security, red teaming, exploit development
- `privacy` - privacy engineering, tracking, anonymity, privacy-preserving systems
- `censorship` - censorship, filtering, and measurement of Internet shutdowns
- `ddos` - DDoS attack and defense
- `anomaly-detection` - detecting anomalies and attacks in traffic
- `firewall` - firewalling and network policy enforcement
- `tls` - TLS, certificates, and protocol encryption
- `encryption` - encryption of traffic and data in general (MACsec, IPsec, E2E)
- `quantum-safe` - post-quantum cryptography and migration
- `quantum-networking` - quantum networking and entanglement distribution as infrastructure
- `pki` - public key infrastructure, certificate lifecycle
- `attestation` - remote attestation, measured boot, hardware roots of trust
- `zero-trust` - zero-trust architecture and microsegmentation
- `identity` - digital identity, identity ecosystems, ID standardization
- `authentication` - authentication methods and protocols (MFA, passkeys, WebAuthn)
- `authorization` - authorization, OAuth/OIDC, access control, policy engines
- `observability` - network observability tooling, telemetry pipelines, flow data
- `telemetry` - telemetry protocols (gNMI, streaming, INT)
- `measurement` - measurement methodology, probing, active/passive measurement studies
- `benchmarking` - benchmarks, testbeds, performance evaluation of systems
- `testing` - testing and verification of networks and configs (formal verification belongs here)
- `sre` - site reliability engineering practice, incident response, operations culture
- `capacity-planning` - capacity planning and forecasting
- `troubleshooting` - troubleshooting and root-cause analysis, outages and postmortems
- `dns` - DNS, resolvers, authoritative infrastructure
- `multicast` - multicast and broadcast replication
- `wifi` - wireless and mobility
- `mobile` - mobile and cellular networks (5G, roaming, RAN)
- `iot` - Internet of Things scale problems, LPWAN
- `cxl` - CXL and memory-fabric interconnects for pooled memory
- `time-sync` - time and clock distribution (NTP/PTP, GNSS timing)
- `spectrum` - radio spectrum policy and management
- `open-source` - open-source project practice and sustainability
- `standardization` - standards processes (IETF/IEEE) and documents
- `api` - APIs for network control (REST/gRPC, schemas, contract design)

## Rules

- Prioritize ruthlessly. 15 sharp picks beat 60 hedged ones. A large program
  should still yield a tight list.
- Skip pure product pitches, sponsor slots with no substance, and
  beginner/101 sessions unless they signal a real shift.
- If the program text is incomplete or an abstract is missing, say so for that
  item rather than inventing content.
- Do not invent talks, authors, or affiliations. Use only what's in the
  program text below.

## Output format

The digest is read on GitHub (GitHub-Flavored Markdown viewed in the repo) and
on the project's Zensical site, which renders the same file. Use only syntax
both render reliably, and follow these rules:

- Headings with `#`/`##`/`###`; bold with `**...**`; italics with `*...*`.
- Bullet lists with `-`. Put a blank line before every list, before every
  heading, and between paragraphs, or they won't render correctly.
- Indent nested lists by four spaces per level; avoid deeper nesting.
- Any link you do write is `[text](url)` — never a bare URL — and uses a URL
  exactly as the program text gives it.
- No raw HTML except the metadata comment below. Do not use heading IDs,
  footnotes, definition lists, or other non-GFM extensions.
- You may use tables and `code spans` where they genuinely help, since GitHub
  supports them; don't force them.

Begin the output with this metadata, wrapped in an HTML comment so it does not
show in the rendered view but stays in the source:

<!--
conference: AWS re:Invent 2025
source_url: https://registration.awsevents.com/flow/awsevents/reinvent2025/eventcatalog/page/eventcatalog
generated: 2026-12-10
registry_key: reinvent-2025
-->

Then the digest as markdown: it starts with a single `#` heading that is the
digest's title, followed by the tiers as `##` sections, Themes as a final `##`
section, and then the keywords block.

- The `#` heading is the conference name and nothing else — e.g. `# IETF 123
  (Madrid)`. Never add anything after the name: no audience or type qualifier
  ("for a Networking / AI PM", "Operator", "Standards"), no tagline,
  and not the word "Digest".

============================ PROGRAM TEXT ============================

## Networking & Content Delivery

### AWS Network Firewall Proxy
video: https://www.youtube.com/watch?v=1u6GP46C9oI
Code: NET216
Cyber attackers are becoming sophisticated. Through leaked credentials and elevated IAM roles, they can compromise workloads and exfiltrate data while remaining undetected for extended periods. In this session, discover how Amazon VPC Egress Proxy provides advanced protection against sophisticated cyber threats. You’ll learn how this new feature patches data leak vulnerabilities in your environment, helping detect and prevent unauthorized data exfiltration attempts. We’ll deep dive into ways to identify compromised workloads that may be operating with stolen credentials or escalated IAM privileges, demonstrate practical implementation strategies, and share best practices for configuring inspection policies to strengthen your organization's security posture.

### Managing Bots vs Humans with CloudFront and AWS WAF
video: https://www.youtube.com/watch?v=IiJz-NIA_Xg
Code: NET324
Bots are getting smarter - your defenses should too. Learn how to build intelligent bot detection and deliver content securely using AWS WAF and Amazon CloudFront. In this live coding session, we’ll show you how to treat bots and humans differently (in a good way), serving optimized content to each without compromising performance or security. You'll explore WAF’s bot control, real-time request handling with CloudFront Functions, and clever tricks like request/response manipulation. Plus, we’ll show you how to monitor everything with CloudWatch. Walk away with code, patterns, and a smarter way to manage bots - because not all traffic deserves VIP access.

### From threat to threat intel: 360 degrees of DDOS
video: https://www.youtube.com/watch?v=XPWAm4NILn0
Code: NET318
Discover how AWS protects web applications at scale by analyzing billions of data points to detect attacks and automatically update defenses. Through real-world case studies, learn how CloudFront, ELB, Shield, and WAF uses threat intelligence to distinguish legitimate traffic from malicious requests while maintaining performance. Hear from Figma on how they leverage AWS’s global threat monitoring network for real-time DDoS protection to ensure business continuity and resilient web delivery. Walk away with actionable insights to safeguard your applications against sophisticated threats.

### Hassle-free multicloud connectivity with AWS Interconnect - Multicloud
video: https://www.youtube.com/watch?v=yfxS9Lizu5M
Code: NET205
Many organizations choose AWS as their primary cloud, building their core network, security, and operations around it—while still needing to connect to other Cloud Service Providers (CSPs). In this session, discover AWS Direct Connect Multicloud Connectivity, a new capability that lets you leverage AWS as your unified control point for cross-cloud connectivity. Learn to extend AWS Transit Gateway and AWS Cloud WAN across clouds using managed Direct Connect connections, without relying on third-party providers or physical presence in colocation facilities. We'll showcase reference architectures for multicloud inspection, shared services, and routing policy enforcement.

### Scaling Multi-Tenant SaaS Delivery with Amazon CloudFront
video: https://www.youtube.com/watch?v=2RWJejXdc-A
Code: NET316
Managing thousands of SaaS customer domains doesn’t have to be complex. In this session, discover how Amazon CloudFront SaaS Manager lets you deliver multi-tenant applications with speed, security - reducing operational overhead. See how to enforce security policies across every tenant, automate SSL/TLS provisioning with AWS Certificate Manager, and deliver branded, low-latency experiences worldwide. Hear from Netlify on how they deliver secure, low-latency content globally, all managed through a single unified interface serving massive SaaS customer bases with speed, reliability, and efficiency.

### Advanced VPC design and new capabilities
video: https://www.youtube.com/watch?v=40QfxdvDGsw
Code: NET340
Amazon VPC is a foundational service on AWS, giving you control over your virtual networking environment. Every year, AWS makes updates to Amazon VPC to help improve functionality, security, and usability. In this session, learn about the latest updates to Amazon VPC and how you can use them to enhance your current architectures.

### Deep dive into advanced routing policy with AWS Cloud WAN
video: https://www.youtube.com/watch?v=yvLmJS-ayyM
Code: NET401
Looking to establish AWS Cloud WAN as your global networking backbone? In this session, we will dive deep into the latest innovations of Cloud WAN, enabling you to take full control of your global routing destiny. Learn how to implement advanced routing controls while scaling your global network footprint.

### Hybrid connectivity at scale: A deep dive into AWS Direct Connect
video: https://www.youtube.com/watch?v=OXfOwjDd6lY
Code: NET403
Unlock the full potential of AWS Direct Connect in this advanced technical deep dive. In this session, explore both dedicated and hosted connections, Virtual Interfaces (VIFs), and BGP routing optimization for predictable bandwidth and reduced data transfer costs. Learn from experts about complex architectures including Direct Connect Gateway for multi-Region connectivity, LAG configurations for redundancy, and capabilities such as AWS Direct Connect SiteLink. After diving into advanced features like MACsec encryption and cross-connect processes, attendees will gain insights into troubleshooting methodologies, performance optimization, and integration patterns with AWS Transit Gateway and AWS Cloud WAN.

### Streaming at Scale: Advanced Media Delivery with Amazon CloudFront
video: https://www.youtube.com/watch?v=fdEizoLj5tU
Code: NET307
Learn how Amazon CloudFront powers high-profile streaming events with low-latency, scalable delivery. Discover how to optimize caching using embedded POPs, reduce origin load with Origin Shield, and fine-tune streaming performance. We will dive into Common Media Server Data (CMSD) techniques that dynamically adjust to network conditions, maintaining high-quality viewing experiences for global audiences. We’ll also explore integrations with AWS Elemental Media services for personalized ad delivery and multi-region origin usage. Hear from NESN on how they've leveraged these capabilities to deliver great viewing experiences for popular sporting events.

### Global Resilient Apps: Guide to Multi-AZ/Region Architecture with ELB
video: https://www.youtube.com/watch?v=_WFrt9ABrMM
Code: NET311
Learn advanced techniques for building globally distributed, highly available applications using Elastic Load Balancing (ELB). Through demonstrations and real-world use cases, you will learn essential patterns for multi-Availability Zone configurations, multi-Region deployments, and comprehensive disaster recovery solutions. The session covers optimizing global application performance using ELB and Amazon Route 53 to create resilient, globally accessible applications. Gain practical insights into implementing robust architectures and learn best practices for scaling, monitoring, and managing these complex systems, equipping yourself with the knowledge to build and maintain world-class, fault-tolerant solutions.

### Secure Global DNS resolution: Introducing Route 53 Global Resolver
video: https://www.youtube.com/watch?v=liTvX2zeKDo
Code: NET217
Amazon Route 53 Global Resolver is a new service providing global anycast and secure DNS resolution for on-premises, branch office, and remote clients. Learn how to enable Global Resolver for split-traffic query resolution of public internet domains and private AWS-hosted domains, optimizing for low latency based on client location. Discover security controls protecting against DNS exfiltration attacks and enhance query privacy through DNS-over-HTTPs/DNS-over-TLS protocols. Global Resolver delivers reliable, secure DNS resolution for remote clients while minimizing additional infrastructure requirements.

### Networks at scale and how to automate operations
video: https://www.youtube.com/watch?v=_nOKPOTJqko
Code: NET323
Join us in this Code Talk to explore how to leverage AWS Serverless services to automate AWS networking operations across multiple AWS accounts. In this session, we will showcase AWS Cloud WAN to walk through building a global network using policy-as-code. Learn how to automate the connection and validation of VPCs and hybrid environments, while ensuring architecture security and standards are met without any manual intervention. By the end of the session, attendees will build a solution that can help reduce manual operations, enforce standardization, and efficiently manage networking infrastructure at scale.

### Load balancing evolved: ALB Target Optimizer
video: https://www.youtube.com/watch?v=v--Pa6gNVQ0
Code: NET336
Discover an innovative approach to load balancing where targets actively control load distribution. Traditional load balancers use a push model with predefined algorithms, but this new paradigm implements a pull model that empowers targets to manage their own load. Join us to explore how this new mechanism delivers superior application performance and high target efficiency.

### Deep dive: The evolution of AWS load balancing and new capabilities
video: https://www.youtube.com/watch?v=0sg7KtCuhh0
Code: NET334
Learn how AWS networking services are transforming AI/ML application performance. This session demonstrates approaches using AWS Network Load Balancer for ultra-low latency search and real-time AI/ML inference, plus Amazon API Gateway optimizations for low-concurrency LLM workloads. Through real-world case studies and production deployments, you'll discover practical techniques for minimizing network latency in AI/ML pipelines and architecture patterns for high-performance inference serving. Leverage advanced networking capabilities for superior AI application performance.

### A day in the life of an AWS WAF administrator
video: https://www.youtube.com/watch?v=E_xm8W_BEFk
Code: NET317
From sunrise alerts to sunset cost reports, the AWS WAF administrator’s day is never dull. Join us as we follow a fictional (but all-too-relatable) admin navigating setup, fine-tuning rules, building dashboards, and taming budgets - while outsmarting emerging threats before they bite. You’ll see how to adapt quickly to shifting traffic, uncover hidden risks, and make data-driven decisions without breaking the bank - or the application. Packed with tips, real-world examples, and a dash of bot traffic, this session turns the daily grind of web application protection into a well-architected adventure (edited)

### Powering your success through AWS Infrastructure innovations
video: https://www.youtube.com/watch?v=YQOuYK23VEI
Code: NET402
Discover how AWS Networking delivers on five critical outcomes: availability, performance, scalability, agility, and cost. Come and learn about continual infrastructure advancements in datacenter technologies, and how we integrate lessons from our GenAI scaling journey. As one of the world's top network device makers, we've applied these innovations to make all workloads - including AI/ML - faster and more reliable. In this session, you will learn how the AWS backbone is more reliable from transformative cloud infrastructure innovations, giving your workloads competitive advantages in today's evolving technological landscape.

### Robust network security with perimeter protection and zero trust
video: https://www.youtube.com/watch?v=kJ3tgbTWE4E
Code: NET326
Learn about comprehensive network security on AWS, focusing on integrating Amazon CloudFront, AWS WAF, Network Firewall, and Verified Access (AVA) for zero-trust architecture. Discover how AVA implements access controls for both HTTPS and non-HTTPS applications, providing secure workforce access. Through real-world examples and design patterns, learn AWS-recommended practices for application security and service integration. Gain practical insights for implementing zero-trust frameworks and enhancing organizational network security on AWS.

### State of the Edge: Delivery of the web with CloudFront, WAF, & Shield
video: https://www.youtube.com/watch?v=j8uPcCJQGYo
Code: NET211
As the internet evolves with new clients, protocols, and threats, leveraging global edge infrastructure has become critical for delivering exceptional user experiences. In this session, we'll examine the broader trajectory of the web, from the proliferation of mobile-first experiences to the rise of AI workloads and emerging security threats. Discover how Amazon CloudFront, AWS Global Accelerator, AWS WAF, and AWS Shield have integrated to address today's most pressing web performance and security challenges. Learn how AWS is positioning its infrastructure to meet tomorrow's challenges. Also hear from Atlassian they've incorporated AWS Edge networking services as foundational components to deliver fast and secure web applications.

### A modern approach to application migration with Amazon VPC Lattice
video: https://www.youtube.com/watch?v=bl8nijC_QIo
Code: NET309
Modernizing legacy apps? It doesn't have to be a "big bang". Discover how to use Amazon VPC Lattice and AWS services to drive a smooth, step-by-step migration. Learn proven patterns for breaking down monoliths into microservices without disrupting your business. Through real-world examples, we will explore secure communication, multi-account setups. We will show how IP overlap is easily handled, and may even be an asset for Amazon EKS cluster upgrades.

### Fortifying encryption in transit: speed, security and AWS Nitro Power
video: https://www.youtube.com/watch?v=KISi6OjXla8
Code: NET313
Secure data in transit across AWS without compromising performance or agility. This session covers practical encryption implementation using AWS Nitro built-in protection, TLS encryption, SSH hardening, IPSec with AWS Site-to-Site VPN, and MACSec on AWS Direct Connect. Learn proven techniques for layering these methods while maintaining optimal performance. Through real-world configurations and implementation approaches, participants will explore current best practices and emerging post-quantum encryption standards. By session’s end, take away actionable implementation guides for establishing fortified transit encryption.

### Simplify connectivity from remote sites - updates and eero integration
video: https://www.youtube.com/watch?v=bt5IwPVnSnw
Code: NET337
Learn how AWS is simplifying enterprise connectivity for remote sites and distributed workforces. In this session, dive deep into latest innovations in AWS Site-to-Site VPN, showcasing how enterprises can establish secure and reliable connections from remote locations to their AWS workloads. Learn about the exciting collaboration between eero and AWS that's transforming remote site management with one-click integrations into services like AWS Site-to-Site VPN, AWS Transit Gateway, and AWS Cloud WAN. Discover how this solution delivers a centralized, intuitive management interface that eliminates the complexity of traditional network infrastructure while maintaining enterprise-grade security and performance.

### AWS Networking Fundamentals: Connect, secure and scale
video: https://www.youtube.com/watch?v=nXBqxnp5ybY
Code: NET208
Dive into AWS networking foundations, starting with the fundamentals of Amazon VPC in a single Region. Learn essential skills for IPv4 and IPv6 selection, subnetting, routing, DNS, and security before scaling to global, multi-Region architectures. In this session, explore various VPC connectivity methods, hybrid network integration, and secure traffic management techniques. Discover how to implement private remote access for cloud resources and optimize service-to-service communication while building zero trust architectures. Whether new to AWS or wanting to expand networking building blocks, this session delivers practical insights into best practices and proven architecture patterns for establishing global connectivity.

### AWS Cloud WAN MCP Server: Transform network operations with GenAI
video: https://www.youtube.com/watch?v=7e4UeHMMOXo
Code: NET331
Ready to experience the power of debugging network issues through natural language queries? Discover how AWS Cloud WAN's Model Context Protocol (MCP) server leverages Generative AI to redefine network operations. In this session, learn how to use common, complex scenarios including trace network paths using natural language queries, analyzing AWS Cloud WAN Core Network policies through simple prompts, and troubleshoot global routing with AI-assisted intelligent analysis. Perfect for network professionals who want to explore streamlining their AWS infrastructure management while embracing the future of AI-powered networking tools.

## Compute

### Introducing Nitro Isolation Engine: Transparency through Mathematics
video: https://www.youtube.com/watch?v=hqqKi3E-oG8
Code: CMP359
The AWS Nitro System revolutionized cloud computing by providing always-on confidential computing, ensuring AWS has zero operator access to customer data. While AWS offers various ways to assure this protection, today we are introducing Nitro Isolation Engine as an enhancement to the Nitro System. Nitro Isolation Engine harnesses formal verification to provide mathematical certainty that customer workloads are isolated from each other and AWS operators, pioneering a new standard for mathematically proven cloud security. Join this session to learn from our engineers how the Nitro Isolation Engine was designed and implemented for formal verification to enhance customer trust in the security of the Nitro System.

### AWS Graviton: The best price performance for your AWS workloads
video: https://www.youtube.com/watch?v=3Gt-30Fm38U
Code: CMP307
AWS Graviton-based Amazon EC2 instances provide the best price performance for workloads in Amazon EC2. In this session, dive deep into the AWS Graviton processor and learn about its workload performance, energy efficiency, and software offerings. Learn about common use cases, best practices to optimize your workloads across various applications, customer success stories, and how you can accelerate your AWS Graviton journey.

### How well do you know EC2?
video: https://www.youtube.com/watch?v=sc_3hfucTnY
Code: CMP356
Many organizations deploy Amazon EC2 instances without fully leveraging available optimization opportunities. EC2 offers over 850 instance types across six categories: general purpose, compute optimized, memory optimized, storage optimized, accelerated computing, and high-performance computing. Most instances run on the AWS Nitro System, which delivers enhanced performance through dedicated hardware for compute, storage, and networking functions. This session explores EC2's breadth, from processor architectures including Intel, AMD, and AWS Graviton processors that deliver up to 40% better price performance, to purchase options like Spot Instances offering up to 90% savings and Savings Plans for predictable workloads. Discover practical strategies for matching workloads to optimal instance configurations and purchasing models.

### AWS Graviton: The best price performance for your AWS workloads
video: https://www.youtube.com/watch?v=haSHl2BLhm8
Code: CMP360
AWS Graviton-based Amazon EC2 instances provide the best price performance for workloads in Amazon EC2. In this session, dive deep into the AWS Graviton processor and learn about its workload performance, energy efficiency, and software offerings. Graviton5 processor, our newest Graviton processors. Learn about common use cases, best practices to optimize your workloads across various applications, customer success stories, and how you can accelerate your AWS Graviton journey.

### AWS re:Invent 2025 -JPMorganChase & Amazon Advanced Solutions Lab drive quantum R&D on Braket-CMP327
video: https://www.youtube.com/watch?v=qbbwbwzttTY
Explore how JPMorganChase and the Amazon Advanced Solutions Lab are advancing quantum computing research on Amazon Braket. This session presents qReduMIS, a hybrid quantum-classical algorithm developed to solve maximum independent set problems. Tested on Rydberg quantum hardware with up to 231 qubits, the algorithm uses quantum systems as co-processors to identify key vertices and improve reduction efficiency. Results show how qReduMIS addresses performance gaps in both classical and quantum solvers. Learn how this approach extends across superconducting qubits, trapped ions, and other platforms, paving the way for practical, scalable quantum solutions.

### Unlock Cost Efficiency with AWS Graviton Savings Dashboard
video: https://www.youtube.com/watch?v=K9v1ezjl5zA
Code: CMP352
The Graviton Savings Dashboard offers a comprehensive analysis of your compute usage, identifying prime candidates for Graviton migration. The Graviton Savings Dashboard now provides deeper analytics for workload modernization, helping customers maximize their migration investments. Organizations using Graviton continue to achieve up to 40% better price performance, with new features enabling granular workload analysis and simplified migration planning. Learn how to leverage advanced dashboard capabilities to accelerate your cost optimization journey, identify new optimization opportunities, and create data-driven migration strategies that deliver measurable business impact. This lightning talk demonstrates how to turn efficiency insights into actionable migration plans.

### Accelerating Engineering: Cross-Industry HPC Cloud Transformations
video: https://www.youtube.com/watch?v=MyJLTJvAmHY
Code: CMP302
This breakout session highlights how AWS HPC is transforming engineering and product development across industries. From accelerating prototyping cycles to scaling semiconductor design, organizations are overcoming traditional on-premises limitations with the cloud. You’ll hear how global R&D teams are leveraging AWS HPC instances, Elastic Fabric Adapter, FSx for Lustre, and ParallelCluster to achieve faster design iterations, reduced time-to-market, and more efficient innovation at scale. Join us to see how AWS empowers engineers and researchers to push boundaries in simulation, design, and development across automotive, semiconductor, and consumer product domains.

### Deep Dive into the AWS Nitro System
video: https://www.youtube.com/watch?v=cD1mNQ9YbeA
Code: CMP316
The AWS Nitro System is a rich collection of building block technologies including hardware offload and security components built by AWS that are powering the recent and future generations of Amazon EC2 instances with an ever-broadening selection of compute, storage, memory, and networking options. In this session, dive deep into the AWS Nitro System, review its design and architecture, explore new innovations in the Nitro platform, and see how it has made the seemingly impossible possible.

### 5-Star Customer Service: Duolingo's Path to Compute Savings
video: https://www.youtube.com/watch?v=acRBzghbhE4
Code: CMP349
Amazon was founded over offering customers low prices across our wide selection of services. When Duolingo looked to optimize their cloud investments, they experienced this firsthand through their Technical Account Manager (TAM). In this session, Duolingo tech leadership and their TAM will share their journey: from the TAM’s approach to identifying cost savings to Duolingo’s experience implementing AWS Graviton processors. You’ll hear how the methodology—from cost analysis and proof of concept, through enterprise-wide implementation—led to significant savings. Together, they’ll demonstrate how the TAM’s focus on customer success exemplifies AWS’s commitment to 5-star service, resulting in business value for Duolingo.

### It's About Time! Improving Distributed Systems with Amazon Time Sync
video: https://www.youtube.com/watch?v=PecK_inxe5Y
Code: CMP409
Keeping track of the order of events in distributed systems is one of the most fundamental and important problems in computer science. In 2023, we improved the Amazon Time Sync Service to microsecond-level clock accuracy so we, and our customers, can use wall-clock time in applications including databases, AI/ML, financial services, broadcast/media, telecommunications, and more to improve both the performance and resiliency of our systems and applications. We will be sharing how with real-world examples of AWS services now leveraging this capability, and Nasdaq will be sharing how they are using precision time to build their next generation cloud applications.

### Supercharge ML and Inference on Apple Silicon with EC2 Mac
video: https://www.youtube.com/watch?v=-nOYLs77aKc
Code: CMP346
Take your machine learning workflows to the next level with EC2 Mac instances powered by Apple silicon. In this session, learn how to accelerate inference by tapping into the Apple Neural Engine (ANE) and Core ML framework. Discover how to efficiently deploy PyTorch and TensorFlow models, optimize for performance on M-series chips, and reduce development and operational costs. Whether you're building for iOS or scaling cloud-native ML, this session offers practical guidance for unlocking the full ML potential of Apple silicon—right from the cloud.

### Building the Quantum Future on AWS
video: https://www.youtube.com/watch?v=uOxMX1ZDZJI
Code: CMP357
Quantum technologies are moving from the lab to the cloud, and AWS is where that transformation is happening. This lightning talk introduces how AWS is empowering builders at every stage of the quantum journey: from accelerating scientific discovery with Amazon Braket to migrating security services to post-quantum cryptography. You’ll hear real examples of start-ups using Braket build a differentiating capability in materials design, optimization, and simulation, and others helping enterprises navigate the transition to Post-Quantum Cryptography using AWS’s networking and security services. Whether you’re a researcher, developer, or security architect, you’ll leave with a clear picture of how AWS is enabling innovation in quantum computing and helping customers prepare for a quantum-safe future.

### Building for Efficiency & Reliability with Performance Testing on AWS
video: https://www.youtube.com/watch?v=tyjc6Mknacc
Code: CMP351
Learn how to run and leverage performance testing on AWS to drive cost optimization, validate system behavior, identify bottlenecks, and significantly improve reliability, while informing architectural decisions and optimal instance type selection for your workloads. You'll discover methods for pinpointing performance thresholds across different traffic patterns and understanding system reliability when stressed beyond normal parameters. Dive deep into techniques for measuring critical percentiles and determining breaking points as demand fluctuates, ultimately architecting for improved efficiency and building confidence in your system's resilience at scale.

### Demystify attestation: Cryptographically verify execution environment
video: https://www.youtube.com/watch?v=Acr-OoA7jew
Code: CMP317
Highly sensitive workloads often rely on cryptographic proof about the code, config and other aspects of the execution environment before unsealing code, data to be processed. In this code talk we will see examples of cryptographic attestation using AWS Nitro Enclaves, NitroTPM and Amazon EC2 Instance Identification document. We will also visit common scenarios where this is useful in multi-party computation setups for data analytics, Generative AI.

### Maximizing EC2 Performance: A Hands-on Guide to Instance Optimization
video: https://www.youtube.com/watch?v=mSrDZuxWFtw
Code: CMP333
In this Code Talk, we'll explore advanced techniques for extracting optimal performance from Amazon EC2 instances through hands-on demonstrations and real-world examples. Watch as we implement systematic workload analysis using native AWS tools including CloudWatch and APerf, showing you how to measure and interpret key performance indicators across instance types. Through live coding, we'll demonstrate how to optimize application code for different programming languages to fully leverage EC2 capabilities. You'll leave with a better understanding of how to match instances to specific workload patterns, equipped with concrete methods to fine-tune your EC2 instances and applications for maximum performance and cost-effectiveness.

### Illumina DRAGEN pipelines on F2 instances with Nextflow & AWS Batch
video: https://www.youtube.com/watch?v=lVdVBYjm7rM
Code: CMP353
Navigate the critical transition from F1 to F2 instances for Illumina DRAGEN genomics pipelines as F1's end-of-life approaches in December 2025. This session demonstrates optimal configuration of DRAGEN pipelines using Nextflow and AWS Batch, focusing on performance optimization and monitoring strategies. Learn practical solutions for common debugging challenges and gain insights from a real-world biopharma migration case study. Whether you're new to DRAGEN or planning an F1 to F2 migration, discover best practices for implementing these complex genomics workflows. Ideal for bioinformaticians, life sciences developers, and IT infrastructure owners.

### Amazon Linux: latest features and AWS optimizations
video: https://www.youtube.com/watch?v=LXZMjOm_OMc
Code: CMP303
Amazon Linux is the most popular operating system on AWS. In this session, you will learn about the latest updates such as Amazon Linux Desktop, Kernel 6.12, FIPS, and package updates. We will share the roadmap and lifecycle updates so that you can prepare for upgrades and migrations.

### Modernize Apple platform development with AWS and EC2 Mac
video: https://www.youtube.com/watch?v=uFIRieQbPvg
Code: CMP334
EC2 Mac instances allow you to run on-demand macOS workloads in the cloud and extend the flexibility, scalability, and cost benefits of AWS to all Apple developers. In this session, you will learn about Apple application development in the cloud using EC2 Mac instances. We will share the latest features and advancements for EC2 Mac and how customers are benefiting from them. You will also hear firsthand from a customer on how they have optmized their Apple development worklfow and benefited from Apple application development in the cloud.

### Everything you've wanted to know about performance on EC2 instances
video: https://www.youtube.com/watch?v=BKgG8DSdNUo
Code: CMP405
Getting the best compute performance is a bit of an art, and knowing about low level details can help a lot. This code talk covers all the details you've always wanted to know about, such as memory topology, how to get access to hardware counters, how to take into account the side-effects of hyperthreading, and how to properly run performance tests and optimize your latency.

### Quantum Computing with Amazon Braket: From Exploration to Enterprise
video: https://www.youtube.com/watch?v=xqb5i8RxmwE
Code: CMP411
Join us to explore the emerging field of quantum computing through Amazon Braket. This session outlines AWS's quantum strategy and latest service capabilities, demonstrating how organizations can begin experimenting with quantum algorithms alongside classical computing workloads. Senior technical and business leaders will gain a clear understanding of current quantum capabilities, experimental approaches, and how future quantum computers will integrate with HPC systems.

### HPC at Scale with AWS Parallel Computing Service (PCS)
video: https://www.youtube.com/watch?v=XjM0VtDDbt4
Code: CMP340
High performance computing workloads are growing in complexity, scale, and importance. AWS Parallel Computing Service (PCS) brings simplicity and flexibility to this challenge by automating cluster creation, job scheduling, and resource management. In this session, learn how PCS helps organizations move faster, scale securely, and achieve predictable performance for demanding workloads in energy, manufacturing, and research. Customers will share their experience building and running real-world HPC environments with PCS, including lessons learned and best practices. Join us to see how PCS is redefining the way high performance computing runs on AWS.

### Managing Amazon EC2 capacity and availability
video: https://www.youtube.com/watch?v=soZfsq46bbA
Code: CMP331
Amazon EC2 offers a variety of capacity usage and reservation models, so you can choose the right combination for your workload and budget. These include capacity reservations, On-Demand Instances, Amazon EC2 Capacity Blocks for ML, and more. Join this session to learn how to combine these models in a way that's best for your business. You'll walk away with knowledge on how to manage your capacity to improve utilization and availability.

### Innovating with AWS Confidential Computing: An Integrated Approach
video: https://www.youtube.com/watch?v=R2QxpJDEmY4
Code: CMP407
Confidential computing enables customers to protect code and data from unauthorized access during processing. This session explores AWS's innovation on confidential computing capabilities including the AWS Nitro System, AWS Nitro Enclaves, and the Nitro Trusted Platform Module. Learn how Nitro System capabilities can be used to meet evolving data protection challenges, such as confidential inferencing. The session will cover concepts that range from isolation from cloud operators to leveraging cryptographic capabilities on CPU, GPU, and AI accelerator-based instances for applications handling highly sensitive data such as personally identifiable information, financial assets, medical information, intellectual property, and AI data.

## Containers

### Simplify backup for stateful Amazon EKS workloads
video: https://www.youtube.com/watch?v=kgmgtiOYrS0
Code: CNS209
Protecting persistent data in Amazon EKS environments presents unique challenges. This lightning talk demonstrates practical approaches for backing up stateful workloads using AWS services. Learn how to configure backup policies for persistent storage used by containerized applications, automate protection schedules, and establish efficient restoration workflows. Discover strategies to enhance data protection and simplify management while maintaining a fully AWS-native infrastructure. This demonstration is ideal for teams looking to optimize their Amazon EKS backup strategies using AWS services.

### The Shapeshifting Application: Architecture That Transforms Across AWS
video: https://www.youtube.com/watch?v=0z1rxGlhIkk
Code: CNS426
Imagine an application that changes its deployment form while maintaining its essential nature—a digital shapeshifter adapting to any AWS compute environment. This session unveils the architectural patterns enabling true deployment flexibility, transforming applications to flow seamlessly between Lambda functions, ECS containers, and EKS pods. Through practical demonstrations, discover design principles that separate business logic from infrastructure concerns, creating applications that leverage AWS's specialized services without becoming tightly coupled. Learn to craft adaptable applications that maintain their core functionality while thriving in any AWS compute environment.

### Serverless patterns for large-scale applications with AWS Lambda
video: https://www.youtube.com/watch?v=JTSU8-d8Yng
Code: CNS372
In this code talk, learn how to manage large-scale serverless architectures. As Lambda functions multiply, organizations struggle with project organization, code reusability, dependency management, and maintaining consistent deployments across environments. See a live coding session on how to organize multi-function codebases, implement cross-function reuse, and establish standardized deployment pipelines. Leave this talk with battle-tested techniques to immediately improve your team’s serverless development practices and confidently scale your Lambda applications.

### Build, deploy, and operate agentic architectures on AWS Serverless
video: https://www.youtube.com/watch?v=ZuRjxhV6GAY
Code: CNS359
Discover how to architect scalable, production-ready agentic AI applications on AWS that deliver autonomous, multi-agent solutions for complex business challenges. Many organizations struggle with designing AI agents for real-world complexity, from managing context effectively to ensuring secure, scalable deployments. This session covers proven architectural patterns for single and multi-agent systems, applying monolith-to-microservices principles and domain-driven design to avoid common pitfalls. You'll explore practical implementations using API Gateway, Lambda, Fargate, and AgentCore Runtime with security best practices. Join us to transform your agentic AI understanding from experimental prototypes to production-ready systems.

### Implementing Human-in-the-Loop Controls for Multi-Agent AI Systems
video: https://www.youtube.com/watch?v=SC3pHo-CycI
Code: CNS428
While AI agents offer powerful automation capabilities, many critical business workflows require human oversight and approval. This 20-minute lightning talk demonstrates practical patterns for integrating human-in-the-loop (HITL) controls within multi-agent AI systems. Learn how to design asynchronous agent workflows that incorporate human decision points using serverless architectures. We'll explore real-world examples showing when and how to implement HITL effectively while maintaining system reliability and scalability. Walk away with actionable patterns for building AI agent systems that balance automation with appropriate human oversight.

### Secure Multi-tenant SaaS with AWS Lambda: A Tenant Isolation Deep Dive
video: https://www.youtube.com/watch?v=FWxwfcI7FTA
Code: CNS381
In this session, learn about AWS Lambda's execution environment lifecycle, diving deep into how the service manages isolation at the function level, and understanding the security implications of environment reuse patterns. Learn about traditional patterns for compute isolation in multi-tenant environments, as well as explore Lambda's tenant isolation mode - a new powerful capability that enables tenant-level compute separation without operational overhead. Explore how to implement robust tenant isolation strategies, manage state across executions, and leverage Lambda's security boundaries effectively. Whether building new SaaS applications or enhancing existing ones, leave with practical knowledge to implement secure multi-tenant architectures at scale.

### Launch web applications in seconds with Amazon ECS Express Mode
video: https://www.youtube.com/watch?v=TllCWtY7zRc
Code: CNS379
What if you could deploy a production-ready containerized application with just one command? Amazon ECS Express Mode makes this possible. In this lightning talk, watch a live demonstration of deploying a containerized application that's instantly production-ready with automatic URL generation, scaling, and AWS best practices built-in. Learn how you can start simple and still access the full power of ECS as your application needs grow. See how we're revolutionizing container deployment on AWS, turning hours of configuration into seconds of execution.

### Supercharge Serverless testing: Accelerate development with Kiro
video: https://www.youtube.com/watch?v=BsQKz6tw8UE
Code: CNS427
Struggling with serverless testing? The secret isn't just better tests - it's better architecture. In this interactive code talk, discover how GenAI transforms from a code generator to your architectural guide, accelerating serverless development through clean design patterns and strategic testing approaches. Through live demonstrations, you'll see how GenAI guides the evolution of Lambda functions to a testable architecture, generates maintainable test suites that scale across teams, and uses strategic insights to provide proactive architectural recommendations. Walk away with practical techniques to achieve faster test execution, test reliability, and architectural insights that prevent future technical debt.

### Lambda Managed Instances: EC2 Power with Serverless Simplicity
video: https://www.youtube.com/watch?v=7mWa2HpCZfg
Code: CNS382
AWS Lambda Managed Instances enables you to run Lambda functions on your choice of EC2 compute. With Lambda Managed Instances, you can optimize the performance and cost efficiency of your functions by utilizing specialized EC2 instance types and EC2 pricing benefits, while maintaining the familiar Serverless programming model and benefits like automatic patching and scaling. This session will provide an in-depth overview of how to get started with Lambda Managed Instances and a behind-the-scenes look at how Lambda manages and scales your instances to ensure a seamless serverless experience.

### Build AI-powered developer experiences with MCP on ECS and EKS
video: https://www.youtube.com/watch?v=HJz_kW1tEAk
Code: CNS358
AI coding agents are transforming how developers build and operate modern cloud-native applications. With tools such as Kiro CLI, Kiro IDE, or any MCP-compatible AI coding assistant, developers are embracing AI to move faster and scale smarter. This session explores how Model Context Protocol (MCP) servers for AWS services like ECS and EKS provide real-time, contextual code assistance to AI-powered coding agents. Learn how MCP servers help developers streamline code generation, deployment, and debugging by embedding infrastructure awareness directly into the AI assistant. Discover how teams are using MCP to boost productivity, reduce complexity, and build more reliable containerized applications at scale.

### Amazon EKS Auto Mode: Evolving Kubernetes ops to enable innovation
video: https://www.youtube.com/watch?v=v9i5L37PmtE
Code: CNS354
Amazon EKS Auto Mode fully automates Kubernetes cluster management for compute, storage, and networking on AWS. In this session, discover how EKS Auto Mode reduces operational complexity through automatically provisioned infrastructure, managed core add-ons, streamlined upgrades, and seamless integration with AWS services. EKS Auto Mode continuously selects optimal EC2 instance types, dynamically scales resources, and optimizes costs to efficiently utilize compute. This session includes a demo of creating new clusters, explores the latest enhancements and features, and previews upcoming capabilities. Learn how Amazon EKS Auto Mode enables teams to focus on innovation rather than cluster infrastructure management.

### Building the future with AWS Serverless
video: https://www.youtube.com/watch?v=Jzhp3ppiaIk
Code: CNS211
Want to build and ship to customers faster than ever? Want to see a smile on your developers faces as they build SaaS applications, web apps, or event driven apps that delight end-users? Then swing by this session and see what's possible when infrastructure "disappears"! Discover how AWS Serverless transforms ideas into production applications at unprecedented speed, delivering enterprise governance and cost control by default. In this demo-rich, high-energy session, watch us build an application in just 30 minutes using newest innovations announced this week. In this session, you will experience our developer-first enterprise-ready strategy firsthand: exceptional performance, automatic availability, and intelligent cost optimization, while your team focuses purely on business logic.

### Scaling Serverless with platform engineering: A blueprint for success
video: https://www.youtube.com/watch?v=GjWaLj4Y86U
Code: CNS361
As serverless adoption grows, teams need consistent patterns for security, observability, governance, and CI/CD to avoid duplicating efforts and architectural inconsistencies.This session explores serverless platform engineering through a lens of architectural blueprints: a structured approach that promotes consistency while empowering teams to focus on core business value. Learn what constitutes a practical serverless blueprint, technically and culturally, and how Agentic AI assistants are transforming platform operations. Leave with actionable insights for scaling serverless adoption across your organization.

### Accelerate software delivery with Amazon ECS
video: https://www.youtube.com/watch?v=mtJnyAHfgSU
Code: CNS315
In today’s fast-paced landscape, development teams need to deploy code changes to production safely and frequently to deliver business value faster. Learn how Amazon Elastic Container Service (ECS) capabilities make deployments safer and more reliable for different applications, including blue/green deployments with zero-downtime rollouts, traffic shifting, validation hooks, and automated rollback to help you respond quickly to changing requirements and dependencies.

### From code to cloud: Accelerate application development with Amazon ECS
video: https://www.youtube.com/watch?v=Ns88rkEvhTE
Code: CNS341
This session explores the latest ECS innovations, including ECS Express Mode, accelerating development for both individual developers and platform teams. We will break down how modern applications run on ECS and show how built-in observability, deployments, and security integrations simplify operations. Learn how Express Mode simplifies deployment while preserving control, and hear from a customer who built an internal developer platform on ECS to improve consistency and scale. Discover techniques to optimize workflows, enhance reliability, and remove undifferentiated heavy lifting. Leave with practical strategies to increase development velocity using the newest ECS capabilities.

### [NEW LAUNCH] Deep Dive on AWS Lambda durable functions
video: https://www.youtube.com/watch?v=XJ80NBOwsow
Code: CNS380
AWS Lambda durable functions enhances Lambda's programming model to simplify building fault-tolerant applications using familiar programming language patterns in JavaScript, TypeScript, or Python. We'll explore new capabilities that simplify failure handling through built-in retry mechanisms, efficient handling of human-in-the-loop interactions, and state management to track progress. Through an interactive demo, you'll see how to get started with Lambda durable functions in your IDE, and use primitives like “steps” and “waits” for state management, failure handling, and seamless execution of long-running business logic. Leave equipped to leverage durable functions for your next project, simplifying architectures and deliver fault-tolerant applications faster.

### Under the hood: Architecting Amazon EKS for scale and performance
video: https://www.youtube.com/watch?v=eFrSL5efkk0
Code: CNS429
Amazon EKS continues to push the boundaries of what's possible. Join this session to understand the engineering principles and design decisions that drive Amazon EKS's evolution to support massive scale while maintaining simplicity and reliability. We'll highlight key Kubernetes control plane performance improvements and storage layer optimizations made to support ultra-scale clusters of up to 100k nodes. We'll also share our approach to providing customers more flexibility and choice over their control plane's performance and capacity.

### Networking and observability strategies for Kubernetes
video: https://www.youtube.com/watch?v=9HTSa_JsoAQ
Code: CNS417
Join this session to explore advanced networking and observability capabilities in Amazon EKS, from securing multi-tenant environments to gaining deep visibility into cluster traffic patterns. We'll share comprehensive strategies for implementing layered network security controls at both infrastructure and application layers which enable granular traffic observability and optimize network performance across distributed workloads. Learn best practices for fine-grained access control, efficient traffic monitoring, and automated policy enforcement. Finally, discover how to leverage Amazon EKS' integration with AWS services to build robust, observable, and secure Kubernetes environments while maintaining operational efficiency.

### Build safe and resilient deployment pipelines for Amazon ECS
video: https://www.youtube.com/watch?v=Z_21fo3BmEc
Code: CNS353
Learn how to build production ready CI/CD pipelines for Amazon ECS that prioritize safety and resilience through this interactive lightning talk. We'll showcase rolling deployment strategies that minimize service disruption and blue green deployments that enable zero downtime releases with instant rollback capabilities. You'll learn practical ways to build deployment safeguards, automate rollbacks, and monitor releases to ensures, your containerized applications deploy safely.

### Deep Dive: ECS Managed Instances & Blue/Green for Resilient Services
video: https://www.youtube.com/watch?v=88PFI55eKzs
Code: CNS416
Dive deep into Amazon ECS Managed Instances, a new compute paradigm for container workloads, and learn how to leverage it alongside sophisticated Blue/Green deployment strategies. This session explores architectural patterns, best practices, and real-world examples of building resilient services. We share how resilience principles shaped one of AWS's core orchestration services and why this matters for your container strategy. We'll examine advanced deployment techniques, automatic rollbacks, and maintaining zero-downtime during updates. Essential knowledge for architects and developers building production-grade containerized applications at scale.

### From Trigger to Execution: The Journey of Events in AWS Lambda
video: https://www.youtube.com/watch?v=4zFJ3zDWgeM
Code: CNS423
Dive deep into AWS Lambda's event processing ecosystem. We'll explore diverse event sources including queuing (SQS), streaming (Kinesis, DynamoDB Streams), and private sources (EventBridge Pipes, Kafka). Uncover Lambda's sophisticated message buffering and synchronous invocation mechanisms. Learn how Lambda ensures high availability through static stability and rapid AZ failover, and manages backpressure to prevent system overload. We'll examine Lambda destinations for advanced event routing and error handling. By mastering these concepts, you'll optimize your serverless architectures for reliability, performance, and scalability. Join us to unlock the full potential of event-driven computing with AWS Lambda, from trigger to execution and beyond.

### Designing mission critical applications with serverless services
video: https://www.youtube.com/watch?v=DF8sK2xkhgQ
Code: CNS362
In this session, learn how to design mission-critical systems that process millions of transactions daily, on serverless services. Beginning with a legacy system, we'll decompose a monolith and discuss key serverless patterns to help accelerate modernization efforts. This session highlights a transformational journey and the adoption of services like AWS Lambda, AWS Step Functions, Amazon DynamoDB, Amazon Simple Queue Service (Amazon SQS), and Amazon Simple Notification Service (Amazon SNS), enabling scalable and resilient processing.

### Generative and Agentic AI on Amazon EKS
video: https://www.youtube.com/watch?v=2T4aYAoDOkk
Code: CNS344
AI is creating new opportunities, and organizations need speed-to-market, scalability, performance, and cost efficiency to bring ideas to life. Amazon EKS provides the trusted and flexible foundation for your AI journey as you build new experiences using AI inference, agents, and model fine-tuning. In this session, we will cover recent innovations in Amazon EKS that empower you with the latest AI capabilities and we will share real-world architectures, best practices, and examples to leave you equipped with the information you need to accelerate your AI initiatives.

### Debug Lambda functions deployed in cloud like never before
video: https://www.youtube.com/watch?v=yFmaMNN75-c
Code: CNS367
Discover AWS Lambda's groundbreaking remote debugging capability, allowing developers to debug functions deployed in AWS cloud from local IDE for the first time. Learn how to set breakpoints, step through code line-by-line, inspect variables, and analyze call stacks in live Lambda functions. Experience practical debugging techniques for complex serverless scenarios with minimal setup and performance impact. Whether you're new to Lambda or an experienced developer, this session will transform your debugging workflow, dramatically reducing troubleshooting time and improving development efficiency.

### Implementing security best practices for serverless applications
video: https://www.youtube.com/watch?v=yDhR5VwcnYo
Code: CNS360
Discover how to maximize security in serverless architectures while maintaining developer velocity. This session explores enterprise-proven security best practices across the serverless application lifecycle, from development to production. Learn how to leverage AWS's built-in security features, implement effective security controls, and establish proper guardrails without hampering innovation. Drawing from real customer experiences, we'll demonstrate practical approaches to strengthen your security posture while enabling developers to build and deploy with confidence.

### Simplify your Kubernetes journey with Amazon EKS Capabilities
video: https://www.youtube.com/watch?v=Wl12hmjFh5E
Code: CNS378
Amazon EKS has launched new managed Kubernetes capabilities for workload orchestration and resource management, to help you build and scale with Kubernetes on AWS. Kubernetes is a powerful standard for scheduling workloads, but supporting multiple environments, managing fleets of clusters, and maintaining configuration at scale all present challenges and friction. This typically results in installing and managing open source components yourself. In this session, learn how you can leverage Amazon EKS to more easily meet these foundational needs, with AWS doing the heavy lifting so that you can focus on building and shipping software, rather than managing and scaling platforms.

### What's new with AWS Lambda
video: https://www.youtube.com/watch?v=Ce9lJzpHBJ0
Code: CNS376
Discover the latest innovations in AWS Lambda that go beyond traditional event-driven applications. In this lightning talk, we'll showcase the game-changing capabilities that we just launched at re:Invent. Learn how these features can accelerate your development process and scale your applications effortlessly. Whether you're building proof-of-concept or production-ready solutions, see how Lambda's simplicity and power can help you deliver faster results for web applications, AI solutions, and event processing workloads.

### Best practices for serverless developers
video: https://www.youtube.com/watch?v=tMvwM_KXNPA
Code: CNS403
Do you want to take advantage of the full power of serverless architectures for your production workloads? Are you wondering how events can help your applications scale? Have you been trying to tune your applications for higher performance and lower cost? This session provides architectural best practices, optimizations, and useful shortcuts that experts can use to build secure, high-scale, and high-performance serverless applications.

### Modernize containers for AI agents using AgentCore Gateway
video: https://www.youtube.com/watch?v=6autfsn1fy8
Code: CNS422
In this session, learn how to transform your existing containerized applications into powerful components of modern AI-powered workflows. We'll demonstrate how AgentCore Gateway acts as a bridge, enabling your Amazon EKS-based microservices to seamlessly interact with AI agents without requiring substantial refactoring or rebuilding. Through practical examples and a live demonstration, we'll explore a key modernization pattern that allows organizations to leverage their existing container investments while participating in the emerging landscape of agentic systems. You'll see firsthand how AgentCore Gateway can expose your microservice interfaces, making them instantly accessible to AI agents and enabling participation in complex, automated workflows.

### Navigate cloud compute with Fargate and ECS Managed Instances
video: https://www.youtube.com/watch?v=POtESGaXcaQ
Code: CNS342
Amazon ECS offers multiple compute options that enable architects to optimize for performance, cost, and operational requirements. This session provides a comprehensive guide to using AWS Fargate, Amazon ECS Managed Instances, and self-managed EC2 with Amazon ECS. We’ll dive into the technical architecture, operational models, and cost implications of each compute type through real world scenarios. You’ll learn the inflection points when matching compute options to specific application patterns including batch processing, web services, and data intensive workloads.

### Building event-driven architectures using Amazon ECS with AWS Fargate
video: https://www.youtube.com/watch?v=xE--P0NjUF8
Code: CNS307
Event-driven architecture (EDA) enables organizations to build highly flexible and resilient systems, and customers are leveraging serverless containers to run EDA workloads due to its ease of use, scalability, and deep integrations with AWS serverless services. This session explores practical aspects of implementing EDA on Amazon ECS with AWS Fargate, focusing on patterns for consuming events in containerized environments using AWS Step Functions, Amazon SQS, and Amazon EventBridge. Learn how to build scalable, fault-tolerant, and event-driven solutions that can adapt to changing business requirements.

### The future of Kubernetes on AWS
video: https://www.youtube.com/watch?v=Q6HT6zFcWzo
Code: CNS205
Kubernetes has become a standard way for organizations looking to modernize their application portfolios. AWS developed Amazon EKS to make Kubernetes more accessible to organizations of all sizes, helping them focus on what matters most for their businesses. In this session, join Amazon EKS product leadership to learn about the latest innovations and strategies for building Kubernetes platforms and applications faster. Discover how various organizations use Amazon EKS to run their most demanding applications in the cloud, on premises, and at the edge.

### Real-time insights for smart manufacturing with AWS Serverless
video: https://www.youtube.com/watch?v=Me14ltJ8WWE
Code: CNS375
Manufacturing facilities need instant access to operational data for smarter decision-making. This serverless solution leverages AWS Lambda, Amazon Timestream, and Amazon S3 to deliver real-time, multilingual safety protocols and technical insights to the factory floor. This architecture eliminates infrastructure overhead while enabling immediate analysis of production data, helping manufacturers optimize operations and maintain safety compliance through data-driven insights.

### Streamline Amazon EKS operations with Agentic AI
video: https://www.youtube.com/watch?v=4s-a0jY4kSE
Code: CNS421
In this code talk, learn how to build agentic AI systems that automate Amazon EKS cluster management, from real-time issue diagnosis to guided remediation. Discover how to create agents that connect with AWS services through Model Context Protocol (MCP) to simplify operational tasks like incident response and debugging. The live coding demo showcases how agentic systems can leverage tribal knowledge within a company to provide contextual troubleshooting assistance and even auto remediation. Join us to discover best practices and tips for enhancing EKS operations with AI agents.

### Enhancing container security with Amazon ECR
video: https://www.youtube.com/watch?v=7FWolDYQiNk
Code: CNS208
Discover how Amazon Elastic Container Registry (ECR) helps organizations strengthen their container security posture through automated security controls and seamless integrations. This lightning talk demonstrates Amazon ECR's security capabilities that enable organizations to ensure container image integrity throughout their deployment pipeline. Through practical examples, learn how Amazon ECR helps implement security best practices while reducing operational overhead. Whether you're running containers on Amazon EKS, Amazon ECS, or in hybrid environments, see how Amazon ECR's security features can help protect your containerized workloads.

### Supercharge Lambda with Hono: The lightweight web framework
video: https://www.youtube.com/watch?v=Nsn6z6EeE4A
Code: CNS374
Enhance your Lambda development experience with Hono, a TypeScript-friendly framework that brings familiar web patterns to serverless functions. This lightweight framework enables clean, intuitive routing while leveraging Lambda's full scalability potential. This lightning talk demonstrates how Hono's unified router simplifies development, reduces cold-start times, and complements existing AWS tooling. Through live examples, you'll learn practical patterns for building maintainable, production-grade APIs that enhance developer experience without compromising performance.

### Accelerate building Serverless apps with Amazon Q and MCP servers
video: https://www.youtube.com/watch?v=mc-xgXdVEhc
Code: CNS373
Experience the future of application development as we demonstrate how to transform a simple prompt into a fully functional serverless application. Watch live coding that showcases how to combine Amazon Q with AWS serverless services using MCP servers to create dynamic, scalable solutions. This session will demonstrate practical implementation techniques, architectural best practices, and how to accelerate development while maintaining production-ready quality.

### From monolith to microservices: Migrate and modernize with Amazon EKS
video: https://www.youtube.com/watch?v=9co9Du-9Wdk
Code: CNS210
Organizations face the challenge of migrating legacy applications and modernizing them for cloud-native architectures. This session will cover how to leverage Amazon EKS Hybrid Nodes to transform legacy workloads into cloud-native architectures. Learn to evaluate your current stack, identify transformation opportunities, and implement effective modernization strategies. We'll explore tools and best practices to containerize applications, embrace microservices, and harness Kubernetes power. Discover how Amazon EKS enables seamless migration paths and running containerized workloads across on-premises and cloud environments. This approach reduces operational burden, cuts costs, and accelerates innovation—no matter where you are in your migration and modernization journey.

## Cloud Operations

### Accelerating incident response through AIOps
video: https://www.youtube.com/watch?v=Ny4rrINHPe0
Code: COP334
Discover how cutting-edge AI technologies are revolutionizing incident management and dramatically reducing Mean Time to Resolution (MTTR). This session explores how generative AI is transforming operational practices by automatically analyzing telemetry data, identifying patterns, surfacing actionable insights and leveraging AI agents. Learn how modern AI capabilities can convert hours of manual troubleshooting across multiple systems into streamlined investigations resolved in minutes.

### Streamline Multi-Organization Billing with AWS Billing Transfer
video: https://www.youtube.com/watch?v=hAO6y7CwYIQ
Code: COP366
Discover how Billing Transfer enables centralized billing and financial management across multiple AWS Organizations from a single account. This makes billing operations more efficient and scalable while ensuring individual management accounts retain complete security and governance autonomy over their AWS accounts. Billing Transfer also helps customers protect proprietary pricing data without compromising organizational independence, addressing both operational and compliance requirements for complex enterprise environments. Attendees will learn how to simplify their cross-organizational billing and cost management workflows using Billing Transfer.

### Leverage observability to build responsible AI applications
video: https://www.youtube.com/watch?v=KjGAR_WCtWE
Code: COP360
As AI adoption accelerates, maintaining effective oversight of machine learning systems becomes crucial. This lightning talk explores how CloudWatch enables responsible AI observability through Amazon Bedrock. Learn practical approaches to monitor model performance, track usage patterns and gain insights into emerging safety concerns, detect hallucinations, misuse and harmful content using native integrations between CloudWatch and Bedrock.

### Monitor the quality and accuracy of your generative AI workloads
video: https://www.youtube.com/watch?v=YMiHLRF4a5M
Code: COP418
Join this live coding session to learn how Amazon CloudWatch enables AI observability and troubleshooting. We'll build agentic applications using Amazon Bedrock AgentCore and Amazon EKS with Strands Agent SDK, automatically instrumented through AWS Distro for OpenTelemetry (ADOT). Learn how to visualize agent and model telemetry in CloudWatch's generative AI dashboard, and troubleshoot common challenges like latency, errors, throttling, and token usage. Leave with practical skills to build and maintain reliable AI applications.

### Centralize Multicloud Management using AWS
video: https://www.youtube.com/watch?v=qQqZdoQYWs4
Code: COP342
Operating in a multicloud environment can introduce operational complexity. In this session, learn to streamline operations with AWS Systems Manager, which allows for easier instance management across all environments. Gain insights into performance with Amazon CloudWatch and Amazon Managed Grafana, which delivers a unified dashboard of metrics and logs from any data source. With these services, you can simplify day-to-day tasks, maintain control, and optimize resources; whether your workloads span AWS, on-premises, or multiple clouds. Take the complexity out of multicloud and focus on what really matters—running your business.

### [NEW LAUNCH] What’s new with Amazon CloudWatch
video: https://www.youtube.com/watch?v=MQmNzKZsx44
Code: COP363
Learn how Amazon CloudWatch helps you go from data to decisions faster, simpler and more autonomously — from streamlined data ingestion and analytics workflows to new AIOps capabilities. We’ll showcase the latest innovations across CloudWatch that make ingesting and analyzing data easier at any scale. We’ll show how you can use agentic observability systems that make your operations faster and smarter. Whether you’re a builder, SRE, or product owner, discover how AWS observability is redefining how you collect, understand, and act on your telemetry.

### Multi-Region disaster recovery & resilience testing (feat. Fidelity)
video: https://www.youtube.com/watch?v=jZIaliFsPIw
Code: COP358
Explore how AWS innovations are revolutionizing disaster recovery (DR) strategies for enterprise-scale organizations. Managing thousands of applications across AWS Regions demands sophisticated DR capabilities that have historically required complex and resource-intensive custom development. Learn how Fidelity transformed DR for 8,500 mission-critical applications by using the multi-Region recovery orchestration, live dashboards, and reporting capabilities of Amazon Application Recovery Controller's Region switch feature. Combined with AWS Fault Injection Service, Fidelity also validates their recovery procedures under realistic conditions to bolster confidence in their DR plan. Discover how AWS enables enterprises to modernize their infrastructure operations, improve compliance, and enhance business continuity for mission-critical applications.

### Governance that Enables Innovation at Scale feat. Eli Lilly and Company(COP346)
video: https://www.youtube.com/watch?v=V3DF29pXJko
As enterprises expand their cloud footprint, they want to set up flexible and secure cloud environments that can easily adapt to business processes. By modernizing cloud governance with AWS Control Tower, customers can experiment, innovate, and scale more quickly in a secure and resilient manner. Learn how Eli Lilly, an American medicine company, successfully modernized their governance structure by migrating to AWS Control Tower with zero downtime for critical workloads. Learn how they implemented controls to meet compliance requirements and integrated Account Factory for Terraform to automate provisioning, enhance agility, improve security posture, and innovate faster, so they can focus on improving lives and communities.

### What's new in AWS cost Optimization
video: https://www.youtube.com/watch?v=R1yO7HwTB9I
Code: COP202
Discover the latest advancements in AWS cost optimization strategies and tools designed to help you operate cost-effectively while maintaining high performance. AWS continues to enhance its suite of management tools that monitor resource performance and costs, while providing recommendations for rightsizing and optimizing purchasing decisions. Join us to stay current with the latest best practices and tools for managing your AWS spending efficiently.

### Building reliable operations, feat. Fannie Mae
video: https://www.youtube.com/watch?v=q9lfBSHEibo
Code: COP340
Managing incidents effectively across complex infrastructure remains a challenge for many organizations. In this session, learn proven practices for building reliable operations and reducing Mean Time to Resolution (MTTR) through effective incident management. We'll showcase how Fannie Mae transformed their operations by building a cross-region observability platform on AWS, enabling them to automate incident response and improve reliability across their hybrid environment. Walk away with practical strategies for implementing automated incident management, establishing effective on-call processes, and leveraging AWS services to enhance operational reliability within your organization.

### Building and validating cloud controls with generative AI
video: https://www.youtube.com/watch?v=bRTSI-UKl0s
Code: COP350
Managing controls and compliance across AWS environments traditionally requires significant manual effort and expertise. This technical session demonstrates how to leverage generative AI to automate and enhance compliance monitoring and validation processes. Learn how GenAI can accelerate AWS account customization through AWS Control Tower, author AWS Config rules, and analyze AWS CloudTrail logs. Leave this session with practical examples and patterns for using GenAI to reduce the complexity of governance while strengthening your compliance and security posture.

### Elevating application reliability
video: https://www.youtube.com/watch?v=-P2hll4zioI
Code: COP336
Discover how to build and maintain resilient infrastructure using AWS native services, including Amazon CloudWatch, AWS Systems Manager, and AWS CloudTrail. We'll demonstrate automatic anomaly detection and preventive measures implementation. Explore robust logging architectures for rapid incident investigation and continuous operational visibility. Learn to use generative AI for accelerated incident analysis and automated response playbooks. Whether dealing with infrastructure failures, security incidents, or performance degradation, you'll gain practical architectures and implementation patterns to enhance your organization's resilience and minimize recovery time. Walk away with actionable strategies for maintaining operational excellence at scale.

### From Reactive to Proactive: Infrastructure governance by design
video: https://www.youtube.com/watch?v=iXor74El2D8
Code: COP352
Many organizations struggle to maintain consistent security controls across their cloud infrastructure as they scale, often discovering compliance violations only after resources are deployed. This reactive approach leads to security gaps, compliance issues, and costly remediation efforts. This code talk will discuss security best practices using AWS CloudFormation Hooks and AWS CloudFormation Guard, demonstrating how to prevent non-compliant infrastructure deployments before they occur. You will learn how to write CloudFormation Guard domain-specific language (DSL) rules for static template validation and integrate them with CloudFormation Hooks, including managed hooks, to enforce security standards proactively across your organization.

### Elevate application and generative AI observability
video: https://www.youtube.com/watch?v=vxzq8GthOLs
Code: COP326
This session demonstrates how to leverage Amazon CloudWatch's comprehensive observability capabilities for both traditional applications and generative AI workloads. Customers building generative AI-powered workloads face challenges in understanding end-user outcomes, AI performance, health, accuracy, and quality issues at scale. Whether you're dealing with high latency, excessive token consumption, or unexpected errors, Amazon CloudWatch's pre-built dashboards provide comprehensive monitoring capabilities and insights into end-user outcomes, AI performance, health, and accuracy. Learn how observability can help bring reliability across your entire application stack.

### Move beyond reactive: Transform cloud ops with AWS DevOps Agent
video: https://www.youtube.com/watch?v=JajBEYle67I
Code: COP362
Is your operations team consumed by daily firefighting? Do you lack the time to evaluate and improve your operational posture? Move from reactive firefighting to proactive operational improvement with AWS DevOps Agent, a frontier agent that resolves and proactively prevents incidents, continuously improving reliability and performance of applications in AWS, multicloud, and hybrid environments. We’ll show you how you can leverage AWS DevOps Agent to integrate with your DevOps toolset including AWS and non-AWS observability tools, code repositories, and pipelines to correlate and connect the dots across signals to surface concerning trends and provide prioritized improvements to drive operational excellence.

### Comprehensive observability with Mobile RUM and Application Map
video: https://www.youtube.com/watch?v=z1qnPTUZZ9M
Code: COP364
AWS Application Signals connects mobile user experiences to APM insights, providing comprehensive visibility. Application Maps create intuitive visualizations revealing dependencies and bottlenecks across distributed systems. Implement Real User Monitoring (RUM) for iOS and Android to capture metrics like startup times, UI responsiveness, network calls, and crash analytics. Through code examples, learn to instrument mobile applications, correlate frontend experiences with backend performance, and optimize your application stack. Combining mobile RUM with Application Maps creates a powerful observability toolkit delivering actionable insights from user interaction to service performance.

### Balancing Agility and Compliance feat. The Digital Agency of Japan
video: https://www.youtube.com/watch?v=ETKTu-nAvDk
Code: COP349
Regulated industries face the challenge of innovating with agility while addressing stringent security and compliance requirements in the cloud. In this session, learn how the Japanese government successfully implemented a centralized governance model for cloud adoption across 30 ministries and 1,700 local government, enabling over 5,000 accounts to be managed seamlessly. With AWS Cloud Governance services like AWS Control Tower, AWS Config, and AWS Security Hub, regulated and public sector industries can streamline operations, enhance governance, and meet evolving compliance requirements to strike a balance between central control and local autonomy.

### Implementing observability at scale: A blueprint for success
video: https://www.youtube.com/watch?v=GxZ2c4XsXOw
Code: COP328
Achieving comprehensive observability to ensure optimal performance, reliability, and user experience is crucial for businesses. In this session, we will explore best practices for collecting and analyzing metrics, traces, and logs across your AWS environments. Discover techniques for streamlining agent management, optimizing alerting, and enabling cross-account observability. Learn how to reduce operational overhead while gaining deeper visibility into your applications' performance and health in a cost-optimized manner.

### Building Sovereign Cloud Environments
video: https://www.youtube.com/watch?v=zxvDiXPl6_Q
Code: COP409
As organizations scale their operations globally, they need to meet evolving data residency, security, compliance, and business continuity requirements. This session explores how AWS Control Tower and Landing Zone Accelerator on AWS support key sovereignty requirements, including country-specific compliance frameworks, regional service selection, automated controls for data movement, and cross-border transfers. Through real-world examples, the session demonstrates how organizations can leverage AWS to implement country-specific security controls, maintain operational consistency across multi-region deployments, accelerate cloud compliance, and deploy automated security and compliance at scale.

### What's New with AWS Cost Management
video: https://www.youtube.com/watch?v=-aKGRHK5zRg
Code: COP203
Join us and learn new features in the AWS Cloud Financial Management portfolio that can transform how your organizations analyze, plan, and manage your cloud spending. In this session, explore new advanced data analytics capabilities, enhanced cost allocation features, and improved reporting tools that enable deeper financial insights. Learn how AWS is expanding its FinOps toolset with new AI-powered solutions and sophisticated data management features to support your cloud financial maturity journey.

### Optimize software and AI Agent procurement with AWS Marketplace
video: https://www.youtube.com/watch?v=YBwdxefpgo4
Code: COP212
Transform your software and AI agent procurement with the governance and reporting capabilities of AWS Marketplace. In this session, learn how to visualize your software deployment footprint, distribute licenses efficiently, and gain visibility into spend and usage using the out-of-box tools and built-in features of AWS Marketplace. Discover how leading enterprises are accelerating cloud procurement through efficient use of the Single Pane of Glass Dashboard, purchase orders, and our new AI Agents and Tools solution category. See practical strategies for implementing software governance that reduces administrative overhead and enables procurement at scale.

### Observability for AI Agents and Traditional Workloads
video: https://www.youtube.com/watch?v=oYpCvqZk9SQ
Code: COP335
Modern applications combine AI agents with traditional software components, creating hybrid systems requiring unified monitoring. This session demonstrates using Amazon CloudWatch to observe your complete application stack—from AI agent decision-making and behavior patterns to traditional infrastructure metrics like CPU and memory usage. Learn practical techniques for tracking AI agent performance alongside existing application monitoring, correlating issues between AI components and traditional services, and using Amazon CloudWatch's search capabilities to identify problems quickly. We'll show how customers use Amazon CloudWatch Application Signals to maintain reliability when AI agents interact with conventional workloads, streamlining troubleshooting across hybrid environments.

### Disaster Recovery (DR) with AWS Elastic Disaster Recovery Service
video: https://www.youtube.com/watch?v=IfVpaSe4H4k
Code: COP356
Scaling your disaster recovery (DR) strategy when you're working with environments that contain databases, directory services, and ERP solutions isn't easy. In this session, we'll go over best practices for scaling your testing and application recovery capabilities, and show you how to get more out of your DR environments with AWS Elastic Disaster Recovery.

### Observability & Security unite: Unify your data in Amazon CloudWatch
video: https://www.youtube.com/watch?v=5-_l3MYJdLs
Code: COP361
Managing operational, security, and compliance data in separate silos slows troubleshooting and weakens security posture. Learn how Amazon CloudWatch's enhanced capabilities unify your data with flexible analytics across teams and use cases. See how leading organizations leverage CloudWatch's simplified log management and integrated analytics to accelerate root cause analysis and enable comprehensive insights.

### Unified multicloud observability
video: https://www.youtube.com/watch?v=mcHg8Q8W2UU
Code: COP368
Multicloud environments present unique observability challenges such as enabling end-to-end visibility of distributed applications and dealing with fragmented tools. This lightning talk will showcase implementation patterns using both open source and cloud-native tooling. You'll leave with clear selection criteria for choosing the right pattern based on your organization's scale, technical constraints, and operational maturity.

### Behind the scenes: How AWS drives operational excellence & reliability
video: https://www.youtube.com/watch?v=Z-eo1FMhksg
Code: COP415
How does AWS maintain operational excellence at a global scale? We'll dive deep into our operational best practices, culture, and learnings we've developed to operate large-scale services. We will also demonstrate some of the most-loved features in Amazon CloudWatch by AWS operators that you can readily deploy to improve operational efficiency and reduce Mean Time To Resolve (MTTR). You'll learn best practices for implementing scalable observability, drawn from our experience operating some of the largest distributed systems on Earth.

### Advanced multicloud cost reporting with FOCUS
video: https://www.youtube.com/watch?v=YxkmvQxjWFk
Code: COP419
In this interactive code talk, we'll dive into adopting the FinOps Open Cost and Usage Specification (FOCUS) for unified cloud cost reporting. Participants will learn how to overcome cross-cloud reporting challenges, implement the FOCUS data model, query FOCUS data and visualize the data across multiple providers using FOCUS's standardized schema. Leave with working code samples and practical strategies to implement FOCUS in your organization, enabling true financial transparency across your multicloud environment.

### Drive operational excellence for modern applications
video: https://www.youtube.com/watch?v=OQdAmnWcgqE
Code: COP327
Modern applications built with microservices, containers, and serverless require advanced observability practices. This session showcases how CloudWatch will help you understand your application and infrastructure as well as your business and customer experience. Attendees will explore strategies for implementing observability in modern architectures and learn how to leverage new and existing AWS observability features to detect issues faster and reduce mean time to resolution while maintaining reliability at scale. Participants will also learn how to use these tools to accelerate deployments and break down silos between teams.

### Building agentic workflows for augmented observability
video: https://www.youtube.com/watch?v=fLDjHr6eEIw
Code: COP405
Drowning in observability data but starving for insights? In this live, interactive coding session, we'll build an AI agent that transforms raw telemetry into actionable intelligence. We'll build a system that correlates metrics, logs, and traces from Amazon CloudWatch. Our agent will analyze patterns, create relevant monitoring artifacts, and provide natural language explanations of complex issues. We'll show how to productionize the agent to autonomously respond to operational events, creating a proactive observability workflow. Join us to explore the future of AI-augmented observability.

### The incident is over: Now what?
video: https://www.youtube.com/watch?v=L5PvkwkpeAM
Code: COP216
Optimal operational practice defines how to handle inevitable incidents and recover quickly. What about the aftermath? How do we ensure that the true root cause is tracked down and that effective preventive actions are planned for implementation? How do we turn every incident into an organization-wide learning opportunity? How do the shared responsibility model and third-party software vendors come into play? We'll share our mental models and decades-long experience around Root Cause Analysis and Correction of Error (COE), so you can drive an effective practice in your own organization.

### Innovation Sandbox on AWS: Automating Temporary Cloud Environments
video: https://www.youtube.com/watch?v=KJzK_6IoDrA
Code: COP351
Cloud administrators face challenges in efficiently managing temporary sandbox environments while maintaining security and cost control. Innovation Sandbox on AWS addresses this by automating the deployment and management of short-lived sandbox environments. It implements service control policies, spend controls, and account recycling mechanisms, saving weeks of administration time. This solution enhances operational efficiency, establishes cost governance, and empowers teams to experiment and innovate on AWS within controlled, standardized environments. Whether you're running GenAI experiments, managing student labs, or developer environments, learn how this solution can streamline your sandbox operations.

### AI-powered resilience testing and disaster recovery
video: https://www.youtube.com/watch?v=aG033p7YP7w
Code: COP420
Not all disaster recovery strategies can address the complex, dynamic nature of modern cloud infrastructures, leading to gaps in system resilience and compliance adherence. Discover how to enhance resilience and disaster recovery on AWS empowered by AI. This approach bridges infrastructure insights and application-level testing, enabling more effective disaster recovery preparation. You will learn how to leverage Large Language Models (LLMs) with AWS Resilience Hub and AWS Systems Manager to modernize testing, analyze infrastructure, and generate targeted AWS Fault Injection Service experiments and recovery runbooks. Walk away with practical examples of automated test generation with templates and learn to design prompts.

### Resilience testing and AWS Lambda actions under the hood
video: https://www.youtube.com/watch?v=AnegpGnS-cY
Code: COP414
As use of serverless technology grows, the resilience testing (also known as chaos engineering) for serverless becomes even more crucial for ensuring reliable and available applications. Join us as we demo new capabilities for testing the resilience of AWS Lambda-based workloads, and unpack how these faults were built and run under the hood. You'll also leave with valuable lessons gleaned from our customers' experiences with modern serverless applications.

### Scaling open source observability stack feat. Warner Bros Discovery
video: https://www.youtube.com/watch?v=zZXeASq9Trs
Code: COP333
Organizations using open source observability software often face challenges in managing complex underlying infrastructure. In this session, discover how to leverage AWS managed open-source services including Amazon Managed Service for Prometheus, Amazon OpenSearch Service, Amazon Managed Grafana, and OpenTelemetry to solve these obstacles effectively. You will learn how Warner Bros. Discovery implemented open source observability using modern architectural patterns for ingesting and processing telemetry data at scale, while maintaining security, and cost efficiency to accelerate incident response.

### Troubleshooting database performance issues at scale
video: https://www.youtube.com/watch?v=2O08fPo3uYY
Code: COP331
Managing database fleets at scale means finding that one problematic instance among hundreds before it impacts customers. This lightning talk demonstrates how to rapidly identify and resolve performance bottlenecks across diverse Aurora and RDS database engines. Learn to leverage CloudWatch Database Insights for fleet-wide monitoring, SQL-level diagnostics with execution plans and lock analysis, and performance trend analysis. The session reveals practical techniques for correlating application signals with database metrics, analyzing slow queries, performance troubleshooting workflows.

### Actionable controls for improving governance and compliance
video: https://www.youtube.com/watch?v=2bJ9F0tr29s
Code: COP347
Organizations often struggle to translate complex regulatory requirements into practical controls while maintaining continuous compliance and security assurance. Learn how to transform compliance frameworks into actionable AWS controls through effective gap analysis and control mapping. This session shows how to leverage AWS Control Tower, AWS Security Hub, AWS Config, and AWS Audit Manager to build and maintain a scalable governance strategy. We'll explore real-world examples of mapping common controls across multiple frameworks, implementing automated compliance checks, and creating custom control deployments. Discover how to streamline compliance reporting while maintaining continuous security assurance across your AWS organization.

### Building custom agents for intelligent AWS patch automation
video: https://www.youtube.com/watch?v=C1btPBwxaKg
Code: COP407
Organizations face mounting challenges from manual patching, fragmented compliance, and limited visibility. In this code talk, we'll build an agentic solution with Strands Agents SDK and AWS services to transform patch management. We’ll walk through turning operational requirements into interactive, production-ready agent workflows—driving automated remediation and rapid vulnerability checks. Attendees will leave equipped with implementation patterns, code samples, and best practices to streamline operations, and strengthen security.

### Advanced analytics with AWS Cost and Usage Reports
video: https://www.youtube.com/watch?v=shJvrQNn6Ec
Code: COP401
Are you looking to take your AWS cost management to the next level? In this live coding session, discover how to leverage AWS Cost and Usage Reports (CUR) alongside Amazon Q to streamline query development and automate code generation for detailed cost allocation. Learn best practices for breaking down costs, access control of your data access and optimization discoveries. Walk away with practical techniques for analyzing usage patterns, optimizing spend, and building secure, scalable cost analytics solutions on AWS.

## Artificial Intelligence

### Agentic AI Meets responsible AI: Strategy and best practices
video: https://www.youtube.com/watch?v=OGvXA1dAh1U
Code: AIM422
AI agents offer powerful capabilities and require thoughtful design to help manage risks. This session explores responsible agentic AI implementation with appropriate controls and governance. Understand some of the scientific frontiers that inform design considerations, including the language of AI agents, context management, agent interactions, and common sense reasoning. Learn approaches for human oversight, risk mitigation, evaluation methods, and control mechanisms to help align agent behaviors with organizational goals, and help make agentic AI both effective and trustworthy.

### Customize Amazon Nova models for enhanced tool calling
video: https://www.youtube.com/watch?v=nhlA06hMisc
Code: AIM380
Learn how to leverage Amazon SageMaker's training jobs with recipes to fine-tune Nova models using Direct Preference Optimization (DPO) and Supervised Fine-Tuning (SFT) techniques and seamlessly deploy them in Amazon Bedrock. This session demonstrates how to fine-tune Nova models for advanced tool-calling capabilities, enabling intelligent agents that can autonomously execute workflows by interfacing with multiple AWS services, custom APIs, and internal tools. Learn how to customize, evaluate, and deploy Nova models for production-ready agentic systems that can handle multi-step business processes while maintaining reliability and control.

### Unlock Advanced Model Training: Reinforcement Fine-tuning on Bedrock
video: https://www.youtube.com/watch?v=oNERioZEJiw
Code: AIM3327
Organizations struggle to customize AI models for complex tasks due to the extensive human annotation required for traditional fine-tuning approaches. Learn how Amazon Bedrock's new Reinforcement Fine Tuning (RFT) capabilities enable developers to train models using custom evaluators instead of large labeled datasets. Discover how to implement RFT with Amazon Nova and open-source models using techniques like RLVR for code generation and RLAIF for AI feedback. We'll demonstrate how these RL-based customization methods improve model accuracy, safety, and adaptability for enterprise applications while reducing the burden of data annotation.

### Build production AI agents with the Strands Agents SDK for TypeScript
video: https://www.youtube.com/watch?v=NzZOm-kaO94
Code: AIM3331
Discover how to build enterprise-ready AI agents using the newly launched Strands Agents SDK for TypeScript. This session introduces developers to a simple model-driven framework for building agents that run on any cloud, support multiple LLM providers, and integrate with the tools you already have. Learn how TypeScript developers can now leverage the same production-ready agent framework that Python teams have been using, with full type safety and seamless integration into modern JavaScript ecosystems. We'll cover key features, demonstrate multi-agent patterns, and explore deployment options from Amazon EKS to Amazon Bedrock AgentCore with live coding examples.

### From prompt to production: On-brand marketing images with Amazon Nova
video: https://www.youtube.com/watch?v=OiJ7MU8Gdus
Code: AIM373
Ad and marketing teams are racing to harness text-to-image models, but creating high-quality, on-brand visuals at production scale has remained unsolved. Until now. Generating marketing images isn’t just about automation; it’s about balancing speed, creative fidelity, and brand alignment—which has never before been explored in a scalable, production-ready workflow with agents. In this breakout session, discover the challenges of bringing text-to-image into real-world campaigns and the breakthrough that makes it possible. Join this session to learn how to create scalable, robust, and brand-aligned agentic workflows using Nova Canvas and Nova Pro, and see how AI can supercharge your creative pipeline.

### SageMaker HyperPod: Checkpointless & elastic training for AI models
video: https://www.youtube.com/watch?v=r9J10L2K0F4
Code: AIM3338
Transform your generative AI model development with checkpointless and elastic training on Amazon SageMaker HyperPod. Learn how checkpointless training eliminates costly downtime by automatically recovering from infrastructure faults in minutes instead of hours, using peer-to-peer state transfer without relying on restarting from checkpoints. Discover how elastic training can dynamically expand to claim idle accelerators or gracefully contract when higher-priority tasks need capacity, all without manual intervention. See how these innovations help you maintain forward training momentum despite infrastructure faults or fluctuations in resource availability, helping you scale and accelerate generative AI model development across hundreds to thousands of AI accelerators.

### SageMaker & MLflow: Innovate faster with no infrastructure management
video: https://www.youtube.com/watch?v=xgdmK3bMarg
Code: AIM3340
As organizations build and customize multiple AI models and agents, managing experiments, versions, and evaluations becomes increasingly complex. In this session, see how Intuit, a leader in financial technology, is using Amazon SageMaker with MLflow to accelerate their AI initiatives and empower their teams to build and deploy AI solutions with confidence. Discover how this new capability eliminates infrastructure management while providing comprehensive experiment tracking, model evaluation, and observability. Learn to efficiently manage your growing AI portfolio across traditional ML, custom models, generative AI applications, and fine-tuned agents—all from a single, streamlined environment.

### Build more effective agents through model customization
video: https://www.youtube.com/watch?v=sL9EU_O9Mxw
Code: AIM383
​Agentic applications interpret inputs and take actions within a customer’s enterprise environment, and model customization enables agents that understand the business and provides responses or actions that are appropriate for the use case. In this session, we will cover recent advancements like Nova customization on SageMaker AI and on-demand inferences on custom models, which lower the cost and effort needed for model customization. Explore customization techniques available through available recipes, walk through how you can enjoy the same low on-demand inference prices with your custom models, and learn how custom Nova models improve the price-performance for agentic use cases.

### Customize AI models & accelerate time to production with Amazon SageMaker AI
video: https://www.youtube.com/watch?v=WeI-1WB5leE
Customizing models often requires lengthy iteration cycles. Now with Amazon SageMaker AI, you can accelerate the model customization process from months to days. With an easy-to-use interface, you can quickly get started and customize popular models with your own data, including Amazon Nova, Llama, Qwen, DeepSeek, and GPT-OSS, with the latest customization techniques such as reinforcement learning and direct preference optimization. In addition, with the AI agent-guided workflow (in preview), you can use natural language to generate synthetic data, analyze data quality, and handle model training and evaluation—all entirely serverless. Join us to learn how you can accelerate your model customization journey.

### Building an AI-powered waste classification using Amazon Nova & IoT
video: https://www.youtube.com/watch?v=2n8c80jy90w
Code: AIM256
AWS Chile revolutionized waste management by developing an intelligent classification system using Amazon Nova, IoT, and serverless architecture. This revolutionary solution processes waste items in under 3 seconds with 95% accuracy, while keeping implementation costs below $300 USD and operational costs under $3 per 1,000 images. Explore the technical architecture integrating edge computing, computer vision, and AI to create a real-time classification system that improved recycling efficiency by 52%, preventing 644.7 kg of CO2 emissions in six months. Learn to implement this cost-effective solution in your organization using AWS, and understand key challenges and lessons learned from this sustainability initiative.

### AWS re:Invent 2025 -Develop AI Agents faster with Amazon SageMaker Studio & Bedrock AgentCore-AIM388
video: https://www.youtube.com/watch?v=UL_7a2GEu10
Perfect for both newcomers and experienced practitioners looking to accelerate their AI agent development journey, this sessions will teach you to build and deploy AI agents using Amazon SageMaker Studio and Amazon Bedrock AgentCore. In this breakout session, you'll learn how to integrate enterprise data, train custom models, and deploy production-ready agents. We'll demonstrate how to streamline the entire machine learning lifecycle, from data preparation to deployment.

### Customize & scale foundation models using Amazon SageMaker AI
video: https://www.youtube.com/watch?v=_38nkfU9obE
Code: AIM363
Foundation models are able to solve a wide array of tasks, however to solve most tasks effectively, these models require some form of customization. In this session, you’ll learn about how you can get started with advanced customization of foundation models using SageMaker AI, while optimizing cost and performance. You’ll learn how you can use SageMaker AI for advanced techniques such as parameter-efficient fine-tuning, direct preference optimization, and reinforcement fine-tuning, for both proprietary as well as publicly available foundation models. You’ll walk away understanding how to use SageMaker AI to get the most value from your AI investments.

### Delighting Slack users safely and quickly with Amazon Nova and Bedrock
video: https://www.youtube.com/watch?v=6vBNKmSc614
Code: AIM384
Serving millions of users daily while adhering to strict compliance and reliability requirements makes delivery of high-scale AI services even more challenging. In this session, you'll discover how Slack integrated generative AI features to help users find and read information faster, exploring the architectural decisions they made to meet increasing demands while continuing to develop rich functions that help users save time daily. Learn how model flexibility on Amazon Bedrock and the accelerated performance of Amazon Nova at a low cost helped Slack grow exponentially in two years while maintaining security and reliability.

### Scale AI agents with custom models using Amazon SageMaker AI & SGLang
video: https://www.youtube.com/watch?v=E5KMq9ETIG0
Code: AIM387
Are you looking to customize foundation models and deploy AI agents at scale? Learn how to leverage Amazon SageMaker AI to build performant agentic workflows with customized open-weight models. This session covers the end-to-end journey: use Amazon SageMaker AI for model customization, track experiments with managed MLflow, establish governance with Amazon SageMaker AI Model Registry, and deploy optimized models using SGLang on Amazon SageMaker AI Inference for low-latency agent applications. Discover how to create repeatable, auditable workflows with Amazon SageMaker AI Pipelines while maintaining comprehensive observability and control for production AI systems. Includes a live demonstration of customizing and deploying an open-weight model, plus insights from SGLang's team on inference for agents.

### Integrate any agent framework with Amazon Bedrock AgentCore
video: https://www.youtube.com/watch?v=YmXszEVI-x8
Code: AIM396
Bring existing agents to AWS with Amazon Bedrock AgentCore. Whether you've built custom agents or use frameworks like LangChain, LangGraph, CrewAI, or LlamaIndex, this session shows how to run them on secure, scalable AWS infrastructure without rewriting your logic. Discover how AgentCore's API-based orchestration integrates external agent frameworks and services, centralizing tooling, observability, memory, and security. Learn how Cohere Health successfully integrated their healthcare workflow agents with AgentCore to enable secure, scalable processing of healthcare prior authorization decisions, leveraging AgentCore's services like Runtime and Memory to meet strict healthcare compliance requirements while maintaining the flexibility to use their chosen frameworks.

### Break through AI performance and cost barriers with AWS Trainium
video: https://www.youtube.com/watch?v=5SgZ3zRJFAY
Code: AIM201
Generative AI deployments face challenges with high computing costs and complex scaling requirements. AWS Trainium2 and Inferentia2 chips deliver compelling price-performance for both training and inference workloads. In this session, discover innovations that enable efficient scaling of advanced AI workloads, from training and serving MoE models to deploying agentic systems with reasoning capabilities. Learn how customers are achieving exceptional performance while significantly reducing costs.

### Master AI model development with Amazon SageMaker AI
video: https://www.youtube.com/watch?v=p93UlZiJ2ek
Code: AIM272
Unlock the full potential of AI model customization with Amazon SageMaker AI. This session explores SageMaker AI's comprehensive model development tools, highlighting how it caters to any use case - from hands-on compute control to fully managed solutions. Dive into key features like Amazon Nova customization, end to end development with HyperPod, and flexible development environments. Listen to our customers share their journey, demonstrating how SageMaker AI accelerates AI innovation while optimizing resource utilization.

### Sustainable computing for climate solutions
video: https://www.youtube.com/watch?v=5brezteoiks
Code: AIM417
High Performance Computing (HPC) is crucial for solving complex environmental challenges such as air pollution and extreme weather forecasting, yet HPC workloads are traditionally computationally intensive. This session explores patterns and key AWS services like AWS Batch, ParallelCluster, EC2 Spot Instances, Graviton processors, FSx for Lustre, and Cloudwatch that help optimize the balance between computational performance and environmental sustainability. Attendees will explore a real-world example of how researchers from University of Oxford are using sustainable HPC solutions for community air quality improvement through large-scale geospatial data processing and machine learning.

### Using AI to improve humanitarian workload resilience
video: https://www.youtube.com/watch?v=l0m5d5DF6zk
Code: AIM336
Almost everyone has experienced a bad IT day, when systems fail in unpredictable ways. For organizations operating in a humanitarian crisis, contextual continuity is mission critical. In this code talk, we'll explore how generative AI can help build more resilient humanitarian systems. Drawing from Werner Vogels' wisdom that "everything fails, all the time, so plan for failure and nothing will fail", we'll demonstrate practical techniques for identifying and mitigating potential system failures. Through live coding, attendees will learn to leverage AI to anticipate and address vulnerabilities, ensuring more robust and reliable humanitarian technology.

### Mastering model choice: The 3-step Amazon Bedrock advantage
video: https://www.youtube.com/watch?v=Vu91YwZxskY
Code: AIM391
Unlock the full potential of Amazon Bedrock by learning how to choose the perfect foundation models for your unique use cases. This session reveals a powerful three-step framework used by industry leaders to navigate Amazon Bedrock's expansive model portfolio. Discover how to identify ideal model candidates, conduct rigorous data-driven evaluations, and optimize for production through strategic model combinations and fine-tuning. Also hear from CoinMarketCap, a leading source for real-time cryptocurrency market data, as they share real-world examples and practical evaluation techniques. Learn expert strategies for balancing performance, cost, and latency to make informed decisions that maximize your AI investments.

### How Adobe & Salesforce enable sustainability initiatives with AWS CCFT
video: https://www.youtube.com/watch?v=7xMMAKI1Q1o
Code: AIM332
Learn how your organization can gain deeper environmental insights using AWS's Customer Carbon Footprint Tool, illustrated through success stories from Adobe and Salesforce. You'll see how these companies are advancing their sustainability reporting and uncovering valuable carbon metrics across their cloud operations. This session showcases how to access, understand, and utilize comprehensive environmental data to inform your sustainability decisions. Discover how AWS tools enable organizations to track their progress and measure impact. Experience how enhanced visibility into carbon footprint data can transform your organization's approach to environmental responsibility and drive meaningful change.

### Improve agent quality in production with Bedrock AgentCore Evaluations(AIM3348)
video: https://www.youtube.com/watch?v=Gcje6pRGr1g
Amazon Bedrock AgentCore Evaluations provides developers with a unified way to test and validate AI agent performance. In this session, you’ll learn how to apply pre-built metrics for key dimensions such as task success, response quality, and tool accuracy, or define custom success criteria tailored to your needs. See how Evaluations integrates into CI/CD pipelines to catch regressions early and supports online evaluation in production by sampling and scoring live traces to surface real-world issues. Finally, learn how Evaluations helps teams deploy reliable agents faster, reduce operational risk, and continuously assess an agent’s performance at scale through practical implementation patterns.

### AWS Trn3 UltraServers: Power next-generation enterprise AI performance(AIM3335)
video: https://www.youtube.com/watch?v=c_1FhdXNUSE
Enterprise AI workloads demand infrastructure that can scale efficiently while delivering breakthrough performance. This session introduces Tranium3 UltraServers, the next generation of AI infrastructure built on Trainium3 chips with advanced NeuronSwitch-v1 fabric architecture, and gives a glimpse into how Anthropic is optimizing Claude models on Trainium. Discover how this purpose-built infrastructure accelerates the most demanding enterprise applications, from large-scale reasoning models to multimodal intelligence and agentic AI workloads. We'll explore the complete silicon-to-server innovation stack, demonstrate significant generation-over-generation performance improvements, and show how organizations can leverage these advances to unlock new levels of AI-driven productivity in real-world deployments.

### Beyond web browsers: HITL and tool integration for Nova Act
video: https://www.youtube.com/watch?v=uOMh88Fz40M
Code: AIM3334
Building on our advancements unveiled at the New York Summit, this session explores the evolution of Nova Act beyond conventional web browsing, human-in-the-loop (HITL) oversight, and standard tool use. We will dive into hybrid approaches, innovative LLM-tool interactions, and API-driven strategies that boost efficiency, reliability, and autonomy in agentic AI systems. Additionally, we'll highlight how supervisors can utilize HITL to approve, refine, and assume control of agent workflows, enabling more robust and flexible AI operations.

### Amazon Nova Forge: Build your own frontier models using Amazon Nova
video: https://www.youtube.com/watch?v=osY67gy-BT4
Code: AIM3325
Nova Forge, a first-of-its-kind service that offers organizations the easiest and most cost-effective way to build their own frontier models using Amazon Nova. As organizations deploy generative AI in production, they need models that embody their proprietary knowledge, understand their workflows, and meet their requirements. Learn about the shortcomings of the options for custom model development available today, and how Nova Forge is democratizing frontier model development. Hear from the Sr. Director of ML Content and Platform and Reddit on how they are leveraging Nova Forge to implement and scale AI across Reddit.

### [NEW LAUNCH] Amazon Nova 2 Omni: A new frontier in multimodal AI
video: https://www.youtube.com/watch?v=-nMiqOgQbHc
Code: AIM3324
Amazon Nova 2 Omni is our most advanced and unified multimodal foundation model designed specifically for enterprise applications. It is the industry’s first reasoning model that processes text, images, video, and speech inputs while natively generating both text and images. Whether you're interested in creative workflows, customer experience, or enterprise productivity, this session will demonstrate how Nova 2 Omni’s unified multimodal architecture can drive innovation in your organization.

### Agents in the enterprise: Best practices with Amazon Bedrock AgentCore(AIM3310)
video: https://www.youtube.com/watch?v=w5XJxCpUADY
As organizations scale AI agent development, robust enterprise architecture patterns become essential. In this advanced session, we'll explore how Amazon Bedrock AgentCore enables teams to build modular systems using their preferred frameworks while sharing tools through MCP gateways. Learn about A2A collaboration, shared memory, identity-based access controls, and integrated observability. Discover practical strategies for secure runtime deployment, standardized tool integration, evaluation frameworks, and end-to-end monitoring. Leave with actionable insights to build secure, scalable agent infrastructures that balance centralized governance with team autonomy.

### Balance cost, performance & reliability for AI at enterprise scale
video: https://www.youtube.com/watch?v=Lwvv8Q33eeE
Code: AIM3304
Deploying generative AI at enterprise scale requires balancing performance, cost, and reliability across diverse business purposes and use cases. Amazon Bedrock offers a complete portfolio of inference options, with on-demand cross-region inference for elastic scaling, on-demand service tiers for balancing performance and cost, including optimization options like prompt caching for improving latency while significantly reducing cost, and batch inference for cost-effective bulk processing. This interactive session covers the tools and approaches needed to architect hybrid inference strategies that enable enterprises to maximize price-performance ratios as AI workloads scale.

### Using Strands Agents to build autonomous, self-improving AI agents
video: https://www.youtube.com/watch?v=RQfW7eQsXqk
Code: AIM426
Explore the cutting edge of AI with Strands Agents—autonomous systems that evolve and learn continuously. We'll demonstrate advanced agents that can identify knowledge gaps, self-modify reasoning strategies, and dynamically build tools. These systems learn from interactions, improving decision-making without human intervention while communicating through multiple protocols and real-time, bi-directional streaming. Using Strands' model-driven approach, agents operate independently for extended periods, continuously enhancing effectiveness. Through real-world examples, see how self-improving agents have transformed business processes by adapting to changing requirements automatically. Join us to challenge conventional thinking about agent limitations and reshape your approach to building truly autonomous AI systems.

### Accelerate AI workloads with UltraServers on Amazon SageMaker HyperPod
video: https://www.youtube.com/watch?v=4LR7wkddw1o
Code: AIM362
Amazon SageMaker HyperPod streamlines compute and workload scheduling and management, allowing you to have access to compute resources faster and optimize spend more intelligently. In this session, we will demonstrate how, in a few quick steps, you can specify your preferred UltraServer instance type, desired amount, duration of your workload, and preferred start date and then watch HyperPod provision the infrastructure and run the workloads automatically. Learn to maximize compute resource utilization with HyperPod, and how HyperPod provides advance resiliency and maximizes performance with topology aware scheduling and comprehensive, multi-layered recovery for UltraServers.

### Build AI your way with Amazon Nova customization
video: https://www.youtube.com/watch?v=T8T8QPiJgnw
Code: AIM382
AI delivers the most value when it deeply understands your business. Whether you're enhancing the customer experience of your AI applications, or building agents that handle diverse tasks - Amazon Nova gives you tools to adapt the model to your specific needs. Learn how to combine the power of your organization's data for aligning model responses to your preferred tone and behavior, or training it on your unique workflows and business knowledge. Hear from Terra Security how they incorporated proprietary security data with built-in guardrails, dynamic refusal capabilities, and model retraining to ensure ongoing effectiveness in security operations.

### Customize models for agentic AI at scale with SageMaker AI and Bedrock
video: https://www.youtube.com/watch?v=OwcwLZPJ43s
Code: AIM381
Amazon SageMaker AI provides purpose-built capabilities that create a reliable path to production for customized AI models that power your agentic AI applications. With SageMaker AI and Bedrock AgentCore, standardize and automate processes to move AI models and agents from prototype to production with reliability, observability, and governance at scale. Learn how to leverage ModelOps tools like SageMaker Pipelines to orchestrate workflows for model deployment, manage MLflow to track experiments across prompt strategies and agent configurations, and use Model Registry to enable compliant versioning. Discover practical patterns for bringing customized AI models and agents into production—quickly and responsibly.

### Building scalable applications with text and multimodal understanding
video: https://www.youtube.com/watch?v=ZHF0oNwNhig
Code: AIM375
Discover how Amazon Nova models bring text and multimodal understanding to your applications. Learn how Nova interprets across modalities to deliver responses for diverse use cases, from automating content analysis to enhancing search and discovery—leading to deeper insights and delightful customer experiences.

### Create hyper-personalized voice interactions with Amazon Nova Sonic
video: https://www.youtube.com/watch?v=o92D2x2Zfw8
Code: AIM374
We've all experienced it—that moment when an AI assistant creates more problems than it solves because of its robotic responses and lack of contextual awareness. It operates in a vacuum, making customer experiences less than delightful. In this session, you will learn how to create meaningful and hyper-personalized customer experiences with Amazon Nova Sonic and design patterns to enable new use cases. You will discover how Amazon Nova Sonic's tool use and function calling capabilities enable integration with external APIs and internal and external data sources to provide context that makes for delightful voice-based customer interactions.

### Accelerating AI innovation with NVIDIA GPUs on AWS
video: https://www.youtube.com/watch?v=xDgGBSyZG3g
Code: AIM251
Discover AWS's cutting-edge NVIDIA GPU-powered instances, including the P6 family of instances powered by NVIDIA Blackwell GPUs. Explore how these computing solutions enable training and deployment of trillion-parameter models, support extra-large context windows, and deliver real-time performance for high-concurrency applications. Learn about AWS's innovations in instance security, reliability at scale, and infrastructure efficiency. Hear directly from customers about their experience running GPU-intensive workloads on AWS. Join us to understand how AWS's accelerated computing solutions can drive your AI initiatives forward.

### Build agentic workflows on AWS with third-party agents and tools
video: https://www.youtube.com/watch?v=kfgt1uJE-E4
Code: AIM3311
Discover how to architect and enhance AI development workflows on AWS with powerful third-party agents and tools from AWS Marketplace using Amazon Bedrock AgentCore Gateway and Runtime. This session walks through real-world use cases for third-party agents and how to efficiently source and deploy AI development tools the moment you need them. Through architecture diagrams and live demonstrations, we'll explore how to import tools via Gateway, establish connections with your IDE and MCP client, and deploy tools in AgentCore Runtime. Learn architectural best practices and see implementation patterns that showcase the power of integrating third-party products into your AWS workflows.

### Build autonomous code improvement agents with Amazon Nova 2 Lite
video: https://www.youtube.com/watch?v=_akY6uISm4o
Code: AIM429
Dive deep into the reasoning capabilities of Amazon Nova 2 Lite to create intelligent agents that understand and improve your codebase autonomously. Watch live coding to learn practical implementation patterns, architectural considerations for long-horizon agentic workflows, and how to transform manual code maintenance into intelligent, automated engineering solutions.

### How customers build AI at scale with AWS AI infrastructure
video: https://www.youtube.com/watch?v=_RAFKrdTHQQ
Code: AIM252
Join industry leaders as they share their experiences scaling AI initiatives using AWS AI infrastructures. AWS customers will present their journeys demonstrating how they optimized their AI workloads across training and inference for maximum performance and cost efficiency. Discover real-world architectures, implementation strategies, and lessons learned from organizations deploying large language models, reasoning systems, and multimodal applications at scale. Learn practical approaches to selecting and leveraging the right AI infrastructure for your AI workloads while managing costs effectively.

### Building autonomous AI at scale with Amazon Bedrock
video: https://www.youtube.com/watch?v=cPru70ADRg8
Code: AIM390
Building autonomous AI at scale with Amazon Bedrock 2025 marks the breakthrough year for autonomous AI systems, from vibe coding to specialized assistants and super agents disrupting multi-billion dollar industries. Amazon Bedrock empowers disruptive startups to rapidly prototype autonomous applications and agents, seamlessly scaling from proof-of-concept to production systems serving millions of users. We'll tackle top scaling challenges, share best practices, and hear from Genspark, a cutting-edge super agent startup, showcasing their complete journey—from rapid MVP development to handling production traffic at scale. Discover specific Bedrock capabilities and support programs that optimize performance, reduce cost, achieve global scalability, and enable your vision without enterprise-level infrastructure investments.

### Keep Your Agents Out of Trouble with Amazon Bedrock AgentCore
video: https://www.youtube.com/watch?v=ymwpOYMg1ng
Code: AIM3330
As AI agents take on complex real-world tasks, ensuring they act safely and responsibly is critical. In this session, learn how Amazon Bedrock AgentCore helps you build trustworthy agents through fine-grained policy enforcement, identity-aware authorization, and runtime isolation. See how these capabilities work together to prevent unauthorized actions, protect sensitive data, and secure agent-to-tool interactions—all with millisecond-latency policy controls and built-in observability. Walk away with practical patterns to make safety, governance, and compliance a native part of your agent architecture—so your agents consistently do the right thing, the right way.

### Performance engineering on Neuron: How to optimize your LLM with NKI
video: https://www.youtube.com/watch?v=e09mW8e8G-s
Code: AIM414
Trying to eek out every ounce of performance of your LLM? Trying to speed up inference or understand what is going on inside a language model? In this session, you will learn how to profile a model on AWS purpose built accelerators and build a custom kernel to achieve better performance.

### AWS re:Invent }} - From idea to impact: Harness AI agents and tools in AWS Marketplace (AIM3318)
video: https://www.youtube.com/watch?v=guoI9nKexMA
In this lightning talk we show practical approaches for integrating AI agents and tools into your existing workflows, helping you boost productivity and innovation. We review real-world examples from engineering, marketing, and other key business functions. You'll gain insights into how you can find and leverage ready-to-use third-party tools and agents to accelerate and streamline your AI initiatives.

### Build useful, reliable agents with Amazon Nova
video: https://www.youtube.com/watch?v=SF-fxd9fzpo
Code: AIM372
Enterprise applications are evolving beyond simple chat assistants to intelligent agentic systems that can reason, plan, and execute complex workflows. In this session, you'll learn about the core model capabilities needed to build production-ready agents. We'll cover specialized use cases, including browser-forward agents and multi-agent systems, sharing frameworks for model selection and how to apply them to your use case. You'll hear how we've enhanced Amazon Nova models to excel at agentic tasks and see real examples of early customers building scalable, reliable agent workflows that accelerate business outcomes.

### Optimizing generative AI workloads for sustainability and cost
video: https://www.youtube.com/watch?v=9SV_rIFrFh8
Code: AIM253
Learn how to build efficient generative AI solutions using AWS services like SageMaker and Bedrock. We'll explore practical optimization techniques including quantization and pruning, along with cost-saving infrastructure features such as spot instances and intelligent storage tiering. Discover how to leverage AWS's native capabilities to create high-performance AI solutions that are both environmentally conscious and budget-friendly.

### Advanced agentic RAG Systems: Deep dive with Amazon Bedrock
video: https://www.youtube.com/watch?v=bu2cD1pCFTs
Code: AIM425
Learn to build a production-grade agentic RAG system using Amazon Bedrock Knowledge Bases, Strands, and AgentCore in this expert-level code talk. Through live coding and detailed walkthroughs, learn how to build an intelligent event assistant agent that integrates knowledge retrieval, long-term memory, and user authentication. This hands-on session covers the complete journey from knowledge base setup through agent creation, memory integration (short-term and long-term), runtime deployment, and identity management. Prerequisites: strong experience with Python and familiarity with RAG concepts.

### End-to-end foundation model lifecycle on AWS Trainium
video: https://www.youtube.com/watch?v=M5ClIj4wamg
Code: AIM351
Dive into the journey of a foundation model on AWS Trainium, from distributed training to fine-tuning and deployment. This talk showcases how to optimize each of these stages using Neuron SDK. We'll demonstrate the use of the Neuron Profiler to pinpoint bottlenecks and guide you through writing and integrating Neuron Kernel Interface (NKI) kernels to achieve peak performance. Explore real-world examples of how organizations are leveraging these techniques to accelerate their AI workloads and reduce costs.

### AI agents for cloud ops: Automating infrastructure management
video: https://www.youtube.com/watch?v=JRu2GqRe9sg
Code: AIM340
Security teams face alert overload and compliance complexity. This code talk shows how to build AI-driven automation that transforms security operations. Through live coding demonstrations, we'll develop intelligent agents that process security events, analyze threats, and orchestrate automated responses. You'll learn to implement real-time detection systems, incident management workflows, and smart remediation patterns. Walk away with reusable code and architectural approaches for creating autonomous security systems that reduce noise and accelerate response times.

### Architecting for sustainable IT at scale
video: https://www.youtube.com/watch?v=kqU-NAN-dmo
Code: AIM255
Explore how organizations can build and scale applications on AWS with sustainability in mind. This session covers architectural principles for carbon-efficient cloud workloads, including right-sizing resources, leveraging AWS Graviton-based instances, and adopting managed services. Learn how to measure and optimize the sustainability of your workloads using the AWS Customer Carbon Footprint Tool and CloudWatch.

### Nova 2: Enterprise intelligence optimized for the real world
video: https://www.youtube.com/watch?v=6T7HkQ5OsKg
Code: AIM3342
Introducing Amazon Nova 2 Lite and Nova 2 Pro with powerful any-to-text capabilities. This session explores how Nova 2 processes multiple input modalities—text, image, video, audio, and speech—to generate intelligent text responses optimized for real-world applications. We will dive into practical implementations of Nova 2 tool-calling features, browser automation, and seamless integration with development platforms. Whether you're building enterprise applications, handling complex document processing, or developing customer service solutions, this session will show you how to harness Nova 2's any-to-text capabilities for your specific use cases.

### From principles to practice: Scaling AI responsibly with Indeed
video: https://www.youtube.com/watch?v=7nY-BifCorI
Code: AIM3323
Building trusted AI applications involves balancing innovation speed with risk management across an increasingly complex set of responsible AI dimensions, including privacy, security, robustness, fairness, safety, transparency, and explainability. Join this session to learn about the AWS Responsible AI Best Practices Framework and discover how Indeed built an intelligent risk management platform that embeds responsible AI across the AI lifecycle, enabling rapid product development while protecting millions of job seekers. Walk away with actionable strategies for implementing responsible AI practices in your own applications.

### Slack securely powers internal AI dev tools with Bedrock and Strands
video: https://www.youtube.com/watch?v=Zl4dRW31AoE
Code: AIM3309
Slack achieved 99% AI adoption by moving from experimentation to production-scale developer tools on Amazon Bedrock. Discover their journey deploying Claude Code and Cursor for accelerated development workflows, then building multi-agent systems with Strands Agents to automate escalation resolution at scale. Learn how Bedrock's Knowledge Bases and Guardrails enabled secure, governed AI deployment while custom MCP servers integrated internal tooling. Slack's approach combines developer acceleration with production agentic workflows, delivering measurable impact across PR throughput, code quality, and support automation. Walk away with practical patterns for scaling AI adoption in enterprise engineering organizations.

### Bridging from POC to production: An intro to Amazon Bedrock AgentCore
video: https://www.youtube.com/watch?v=oDjESsByBmM
Code: AIM2204
Going from a pilot to a secure, scalable, and reliable agent system requires more than great prompts. In session, we'll show how Amazon Bedrock AgentCore helps teams move from proof-of-concept to production using enterprise-grade services, including Runtime, Gateway, Identity, Memory, Observability, Code Interpreter, and Browser. Learn how these services simplify development, reduce operational burden, and improve time-to-value. You'll get best practices from the technical team at Ericsson, and we'll cover foundational capabilities like enterprise readiness, tool integration, and performance at scale, providing a blueprint for success no matter where you are in your journey.

### Architecting scalable and secure agentic AI with Bedrock AgentCore
video: https://www.youtube.com/watch?v=wqmeZOT6mmc
Code: AIM431
Go deep into how AgentCore works under the hood. This technical deep-dive session breaks down the ReAct loop—how agents iteratively reason, plan, and perform tool calls to accomplish complex goals. Learn how context management, memory, and data grounding shape each reasoning step and response. Explore how AgentCore operationalizes this loop with modular services: Runtime for scalable execution, Gateway for dynamic tool and data access, Policy for deterministic controls, Observability for monitoring agent behavior, and Evaluations for continuous quality improvements. Understand how AgentCore’s architecture enables reliable, secure, and production-ready deployment of autonomous, data-driven AI agents.

### Scaling foundation model inference on Amazon SageMaker AI
video: https://www.youtube.com/watch?v=nHaLbyLPK7s
Code: AIM424
Learn how to optimize and deploy popular open-source models like Qwen3, GPT-OSS, and Llama4 using advanced inference engines such as vLLM on SageMaker. We'll explore key features including bidirectional streaming for audio and text applications, and share proven optimization techniques for inferencing. Through live demos, learn to boost performance with KV caching, intelligent routing, and autoscaling to maintain stability under varying loads. We'll demonstrate solutions for building Agentic workflows with SageMaker AI, LangChain, and Amazon Bedrock AgentCore integration and share best practices helping you confidently move from prototype to trusted AI experiences that delight users.

### Sustainable and cost-efficient generative AI with agentic workflows
video: https://www.youtube.com/watch?v=tFiDkSG2ess
Code: AIM333
Building sustainable, cost-effective generative AI on AWS requires integrating agentic AI, efficient architecture, and cloud-native optimization. Agentic systems using Amazon Bedrock AgentCore employ contextual memory, asynchronous execution, and on-demand tool invocation to minimize compute waste. MCP enables secure connections between AI agents, AWS services, and custom tools. Efficiency increases through AWS's Trainium and Inferentia2 silicon (50% better performance per watt), Amazon SageMaker for scalable development, and optimization techniques like quantization and speculative decoding. Auto-scaling, batch processing, and spot instances prevent over-provisioning. Combined with CloudWatch and Cost Explorer monitoring, this approach delivers high-performance, low-carbon generative AI solutions.

### Accelerating sustainability compliance with AI-powered document review
video: https://www.youtube.com/watch?v=7WmXIPzWu8g
Code: AIM237
Sustainability regulations require extensive documentation reviews, creating bottlenecks in compliance workflows. RAPID (Review & Assessment Powered by Intelligent Documentation) transforms this process using AI with a human-in-the-loop approach. This solution dramatically accelerates certification and regulatory compliance document reviews - processes traditionally requiring significant expert review hours. RAPID structures complex regulatory checklists, applies AI to identify compliance issues, and maintains human oversight for critical decisions. The solution's serverless architecture enables organizations to start small and scale efficiently, reducing review time while improving assessment quality. Learn how RAPID helps organizations overcome administrative barriers and focus resources on implementing sustainable practices rather than paperwork.

### Scale agent tools with Amazon Bedrock AgentCore Gateway
video: https://www.youtube.com/watch?v=DlIHB8i6uyE
Code: AIM3313
Unlock AI agent potential with this advanced session on scaling tools using Amazon Bedrock AgentCore Gateway. Learn to build and manage secure, production-ready agent tool environments. We'll cover multi-tenant architecture, deployment strategies, and integration patterns for agentic tools. Explore zero-code MCP tool creation with intelligent tool discovery. Gain insights on security controls, monitoring, and performance optimization for enterprise-scale agent tool ecosystems.

### Train high-performing AI models at scale on AWS
video: https://www.youtube.com/watch?v=H0USzIVQr0U
Code: AIM365
Training large AI models requires significant compute resources and can be time and cost intensive. In this session, learn to optimize and accelerate your model training workloads using AWS's purpose-built infrastructure and tools. We'll dive deep into leveraging services like Amazon SageMaker HyperPod for distributed training at scale and SageMaker fully managed training jobs for cost-effective ML acceleration. You'll learn to scale training across clusters using techniques like data and model parallelism, automated model tuning, and efficient checkpoint management. Through real customer examples, see how to reduce training time by up to 40%, optimize costs, and build high-performance training pipelines.

### Streamline AI model development lifecycle with Amazon SageMaker AI
video: https://www.youtube.com/watch?v=9bx09qdNSAg
Code: AIM364
Learn how Amazon SageMaker AI transforms model development with a unified environment for all your AI workloads - from interactive model development on IDEs to maximizing task and compute resource utilization across training and inference workloads. We'll demonstrate how to use SageMaker Studio as the familiar IDE to develop, submit, and monitor ML jobs, while leveraging the scalability and resiliency of HyperPod environment for computationally intensive tasks like training and deploying large foundation models. You will also learn how HyperPod task governance capability can help you automatically allocate compute resources based on task prioritization end-to-end through the model development lifecycle.

### Data protection strategies for AI data foundation
video: https://www.youtube.com/watch?v=hnHKG8Fo-0A
Code: AIM339
Build robust security frameworks for AI implementations through hands-on coding. We'll implement data protection patterns, secure prompt handling, and PII detection. Code along as we create privacy-preserving pipelines in SageMaker, configure IAM policies for model access control, and automate compliance checks with AWS Config. Develop defenses against prompt injection attacks, implement differential privacy techniques, and build CloudTrail audit trails. Leave with production-ready code templates for governance guardrails and technical safeguards that protect sensitive data throughout the AI lifecycle while enabling innovation and maintaining trust in your AI applications.

### Concept to campaign: Marketing agents on Amazon Bedrock AgentCore
video: https://www.youtube.com/watch?v=vdTpX5-x7vc
Code: AIM395
Marketing teams require AI agents capable of orchestrating complex campaigns with enterprise controls. This session explores Epsilon's production-ready multi-agent system built with Amazon Bedrock AgentCore for intelligent marketing campaigns. Learn to implement secure agent collaboration using AgentCore Runtime for parallel execution, Gateway for controlled data access, and Identity for granular permissions. We'll cover architectural patterns for asynchronous workflows, demonstrate personalized content generation with brand consistency, and explore real-time campaign monitoring through AgentCore Observability. You'll gain proven patterns for building autonomous marketing agents that execute multistep workflows, scale to thousands of concurrent campaigns, and maintain complete auditability.

### Unified knowledge access: Bridging data with generative AI agents
video: https://www.youtube.com/watch?v=vcawqy0eSe8
Code: AIM338
As organizations mature their generative AI strategy, more complex use cases emerge. Originally focused on unstructured data, organizations now require structured data as a source of knowledge for AI applications. This session will showcase a method for storing and accessing structured and unstructured data in tandem through an AI agent. Learn how to put text data into a vector store and create a text-to-SQL system with advanced knowledge bases, then efficiently direct user questions using AI agents for a smooth user experience. This approach demonstrates how to leverage both structured and unstructured data sources to enhance the capabilities of generative AI systems in enterprise environments.

### Build, fine-tune & deploy AI models with SageMaker HyperPod CLI & SDK
video: https://www.youtube.com/watch?v=6hrqologUZE
Code: AIM371
Amazon SageMaker HyperPod helps build, train and deploy AI models at scale. You can spin-up preferred IDE on HyperPod to develop their models and run experiments, then scale to thousands of accelerators to run distributed training and finally deploy models for real-time or batch inference. With HyperPod task governance capabilities, you can optimize the utilization of the cluster resources. In this talk, we will show how interaction with HyperPod clusters is simplified via the SageMaker HyperPod CLI and SDK, which streamlined end-to-end model development, from training, fine-tuning to deployment. We'll show HyperPod CLI/SDK capabilities with live coding and troubleshooting.

### Build a well-architected foundation for scaling generative AI and agentic apps
video: https://www.youtube.com/watch?v=0sfKGUZ6kcg
You've seen the potential of agentic AI through proof-of-concepts, and you're ready to build a foundation that can support all AI applications across your organization. Enter the complexities: model access and management, tool discovery, memory and state handling, observability, plus deployment and operations at scale! In this session we'll demonstrate how to build a well-architected foundation that seamlessly integrates model access, orchestration workflows, agents, tools and domain-specific data pipelines while maintaining enterprise-grade observability and governance controls. We'll examine components of a production-ready generative AI and agentic system and dive deep into the architectural patterns that separates successful deployments from failed experiments.

### Build Enterprise AI Apps Faster: Amazon Bedrock's Multimodal Solutions -AIM3341
video: https://www.youtube.com/watch?v=SrB-LIAIx5I
Enterprise developers face challenges processing diverse unstructured content across multiple formats, often requiring complex integration of various AI services. Learn how Amazon Bedrock Data Automation simplifies AI application development by unifying workflows for documents, audio, images, and video into a single service. Through Air's success story discover how Bedrock Data Automation helps streamline content processing, optimizes price-performance, and enables customized insights generation. See how teams can accelerate their journey from experimentation to production while maintaining flexibility to use existing AI services where needed.

### Make agents remember with Amazon Bedrock AgentCore Memory
video: https://www.youtube.com/watch?v=Sh0Ro00_rpA
Code: AIM331
Intelligent agents with memory capabilities can deliver smarter, more personalized interactions—but implementing memory in production is no easy task. In this session, we’ll cover how to build context-aware agents using Amazon Bedrock AgentCore Memory. Learn to manage short-term and long-term memory securely, structure agent interactions around user history, and scale memory. Hear from Experian on how they are reimagining conversational memory architecture across their AI ecosystem. Learn about their framework for hierarchical context and how the availability of AgentCore Memory is shaping their direction toward a simpler approach for future AI-driven products and services.

### Agentic AI for member-owned financials: Systems that serve
video: https://www.youtube.com/watch?v=LMvuaMvjBV4
Code: AIM337
Credit unions and insurance organizations can leverage AI agents for automating complex workflows. In this code talk we’ll demonstrate going from concept to production with spec-driven development. We’ll work backwards from your business processes such as lending automation, claims processing, and fraud detection to turn prompts into detailed specifications, code, documents, and tests. Using prompts as code, we'll build production-ready agents using Strands Agents SDK and AWS services. Attendees will leave equipped with implementation tools, sample code, and best practices for building and deploying agentic AI solutions that transform credit union and insurance operations while ensuring explainable, compliant AI decision-making.

## Security & Identity

### IAM Access Analyzer Deep Dive: From Configuration to Remediation
video: https://www.youtube.com/watch?v=IJVe5GxEo44
Code: SEC340
Dive deep into IAM Access Analyzer in this interactive code talk focused on enhancing your AWS security posture. Watch and code along as we explore the automated reasoning powers of the three key analyzers: Unused Access, External Access, and Internal Access. Through live coding demonstrations, you'll learn how to configure each analyzer and interpret their findings. We'll guide you through actionable recommendations and specific remediation steps for common issues identified by these tools, showing the actual code implementation. By the end of this code talk, you'll be equipped with the knowledge to effectively implement IAM Access Analyzer in your own environment, enabling you to proactively identify and address potential security risks, optimize access management, and maintain a robust security stance in your AWS infrastructure.

### Threat-Modeling-As-Code - Transforming Your Threat Statements into Attack Trees
video: https://www.youtube.com/watch?v=F5GU_d6Gfuc
Threat modeling adoption is growing, but teams hit a wall converting 'what can go wrong' into realistic threats with actionable defense strategies. The challenge? Insufficient time and knowledge. In this code talk, we'll demonstrate how ThreatForest, our Threat-Model-as-Code solution, solves this problem. We'll step through setting up automated workflows that take application context, architecture diagrams, and threat statements as inputs, then convert them into attack trees and attack steps with associated mitigation controls using AWS Threat Technique Catalog and other threat intelligence data. You'll leave with a practical framework and automation templates for making threat modeling a seamless part of your development process.

### From Code to Policies: Accelerate Development w/ IAM Policy Autopilot
video: https://www.youtube.com/watch?v=vgA_sq99Kas
Code: SEC351
Are you tired of spending hours debugging IAM permissions instead of building features? In this session, learn how IAM Policy Autopilot helps you get started quickly with creating IAM policies that you can refine as your application evolves. We'll demonstrate how this open source MCP server integrates with AI coding assistants to analyze your application code and generate valid identity-based policies in real-time. Through live demos, you'll see how IAM Policy Autopilot provides functional policies that work from day one. Whether you're building serverless functions, containerized applications, or using AI coding assistants, you'll leave with hands-on experience using IAM Policy Autopilot to accelerate your development workflow.

### Automating IAM policy validation and analysis using GitHub Actions
video: https://www.youtube.com/watch?v=77jWcqzlDNM
Code: SEC341
In this code talk, we'll demonstrate how to automate the validation and analysis of AWS IAM policies using GitHub Actions and IAM Access Analyzer. Through live coding examples, you'll see how policy validation and analysis, powered by automated reasoning, can minimise deployment of unwanted IAM policies. While security teams oversee organizational security posture, developers create applications needing permissions. Watch as we code the solution for enabling developer speed with security through delegated IAM policy authoring. Through interactive demonstrations, you'll learn how cfn-policy-validator and GitHub Actions can automatically validate and analyze IAM policies to uphold security when permitting developers policy authoring abilities. Follow along with the code as we show you how to enable developer speed without compromising security posture.

### Programmatically access AWS with your console credentials
video: https://www.youtube.com/watch?v=BI9kWS-UxR0
Code: SEC354
Join us to learn about new capabilities that will enable you to use AWS services programmatically with your existing console credentials. You'll discover how to lower operational overhead while maintaining existing security practices through automatic management of temporary session-based credentials that fully enforce your organization's security controls. We will show how seamless integration across development tools enhances productivity by enabling fluid movement between CLI, SDKs, and local developer tools without learning different authentication processes. You will leave this session ready to implement a more streamlined, secure, and productive development workflow

### Innovation in Identity Security: how we protect the cloud & help you do it too
video: https://www.youtube.com/watch?v=qi1OStAJ3xk
Learn how AWS approaches identity as the foundation of cloud security, both for protecting AWS and enabling customer security. This session explores how AWS strengthens identity across the stack through secure-by-default design, core security mechanisms, API testing and formal verification. You'll discover innovations in access management and identity security that help organizations operate securely at scale. Capital One will present on how they have implemented AWS identity services and data perimeter controls. Walk away with practical identity security approaches for your organization.

### Infrastructure protection at scale with AWS Security, ft. Block, Inc.
video: https://www.youtube.com/watch?v=ostAAfLqts8
Code: SEC224
Learn best practices from AWS and Block's Network Security team on how to architect a robust network security strategy using AWS Network Firewall, AWS WAF and other security services to protect large-scale infrastructure. This session explores real implementation patterns to protect egress and ingress, covers architectural decisions, and lessons learned while building advanced security controls.

### Securing agent access with Amazon Bedrock AgentCore Identity
video: https://www.youtube.com/watch?v=26gnzQkep2w
Code: SEC313
Learn how to implement robust access controls for AI agents in modern applications using AWS services. This session covers essential patterns for AI agent authentication and authorization using Amazon Bedrock AgentCore Identity. We'll demonstrate practical architectures that help ensure AI agents operate securely within defined boundaries while maintaining full visibility across your AWS environment.

### Streamlining Active Directory Migration with AWS Hybrid Managed AD
video: https://www.youtube.com/watch?v=B5hyJUhZUGQ
Code: SEC232
As organizations modernize infrastructure, maintaining existing identity systems while moving to cloud creates significant operational challenges. Join this focused talk with Deloitte on how they approached migration of AD-dependent workloads to the cloud and how they simplify and accelerate migrations using Hybrid Managed AD. We'll examine technical solutions for common roadblocks including trust relationships, reconfiguring access control, and maintaining security controls spanning multi-cloud environments. Learn practical strategies for implementing Hybrid Active Directory without disrupting workflows.

### KMS over the decade: How architecture evolved to earn customer trust-SEC218
video: https://www.youtube.com/watch?v=zW88_RNxNvw
Data privacy and sovereignty requirements continue to drive cloud security innovation. This deep dive session traces AWS Key Management Service (AWS KMS) evolution since inception; from solving fundamental key management challenges to supporting complex regulatory and compliance requirements. Learn about the AWS KMS architecture, operational processes, and technical controls that are in place and how it all comes together to help ensure customer trust. Gain insights into AWS European Sovereign Cloud and how its utilization of partitions and its corporate governance model provide you with stronger security assurance and sovereignty needs.

### AWS re:Invent 2025-Meta's insights on implementing AWS security controls at scale (SEC308)
video: https://www.youtube.com/watch?v=5rTuf6bsYlM
Join Meta's engineering leadership to explore approaches to data security and governance in the cloud. Learn how Meta views data protection and compliance challenges when operating secure environments at scale. We'll dive into how to build data perimeters, preventive, detective, and reactive layers of security controls using AWS and custom built security tooling. You'll discover how to programmatically restrict data access to trusted identities and networks using AWS-native controls. Walk away with practical design patterns, architectural solutions, and strategic insights to implement robust data governance in your own environment.

### Zero-Touch Secret Rotation, now available for your third-party secrets
video: https://www.youtube.com/watch?v=dmkQNfq2Rmg
Code: SEC230
Elevate your security posture with the new managed external secrets feature from AWS Secrets Manager – a zero-touch solution for third-party SaaS secret rotation. With increasing compliance requirements, relying on periodic manual intervention and complex custom Lamda functions for secret rotation is no longer sustainable. Learn how Fannie Mae, a leading US mortgage financing provider, streamlined their operations and enhanced security with this capability. Discover how to achieve scalable and secure-by-design secret management for your entire SaaS ecosystem, and how software vendors can get themself integrated with Secrets Manager.

### From Code to Cloud: Building AppSec Programs with AWS
video: https://www.youtube.com/watch?v=ukqAqMVh9Vs
Code: SEC222
Building application security programs requires the right tools, processes, and expertise. This session provides a practical roadmap for establishing and scaling AppSec programs using AWS services and AI-powered capabilities. Learn how to define security goals and culture, develop threat models, and find vulnerabilities throughout the SDLC with Kiro and Amazon Inspector. Discover practical strategies for shift-left security, continuous vulnerability management, and building sustainable programs that work for organizations of any size.

### Simplify Data Lake Access with IAM Identity Center and trusted identity...
video: https://www.youtube.com/watch?v=Idw6R8EotVo
AWS trusted identity propagation simplifies data access management in large organizations by seamlessly integrating with enterprise identity providers like Okta and Azure AD. It eliminates complex AWS role configurations while providing granular control down to table and column levels across major AWS data tools including Athena, EMR, and Redshift. This centralized solution maintains detailed access logs for compliance and audit purposes, reducing time spent on access management and enhancing data protection. Organizations can maintain clear visibility of data usage patterns—all managed from a single location. The result is a streamlined approach that maintains strong security controls while simplifying administration across AWS services.

### Easy cross-cloud authN : AWS outbound identity federation in action
video: https://www.youtube.com/watch?v=gkMnYCMJmBI
Code: SEC233
Does your AWS workload need to access Azure, Databricks, or other external services? Join us to learn how outbound identity federation can enable you to securely authenticate your AWS workloads with a wide range of cloud providers, SaaS platforms and self-hosted applications.. Through a live demo, we'll show how to federate an AWS identity into a third-party cloud provider, demonstrating how to generate standards-based JSON Web Tokens (JWTs) that can be exchanged for access tokens from external services.

### AWS detection and response innovations that drive security outcomes
video: https://www.youtube.com/watch?v=MANvue0O8nw
Code: SEC323
Discover how the latest AWS detection and response capabilities can help secure your cloud environment more effectively. Learn practical ways to achieve integrated security outcomes through enhanced threat detection, automated vulnerability management, and streamlined response—all at scale. We'll show you how to use AWS security services to protect workloads and data, centralize security monitoring, manage security posture continuously, and unify security data, while leveraging generative AI for security operations. Walk away with actionable insights for integrating AWS detection and response services to strengthen and simplify security across your AWS environment.

### Protecting Your Infrastructure with Amazon Threat Intelligence
video: https://www.youtube.com/watch?v=pbFLIYPsjqY
Code: SEC311
Come see how AWS Security processes 5 billion events per second to transparently protect all AWS customers. Learn how AWS builds and leverages threat intelligence so customers can protect their infrastructure through three key components: MadPot threat disruption system, Amazon Threat Intelligence, and active threat defense architecture. We'll deep dive into our data architectures used to analyze against incoming security data, our threat intelligence capabilities and how they are integrated into AWS security services. Discover how to maximize these intelligence-driven services within your own security operations and improve your cloud security posture.

### Innovations in Infrastructure Protection to strengthen your network
video: https://www.youtube.com/watch?v=qt9kaqiOYbQ
Code: SEC310
In this session, learn about new capabilities in infrastructure protection services like AWS Network Firewall, Amazon Route 53 DNS Firewall, AWS WAF, and AWS Shield, to simplify your application protection, streamline robust egress protections and gain insight into your network. Dive deep into how new visibility investments can give insight into misconfigurations, possible threats, and proactive identification of network configuration issues.

### Last HSM Standing: PayPal POS’s move to AWS Payment Cryptography
video: https://www.youtube.com/watch?v=zlV6IxLI2Pg
Code: SEC215
Join Zettle by Paypal as they reveal how one of Europe's most innovative point-of-sale vendors is using AWS Payment Cryptography to retire their last on-premise hardware. Learn how they successfully migrated real-time transaction volumes in multiple geographies while maintaining PCI PIN & PCI P2PE compliance, increasing resiliency, and reducing infrastructure costs.

### AWS European Sovereign Cloud: From concept to reality
video: https://www.youtube.com/watch?v=L4rNxZJaCuc
Code: SEC201
Join AWS experts Colm and Addy for an in-depth look at the AWS European Sovereign Cloud. Explore this new, independent infrastructure's dedicated architecture, EU-based operations, operational controls coupled with governance and legal framework that powers this cloud. Learn how this cloud solution is built, operated, and secured entirely within Europe.

### AWS Security Hub: Unifying & simplifying security operations at scale
video: https://www.youtube.com/watch?v=mYyBQYIeJzk
Code: SEC228
AWS Security Hub is your unified security solution that helps prioritize and respond to critical security risks at scale. We'll explore how Security Hub correlates security signals across multiple sources and demonstrates enhanced visibility around these signals. Discover our new capabilities that simplify operations, and see how leading organizations like Awesome (SmugMug and Flickr) are using automated correlation, prioritization, and response to streamline their security operations. This session will showcase practical strategies for maximizing Security Hub's capabilities at scale

### Detect and stop malware threats using Amazon GuardDuty
video: https://www.youtube.com/watch?v=E5p_WnP4pw8
Code: SEC350
As environments become more diverse and distributed, detecting and investigating security risks become increasingly complex. Discover how the new security analytics in Amazon OpenSearch Service streamlines security investigations and reduces costs by leveraging Amazon CloudWatch [Unified Data Store] for near-real time security analytics without full log indexing. Through demonstrations, learn how to create custom detection rules, implement correlation analytics, and configure notifications. Discover how to ingest security data from AWS and third-party sources to accelerate security investigations across cloud, on-premises, multicloud and SaaS environments, helping your team respond faster and more effectively to potential risks, enhancing your organization's security posture.

### Lead resilient security teams through psychological safety
video: https://www.youtube.com/watch?v=DOIjRjmTM_Y
Code: SEC219
What makes security teams excel? This lightning talk explores four key psychological safety elements that strengthen security operations. Learn practical ways to help your team feel secure being themselves, learning openly, contributing ideas, and challenging the status quo. Walk away with actionable steps to build trust and improve team performance.

### Level up your AWS Network Firewall rules for maximum protection
video: https://www.youtube.com/watch?v=iyT2TJrZhC8
Code: SEC231
Learn how to harness the full potential of AWS Network Firewall in this focused lightning talk. Explore advanced techniques for custom Suricata rules, discover the power of managed rules, and understand active threat defense implementation. Walk away with actionable insights to strengthen your network security controls.

### Automating Certificate Management with Exportable Public Certificates
video: https://www.youtube.com/watch?v=IMe7SjVwdm8
Code: SEC322
Discover how to automate TLS certificate management using AWS Certificate Manager's exportable public certificates. We'll demonstrate an end-to-end automation framework utilizing AWS services like EventBridge, Lambda, Step Functions, and Systems Manager for certificate issuance, export, distribution, and renewal across diverse environments. Learn to implement automated deployment workflows, set up monitoring and notifications for certificate lifecycle events, and ensure seamless updates across EC2 instances, on-premises servers, and multi-cloud setups. By attending, you'll gain the skills to eliminate manual certificate management tasks and minimize the risk of certificate-related outages in your organization.

### State of the Art: AWS data protection in 2025 (ft. Vanguard)
video: https://www.youtube.com/watch?v=MMdXKVcSH-o
Code: SEC203
Join AWS Cryptography leaders for a comprehensive tour of 2025's groundbreaking security innovations. Discover the latest launches across Cloudfront, KMS, Private CA, and Secrets Manager, showcasing AWS's implementation of NIST-standardized post quantum cryptography. Learn how we're revolutionizing cloud security through quantum-resistant algorithms, advanced certificate management, and automated secrets handling. Get an inside look at Vanguards enterprise-wide PQC migration and how they made it a strategic business priority. See firsthand how AWS continues raising the bar on data protection for your most sensitive workloads.

### How Cathay Transformed DevSecOps with AI: A 75% Faster Security Story
video: https://www.youtube.com/watch?v=iMC_Um32UTQ
Code: SEC202
Learn how Cathay Pacific Airways partnered with AWS ProServe to revolutionize their DevSecOps approach, moving beyond basic security scanning to create a comprehensive shift-left security-first culture. By implementing AI-powered security champions, defensive coding patterns & anti-patterns, AppSec-as-Code libraries as knowledge base, customized AppSec scanning rules and RAG-based Agentic AI assistant, they achieved remarkable results: 50% cost reduction, 75% faster vulnerability remediation, and 70% improvement in developer security capabilities. Discover how this Fortune 500 airline transformed 1,000+ developers into security-conscious practitioners while managing 4,000+ annual deployments.

### Climbing the AI Mountain With Your Security Team
video: https://www.youtube.com/watch?v=jv6vrzT3Bdw
Code: SEC319
Navigate the intersection of AI and security culture in this practical session. Learn how security teams can effectively embrace AI innovation through incremental steps and validation techniques. Using real-world examples, we'll demonstrate how security practitioners can adapt their skills to AI challenges regardless of their level of specialized expertise and share strategies for building security-aware AI practices. From understanding generative and agentic AI-specific security risks to creating engaging team exercises, discover how to transform security from a potential bottleneck into an enabler of responsible AI innovation. Attendees will leave with actionable insights for building a security-first approach to AI adoption.

### Modern Secrets: A Journey from Legacy Systems to AI-Ready Security
video: https://www.youtube.com/watch?v=FMxP-jvrd6U
Code: SEC213
Learn from Acquia's journey from complex legacy systems to cutting-edge secrets management with AWS Secrets Manager. Discover how Acquia revolutionized its security infrastructure, mastering multi-tenant isolation and achieving zero-downtime migration across hundreds of services. This is a potential blueprint for your modern security architecture. Perfect for forward-thinking architects and security leaders, you'll get exclusive insights into Acquia's transformation and how Acquia leveraged its relationship with AWS to drive its roadmap for Agentic AI integration and improved security via automated secrets rotation. This is valuable glimpse into large-scale and seamless secrets management.

### Build a Future-Ready SOC:Transform security logging with OCSF and generative AI
video: https://www.youtube.com/watch?v=7kWvq1hRXZU
Learn how Merck revolutionized their central logging using Open Cybersecurity Schema Framework (OCSF) to achieve 48% labor efficiency gains and 47% infrastructure cost reduction. Discover how OCSF enables generative AI insights, reducing time-to-insight from full-day analysis to 30-minute solutions. Witness the power of OCSF using Agentic SOC AI Demo.

### Advanced AI Security: Architecting Defense-in-Depth for AI Workloads
video: https://www.youtube.com/watch?v=2sWNBNLxBlc
Code: SEC410
Dive deep into advanced security architectures for AI workloads, exploring how to protect your workload against sophisticated attack vectors. Through technical examples, we'll implement secure architectures for AI workloads, covering identity, fine-grained access policies, and secure foundation model deployment patterns. Learn how to harden generative and agentic AI applications using AWS security capabilities, implementing least-privilege controls, and building secure architectures at scale.

### Staying Ahead: Smart Strategies for Effective Vulnerability Management
video: https://www.youtube.com/watch?v=XnwrWIzSW8I
Code: SEC316
This session explores modern vulnerability management strategies for cloud and development environments. We'll demonstrate how to integrate automated scanning and continuous monitoring for both AWS compute resources and Git code repositories. Learn how to identify misconfigurations, unpatched software, and insecure code dependencies before they become threats. Attendees will gain practical insights into prioritizing and remediating vulnerabilities across infrastructure and code, unifying security efforts from development to deployment. Join us to discover actionable techniques for reducing risk and strengthening your organization's security posture in today's dynamic, cloud-native landscape.

### AWS re:Invent 2025 -Testing GuardDuty’s Runtime Detections:Hands-on with real world attack scenarios
video: https://www.youtube.com/watch?v=UyakYnhI0RE
Join this lightning talk to learn how to validate Amazon GuardDuty's runtime threat detection capabilities using test cases that reflect realworld threats. We'll demonstrate practical examples of executing controlled MITRE ATT&CK-mapped tests to verify GuardDuty's ability to detect common attack techniques, including execution, privilege escalation, persistence and impact. Through live demonstrations, discover how to safely simulate threats in your AWS environment, interpret GuardDuty's findings, and gain confidence in your security controls. Leave with practical knowledge to implement your own GuardDuty validation testing strategy using realistic test scenarios.

### Scale Security Operations with AWS Security Incident Response Service
video: https://www.youtube.com/watch?v=DBKcDH1ba54
Code: SEC329
Ready to modernise your incident response? Learn how Infor accelerated their security operations using AWS Security Incident Response service. Through Infor's implementation journey, learn how to automate investigation and remediation while maintaining consistency at scale. We'll cover service integration with Security Hub and GuardDuty, automated playbook execution, and cross-account coordination. SOC teams will learn practical strategies for implementing automated workflows for containment and forensics collection. Walk away with implementation patterns to reduce response times while maintaining audit controls across your AWS environment.

