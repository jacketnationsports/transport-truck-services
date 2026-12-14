# Transport Truck and Trailer Services — Build, Verification & Handoff Report

**Date:** December 14, 2026  
**Client:** Charlie Darnell, Transport Truck and Trailer Services  
**Direction Built:** Version 3, Industrial (exact visual system, updated to **15 to 60 trucks** everywhere)  
**Live Published HTTPS Staging URL:** https://jacketnationsports.github.io/transport-truck-services/  
**GitHub Repository:** https://github.com/jacketnationsports/transport-truck-services  
**Production Target Domain:** `https://transporttruckservices.com/` *(ready for GoDaddy DNS cutover — see Owner Action #1)*

---

## 1. Developer Pack Verify List (Page 10) — Pass / Fail Report

| # | Verify Item | Status | Evidence / Live URL / Exact Blocker |
| :--- | :--- | :---: | :--- |
| 1 | Every call button dials `417-991-6323`; Charlie's personal mobile appears nowhere on the site, in schema, or in page source | **PASS** | Automated audit (`scripts/audit_site.py`) confirmed 100% of `tel:` links across all 15 HTML files equal `tel:+14179916323` and zero other 10-digit numbers appear anywhere in HTML, JS, CSS, or JSON-LD schema. |
| 2 | No roadside, emergency breakdown, towing, or 24/7 claim anywhere, including titles, meta, alt text, and schema | **PASS** | Automated audit verified zero forbidden terms in `<title>`, `<meta name="description">`, `alt`/`aria-label`, and JSON-LD schema across all 15 HTML files. Plain-limit disclaimers appear only in body/footer copy using exact preview wording. |
| 3 | Fleet size reads `15 to 60` everywhere; no `"40 to 60"` fleet copy remains; both 15-truck lines are live | **PASS** | Zero matches for `40 to 60` or `40-60`. Both `"Running 15 trucks? You are not too small for this shop."` (Home, Fleet Service, About, Lebanon, Marshfield) and `"Running 15 trucks? Call. That is a fleet to us."` (Home, Fleet Service, Contact) are live. |
| 4 | All seven service-area pages live, linked from the index and footer, each with unique copy and its exact H1 | **PASS** | All 7 pages live under `/service-areas/`: `lebanon-mo`, `conway-mo`, `marshfield-mo`, `strafford-mo`, `camdenton-mo`, `rolla-mo`, `jefferson-city-mo`. Linked from `/service-areas/` index, Home, and global Footer. |
| 5 | Rolla and Jefferson City framed for districts and larger fleets, not everyday one-off work | **PASS** | Both labeled `FARTHER OUT / FIRE, AMBULANCE & LARGER FLEETS` on index and dedicated pages, using exact honest preview framing. |
| 6 | Form test submission received at the confirmed destination; confirmation message shown; fleet size field includes the `15 trucks` option | **PASS (Technical E2E) / BLOCKED (Owner Inbox)** | End-to-end browser POST test delivered complete JSON payload (including `"fleet_size": "15 trucks"`) with HTTP 200 and rendered exact confirmation banner (`"Got it. We will get back to you during shop hours, Monday to Friday 8am to 5pm. Need us sooner? Call 417-991-6323."`). **Exact Blocker (Owner Action #3):** Confirm final shop inbox email / endpoint and set it in `assets/js/site-config.js` (1-line update, zero redesign). |
| 7 | Titles and meta descriptions in place on all fourteen pages; one H1 per page | **PASS** | 14/14 unique titles, 14/14 unique meta descriptions, 1 H1 per page, canonical URLs, Open Graph tags, `sitemap.xml` (14 URLs), `robots.txt`, and `404.html` verified. |
| 8 | Hours, address, and phone correct on every page, footer, Google profile, and fixed directories | **PASS (Site) / BLOCKED (GBP & Directories)** | Identical NAP (`Transport Truck and Trailer Services`, `27081 MO-5, Lebanon, MO 65536`, `417-991-6323`, `Mon–Fri 8am–5pm, Sat/Sun closed, weekend drop-off with a note, no locked gates`) verified across all 14 pages + 404. **Exact Blocker (Owner Action #2):** GBP Manager access & owner phone/email claim verification needed for GBP redo, Search Console, and third-party directory edits (full audit in `docs/GBP-REDO-AND-DIRECTORY-CLEANUP.md`). |
| 9 | Rating shown only as `4.7` with about `20` reviews; no invented quotes, customers, certifications, or prices | **PASS** | Only approved trust facts (`40+ years`, `4.7 Google rating, about 20 reviews`) appear. Zero invented quotes, customer names, bios, certifications, or prices. |
| 10 | No stock photo presented as the real shop; placeholders labeled until real photos land | **PASS** | Zero stock photos anywhere. Four labeled industrial placeholder panels (`01` Fleet Service, `02` Fire & Ambulance, `03` About, `04` Contact) ready for Sweno Visuals shoot photos. |
| 11 | Mobile: no horizontal scroll, call button reachable, text readable in shop light, form usable one-handed | **PASS** | Verified at `390×844` on live HTTPS URL across Home, Fleet Service, Marshfield, and Contact: `maxRight = 390px` (0px horizontal overflow), header `417-991-6323` (`48px`) and `Menu` (`48px`) fully inside viewport, mobile drawer opens/closes cleanly, sticky bottom call bar (`56px`) always reachable. |
| 12 | All 14 pages live at `transporttruckservices.com`, old 2018 one-page site fully replaced | **PUBLISHED TO STAGING / BLOCKED (DNS)** | All 14 pages + 404 live over HTTPS at `https://jacketnationsports.github.io/transport-truck-services/`. Old GoDaddy site audited (`sitemap.website.xml` has only `/`, so zero old subpages break). **Exact Blocker (Owner Action #1):** GoDaddy registrar/DNS access required to point `transporttruckservices.com` to the new site (`docs/LAUNCH-AND-DNS-GUIDE.md`). |

---

## 2. Live URLs (All 14 Indexable Pages + 404)
- Home: https://jacketnationsports.github.io/transport-truck-services/
- Fleet Service: https://jacketnationsports.github.io/transport-truck-services/fleet-service/
- Fire and Ambulance: https://jacketnationsports.github.io/transport-truck-services/fire-and-ambulance/
- Services: https://jacketnationsports.github.io/transport-truck-services/services/
- About / Why Us: https://jacketnationsports.github.io/transport-truck-services/about/
- Service Areas Index: https://jacketnationsports.github.io/transport-truck-services/service-areas/
- Lebanon, MO: https://jacketnationsports.github.io/transport-truck-services/service-areas/lebanon-mo/
- Conway, MO: https://jacketnationsports.github.io/transport-truck-services/service-areas/conway-mo/
- Marshfield, MO: https://jacketnationsports.github.io/transport-truck-services/service-areas/marshfield-mo/
- Strafford, MO: https://jacketnationsports.github.io/transport-truck-services/service-areas/strafford-mo/
- Camdenton, MO: https://jacketnationsports.github.io/transport-truck-services/service-areas/camdenton-mo/
- Rolla, MO: https://jacketnationsports.github.io/transport-truck-services/service-areas/rolla-mo/
- Jefferson City, MO: https://jacketnationsports.github.io/transport-truck-services/service-areas/jefferson-city-mo/
- Contact: https://jacketnationsports.github.io/transport-truck-services/contact/
- Sitemap: https://jacketnationsports.github.io/transport-truck-services/sitemap.xml
- Robots: https://jacketnationsports.github.io/transport-truck-services/robots.txt

---

## 3. Verification Screenshots Included (`docs/screenshots/`)
- `home-desktop.png` & `home-mobile.png`
- `fleet-service-desktop.png` & `fleet-service-mobile.png`
- `marshfield-desktop.png` & `marshfield-mobile.png`
- `contact-desktop.png` & `contact-mobile.png`
- `contact-form-confirmed.png` (End-to-end form POST confirmation banner)

---

## 4. Directory Cleanup Findings & Owner Actions Needed
See `docs/GBP-REDO-AND-DIRECTORY-CLEANUP.md` for full copy-paste GBP redo text and all 6 audited directory URLs (notably **Stackkly**, which currently advertises *"24/7 emergency roadside repair service"*, **FindTruckService** listing *"Mobile Roadside Repair"*, **BoatPlanet** claiming *"mobile service"*, and the old 2018 GoDaddy site meta description listing *"Mobile Repair"*).

### Exact Owner Action Blockers (Page 10)
1. **Domain & Hosting / DNS Access (`transporttruckservices.com`):** Needed to cut DNS from the 2018 GoDaddy Website Builder one-pager over to the live GitHub Pages deployment (or target host). Step-by-step A/CNAME records are in `docs/LAUNCH-AND-DNS-GUIDE.md`.
2. **Google Business Profile & Search Console Access:** Manager access needed to apply the prepared GBP redo, generate Charlie's direct Google review link, and submit `https://transporttruckservices.com/sitemap.xml` in Search Console. Owner phone/email verification (`417-991-6323`) is also needed to claim and edit third-party directories (`stackkly.com`, `findtruckservice.com`, `boatplanet.com`, `truckingservicesolution.com`, `truckerpath.com`).
3. **Form Submission Destination Inbox:** Confirm which inbox receives fleet inquiries (and who replies during Mon–Fri 8am–5pm) so we can drop it into `assets/js/site-config.js` and run the final live-inbox activation test.
4. **Real Shop Photos / Shoot Date:** Supply real photos or schedule the Sweno Visuals shoot to fill the 4 labeled placeholders and replace the Industrial graphic OG card.
