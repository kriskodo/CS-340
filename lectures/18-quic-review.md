# Lecture 18 — QUIC and Course Review

- **Slides:** https://stevetarzia.com/teaching/340/slides/CS-340%20Lecture%2018%20-%20QUIC%20and%20Course%20Review.pdf
- **Video:** YouTube playlist video 18
- **Reading:** K&R §3.8 (QUIC), plus skim the chapter summaries you've covered
- **Schedule slot:** Week 9

## Key concepts
- QUIC over UDP: 0-RTT, multiplexed streams (no head-of-line blocking)
- TLS 1.3 integration into QUIC
- HTTP/3 = HTTP over QUIC

## Course review checklist
- [ ] Can I trace a packet from `curl https://example.com` all the way down to the wire and back, identifying every header at every layer?
- [ ] Can I argue for/against TCP vs. UDP vs. QUIC for a given application?
- [ ] Can I describe how the Internet routes a packet between two arbitrary hosts, including BGP and intra-domain routing?
- [ ] Can I explain how TLS provides confidentiality, integrity, and authentication?
