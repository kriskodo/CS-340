# 04 · Project — Project 1: Single-Connection Web Server

Continue Project 1. Spec: https://stevetarzia.com/teaching/340/projects/project-1.html

## This milestone's slice
2. **Single-connection web server** — accept one connection, serve static `.html` from disk with proper headers (Content-Length, Content-Type, status codes 200/301/302/403/404).

## Checklist
- [ ] `bind`, `listen`, `accept` loop works
- [ ] Serves static files with correct MIME types
- [ ] Returns 404 for missing files, 403 for forbidden
- [ ] Tested with `curl -v` and a real browser

## Notes
-
