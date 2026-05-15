# 15 · Project — Start Project 4: Security Scanner

- **Spec:** https://stevetarzia.com/teaching/340/projects/project-4.html
- **Inputs:** https://stevetarzia.com/teaching/340/projects/project%204%20inputs/
- **Language:** Python 3 (calls `nslookup`, `nmap`, `openssl`, `telnet`)

## This milestone's slice
- CLI scaffolding
- DNS resolution (A, AAAA via `nslookup`)
- HTTP redirect chain + HSTS header detection

## Checklist
- [ ] CLI accepts a domain list, emits JSON
- [ ] A and AAAA records resolved
- [ ] Follows redirects to final URL
- [ ] HSTS detected when present

## Notes
-
