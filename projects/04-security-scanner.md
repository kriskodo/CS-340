# Project 4 — Network Security Scanner

- **Spec:** https://stevetarzia.com/teaching/340/projects/project-4.html
- **Inputs:** https://stevetarzia.com/teaching/340/projects/project%204%20inputs/
- **Starts:** Week 8 (after Lecture 15/16)
- **Due:** end of Week 9
- **Language:** Python 3 (calls `nslookup`, `nmap`, `openssl`, `telnet`)

## What you'll build
A CLI tool that takes a list of domains and produces a JSON / table report including:
- IPv4 / IPv6 addresses (`nslookup`)
- HTTP redirect chains and final landing URL
- HSTS header presence
- TLS versions supported (SSLv2, SSLv3, TLS 1.0/1.1/1.2/1.3) via `openssl s_client`
- Root CA, subject/issuer of certificate
- Open ports (`nmap`)
- RTT (multiple `telnet` measurements; min/max)
- Geolocation (MaxMind GeoLite2)
- Reverse DNS PTR records

## Topics it cements
- DNS in practice
- TLS handshake fingerprinting
- HTTP redirects + security headers
- Subprocess management, output parsing
- Threading the various probes for speed

## Checklist
- [ ] DNS resolution (A, AAAA)
- [ ] HTTP redirect chain + HSTS
- [ ] TLS version probing
- [ ] Certificate parsing
- [ ] `nmap` port scan integration
- [ ] RTT measurement
- [ ] Geolocation
- [ ] Final formatted report (`texttable` and/or JSON)
