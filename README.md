# Transport Truck and Trailer Services — Version 3 Industrial Website

Production 14-page static website built from the **Transport Truck Developer Pack** (LEBtv, December 14, 2026) using the client-selected **Version 3, Industrial** visual system (`#0c0c0c`, `#161616`/`#1f1f1f`, `#ffc400`, `#ff9e00`, `#f5f2ea`, Barlow Condensed / Barlow / IBM Plex Mono, hazard striping, work-order ticket, numbered services 01–08).

## Pages Built (14 Indexable Pages + 404)
- `/` — Home
- `/fleet-service/` — Fleet Service (15 to 60 truck fleets)
- `/fire-and-ambulance/` — Fire and Ambulance
- `/services/` — Services (01 to 08 work order + secondary line + plain limits)
- `/about/` — About / Why Us
- `/service-areas/` — Service Areas Index
- `/service-areas/lebanon-mo/` — Lebanon, MO
- `/service-areas/conway-mo/` — Conway, MO
- `/service-areas/marshfield-mo/` — Marshfield, MO
- `/service-areas/strafford-mo/` — Strafford, MO
- `/service-areas/camdenton-mo/` — Camdenton, MO
- `/service-areas/rolla-mo/` — Rolla, MO (farther out: districts & larger fleets)
- `/service-areas/jefferson-city-mo/` — Jefferson City, MO (farther out: districts & larger fleets)
- `/contact/` — Contact & Working Fleet Inquiry Form
- `/404.html` — Industrial 404 page with Call 417-991-6323 button

## Commands
- **Rebuild all pages + sitemap + robots.txt:**
  ```bash
  python3 scripts/build_site.py
  ```
- **Run full copy/SEO/link/schema audit:**
  ```bash
  python3 scripts/audit_site.py
  ```
- **Local preview server:**
  ```bash
  python3 -m http.server 8080
  ```

## Handoff Documentation
- [docs/GBP-REDO-AND-DIRECTORY-CLEANUP.md](docs/GBP-REDO-AND-DIRECTORY-CLEANUP.md) — Google Business Profile redo, Search Console steps, and live Directory Cleanup Audit.
- [docs/LAUNCH-AND-DNS-GUIDE.md](docs/LAUNCH-AND-DNS-GUIDE.md) — GoDaddy DNS cutover, 1-line Form Destination setup (`assets/js/site-config.js`), and real-photo swap slots.
