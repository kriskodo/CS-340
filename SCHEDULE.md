# CS-340 Study Schedule

Pace: ~2 lectures/week over 9 weeks. Each week has reading, lectures, and project checkpoints. Reading mapping uses Kurose & Ross **8th edition** section numbers (7th-edition numbers differ slightly but cover the same content).

> **Tip:** read the textbook section *before* watching the lecture. Tarzia's lectures move fast and assume you've seen the book material once.

---

## Week 1 — Foundations & Layering

**Read (K&R Ch. 1):**
- [ ] §1.1 What Is the Internet?
- [ ] §1.2 The Network Edge
- [ ] §1.3 The Network Core
- [ ] §1.4 Delay, Loss, and Throughput in Packet-Switched Networks
- [ ] §1.5 Protocol Layers and Their Service Models
- [ ] §1.6 Networks Under Attack (skim)
- [ ] §1.7 History (skim)

**Watch:**
- [ ] Lecture 1 — Introduction → `lectures/01-introduction.md`
- [ ] Lecture 2 — The Internet Core and Layering → `lectures/02-internet-core-layering.md`

**Project:** none yet — set up dev environment (Python 3, a Linux/macOS shell, `curl`, `nmap`, `openssl`).

**Checkpoint:** can you explain the 5-layer model and compute end-to-end delay from propagation + transmission + queuing + processing?

---

## Week 2 — Application Layer (HTTP, DNS)

**Read (K&R Ch. 2):**
- [ ] §2.1 Principles of Network Applications
- [ ] §2.2 The Web and HTTP
- [ ] §2.3 Electronic Mail (skim)
- [ ] §2.4 DNS — The Internet's Directory Service
- [ ] §2.5 Peer-to-Peer Applications (skim)
- [ ] §2.7 Socket Programming

**Watch:**
- [ ] Lecture 3 — Application-layer Protocols, HTTP → `lectures/03-http.md`
- [ ] Lecture 4 — Domain Name Service → `lectures/04-dns.md`

**Project:**
- [ ] Start **Project 1: HTTP Client & Web Server** → `projects/01-http-client-server.md`

**Checkpoint:** trace a full HTTP/1.1 GET, including DNS resolution, TCP handshake, request, and response headers.

---

## Week 3 — Transport Layer Pt. 1 (Reliable Delivery, TCP)

**Read (K&R Ch. 3):**
- [ ] §3.1 Introduction and Transport-Layer Services
- [ ] §3.2 Multiplexing and Demultiplexing
- [ ] §3.3 Connectionless Transport — UDP
- [ ] §3.4 Principles of Reliable Data Transfer (rdt 1.0 → 3.0, GBN, SR)
- [ ] §3.5 Connection-Oriented Transport — TCP

**Watch:**
- [ ] Lecture 5 — Reliable Transport → `lectures/05-reliable-transport.md`
- [ ] Lecture 6 — TCP → `lectures/06-tcp.md`

**Project:**
- [ ] Finish **Project 1** (multi-connection web server with `select`).
- [ ] Start **Project 2: Reliable Transport over UDP** → `projects/02-reliable-transport.md`

**Checkpoint:** sketch the rdt 3.0 sender/receiver state machines from memory. Explain why TCP needs a three-way (not two-way) handshake.

---

## Week 4 — Transport Layer Pt. 2 & IP Addressing

**Read:**
- [ ] K&R §3.6 Principles of Congestion Control
- [ ] K&R §3.7 TCP Congestion Control (slow start, AIMD, Reno, CUBIC)
- [ ] K&R §4.1 Network-Layer Overview
- [ ] K&R §4.3.1–4.3.3 IPv4 datagram, addressing, CIDR, subnetting, DHCP

**Watch:**
- [ ] Lecture 7 — TCP Congestion Control → `lectures/07-tcp-congestion-control.md`
- [ ] Lecture 8 — IPv4 Addressing → `lectures/08-ipv4-addressing.md`

**Project:**
- [ ] Continue **Project 2** (stop-and-wait → pipelined GBN/SR).

**Checkpoint:** draw the TCP congestion-window curve through slow start, congestion avoidance, 3-dup-ACK fast retransmit, and timeout. Given `10.0.0.0/22`, list usable subnets.

---

## Week 5 — Network Layer (NAT, IPv6, Routers, Routing)

**Read:**
- [ ] K&R §4.3.4 NAT
- [ ] K&R §4.3.5 IPv6
- [ ] K&R §4.2 What's Inside a Router
- [ ] K&R §5.2 Routing Algorithms — Link-State (Dijkstra) and Distance-Vector (Bellman-Ford)

**Watch:**
- [ ] Lecture 9 — NAT and IPv6 → `lectures/09-nat-ipv6.md`
- [ ] Lecture 10 — Router Internals & Routing Algorithms → `lectures/10-router-routing.md`

**Project:**
- [ ] Finish **Project 2** (FIN handshake, performance optimizations).
- [ ] Start **Project 3: Routing Lab** → `projects/03-routing-lab.md`

**Checkpoint:** run Dijkstra and Bellman-Ford by hand on a 5-node graph. Explain how NAT breaks the end-to-end principle.

---

## Week 6 — Routing in Practice (BGP, Broadcast/Multicast)

**Read:**
- [ ] K&R §5.3 Intra-AS Routing in the Internet — OSPF
- [ ] K&R §5.4 Routing Among ISPs — BGP
- [ ] K&R §5.6 ICMP
- [ ] K&R §4.7 / §5.x Broadcast and Multicast routing (covered in 7th ed Ch. 4.7)

**Watch:**
- [ ] Lecture 11 — BGP Routing → `lectures/11-bgp.md`
- [ ] Lecture 12 — Broadcast → `lectures/12-broadcast.md`

**Project:**
- [ ] Implement distance-vector portion of **Project 3**.

**Checkpoint:** explain why BGP is policy-based (path-vector) rather than shortest-path. Distinguish iBGP from eBGP.

---

## Week 7 — Link Layer (MAC, Ethernet)

**Read (K&R Ch. 6):**
- [ ] §6.1 Introduction and Services
- [ ] §6.2 Error Detection and Correction (parity, checksum, CRC)
- [ ] §6.3 Multiple Access Links and Protocols (channel partitioning, random access, taking-turns)
- [ ] §6.4 Switched LANs — addressing, ARP, Ethernet, switches, VLANs
- [ ] §6.5 Link Virtualization — MPLS (skim)

**Watch:**
- [ ] Lecture 13 — Medium Access Control → `lectures/13-mac.md`
- [ ] Lecture 14 — Ethernet → `lectures/14-ethernet.md`

**Project:**
- [ ] Finish **Project 3** (link-state algorithm, full convergence).

**Checkpoint:** trace an ARP request/reply on a switched LAN. Compute CSMA/CD efficiency.

---

## Week 8 — Security

**Read (K&R Ch. 8):**
- [ ] §8.1 What Is Network Security?
- [ ] §8.2 Principles of Cryptography (symmetric, asymmetric, hashes, HMAC)
- [ ] §8.3 Message Integrity and Digital Signatures
- [ ] §8.4 End-Point Authentication (nonce, Needham-Schroeder ideas)
- [ ] §8.5 Securing E-Mail (skim)
- [ ] §8.6 Securing TCP Connections — TLS
- [ ] §8.8 Operational Security — firewalls and IDS (skim)

**Watch:**
- [ ] Lecture 15 — Encryption and Anonymity → `lectures/15-encryption-anonymity.md`
- [ ] Lecture 16 — Authentication → `lectures/16-authentication.md`

**Project:**
- [ ] Start **Project 4: Network Security Scanner** → `projects/04-security-scanner.md`

**Checkpoint:** walk through a full TLS 1.2 handshake. Explain why nonces prevent replay attacks.

---

## Week 9 — Wireless, Mobility, Wrap-Up

**Read (K&R Ch. 7):**
- [ ] §7.1 Introduction
- [ ] §7.2 Wireless Links and Network Characteristics
- [ ] §7.3 WiFi — 802.11
- [ ] §7.4 Cellular Internet Access (skim)
- [ ] §7.5 Mobility Management — Principles
- [ ] §7.6 Mobile IP / mobility in cellular networks (skim)

**Watch:**
- [ ] Lecture 17 — Mobility → `lectures/17-mobility.md`
- [ ] Lecture 18 — QUIC and Course Review → `lectures/18-quic-review.md`

**Project:**
- [ ] Finish **Project 4** (full report with TLS, IPv6, geolocation).

**Final checkpoint:** explain QUIC's advantages over TCP+TLS. Re-read your Week 1 notes — does everything click now?

---

## Summary Progress Bar

- [ ] Week 1 done
- [ ] Week 2 done
- [ ] Week 3 done
- [ ] Week 4 done
- [ ] Week 5 done
- [ ] Week 6 done
- [ ] Week 7 done
- [ ] Week 8 done
- [ ] Week 9 done — course complete
