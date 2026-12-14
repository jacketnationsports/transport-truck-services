# Google Business Profile Redo, Search Console & Directory Cleanup Audit

**Client:** Transport Truck and Trailer Services (Charlie Darnell)  
**Blocker Status:** Google Business Profile Manager access and Google Search Console ownership access are Owner Actions (Developer Pack, page 10). Everything below is copy-paste ready the moment Manager access is granted.

---

## 1. Exact NAP (Identical Everywhere)
- **Business Name:** `Transport Truck and Trailer Services`
- **Address:** `27081 MO-5, Lebanon, MO 65536`
- **Phone:** `417-991-6323` *(NEVER publish Charlie's personal mobile number anywhere)*
- **Website:** `https://transporttruckservices.com/`
- **Hours:**
  - Monday: 8:00 AM – 5:00 PM
  - Tuesday: 8:00 AM – 5:00 PM
  - Wednesday: 8:00 AM – 5:00 PM
  - Thursday: 8:00 AM – 5:00 PM
  - Friday: 8:00 AM – 5:00 PM
  - Saturday: Closed
  - Sunday: Closed

---

## 2. Google Business Profile Redo (Copy-Paste Ready)

### Categories
- **Primary Category:** `Truck repair shop`
- **Secondary Categories:**
  - `Trailer repair shop`
  - `Diesel engine repair service`
  - `Brake shop` *(optional, if supported)*

### Business Description (Zero roadside, emergency, towing, or 24/7 language)
> Shop-based truck, trailer, fire apparatus, and ambulance repair at 27081 MO-5 in Lebanon, MO. Over 40 years of experience keeping 15 to 60 truck fleets rolling within about 50 miles of Lebanon, plus fire departments and ambulance districts across the region. Hydraulics, welding, diesel engine work, tires, brakes, suspensions, drive line, and planned PM services with parts stocked in house for quick turnaround. Plenty of parking, driver pickup and delivery, motel runs, company car loaner, weekend drop-off with a note and no locked gates, and no long service contracts. Shop-based work Monday to Friday, 8am to 5pm — call 417-991-6323.

### Services List (Fleet & District Focused)
1. **Fleet PM Service (15 to 60 Truck Fleets)** — Preventive maintenance on a rhythm your fleet can plan around, no long contracts.
2. **Diesel Engine Diagnostics & Repair** — Shop-based diesel engine work with parts stocked in house.
3. **Trailer Repair** — Brakes, suspensions, tires, welding, and hydraulics for commercial trailers.
4. **Fire Apparatus & Fire Truck Repair** — Engine work, brakes, suspensions, drive line, hydraulics, and welding scheduled around readiness.
5. **Ambulance District Service** — Planned PM services and repairs for units that cannot sit.
6. **Hydraulics Repair** — Hoses, pumps, cylinders, and leak repairs.
7. **Welding & Fabrication** — Frames, brackets, trailers, and shop fabrication.
8. **Brakes, Tires, Suspensions & Drive Line** — Full heavy-duty undercarriage and tire service under one roof.
9. **Motorhomes, Boat Trailers & Race Haulers** — Class A and Class C motorhomes, boat trailer brake and bearing service, and race haulers passing through.

### Service Areas (Matches the 7 Town Pages)
- Lebanon, MO
- Conway, MO
- Marshfield, MO
- Strafford, MO
- Camdenton, MO
- Rolla, MO
- Jefferson City, MO

### Direct Google Review Link (Review Ask)
- Once Manager access is granted in Google Business Profile Manager:
  1. Open the Business Profile dashboard → click **Ask for reviews**.
  2. Copy the short `https://g.page/r/.../review` URL (or extract the Place ID to build `https://search.google.com/local/writereview?placeid=<PLACE_ID>`).
  3. Send that direct link to Charlie for texting/emailing fleet managers after a good job. *(Current baseline: 4.7 stars with about 20 reviews. Never buy, invent, or gate reviews.)*

### Photos
- Upload real shop photos after the Sweno Visuals shoot (exterior & sign, parking & weekend drop-off lot, bays with fleet trucks, fire/ambulance apparatus in the bay, parts stocked in house, Charlie & crew). Do NOT upload stock photos.

---

## 3. Google Search Console Setup (Upon Access)
1. Verify domain property `transporttruckservices.com` via DNS TXT record at GoDaddy (once registrar access is confirmed).
2. Submit sitemap: `https://transporttruckservices.com/sitemap.xml` (contains all 14 indexable URLs).
3. Request indexing on `/` and `/service-areas/` after DNS cutover.

---

## 4. Directory Cleanup Audit (Offending Roadside / 24/7 / Mobile Claims Found)

During the live audit on December 14, 2026, the following listings were identified. Note that third-party directories require business-owner verification (phone/email PIN or claim login) to apply permanent edits; submit claims using `417-991-6323` and Charlie's confirmed business email.

| Directory | Live Listing URL | Offending Claim Found | Required Fix | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Stackkly** | https://stackkly.com/locations/missouri/lebanon/truck-repair/transport-truck-and-trailer-services-llc | Advertises **"24/7 emergency roadside repair service"** and meta says **"24/7 emergency service"** | Remove all 24/7, emergency, and roadside claims; replace with shop-based fleet/apparatus description, Mon–Fri 8am–5pm, `417-991-6323`, `https://transporttruckservices.com/`. | **Action Required (Owner Claim / Contact)** |
| **FindTruckService** | https://www.findtruckservice.com/page/transport-truck-and-trailer-services-llc-lebanon-mo-430845 | Search index lists **"Mobile Roadside Repair"** | Claim listing via `417-991-6323`; remove "Mobile Roadside Repair"; set shop-based truck/trailer/fleet repair, Mon–Fri 8am–5pm, website `https://transporttruckservices.com/`. | **Action Required (Owner Claim)** |
| **BoatPlanet** | https://boatplanet.com/pro/transport-truck-and-trailer-services | Advertises **"provide mobile service to boaters from Lake of the Ozarks to Table Rock Lake"** | Claim listing; change to shop-based boat trailer brake & bearing service at 27081 MO-5, Lebanon, MO, Mon–Fri 8am–5pm, `417-991-6323`. | **Action Required (Owner Claim)** |
| **TruckingServiceSolution** | https://truckingservicesolution.com/listing/transport-truck-and-trailer-services/ | Directory taxonomy / summary surfaces **"mobile repair options"** | Claim / Suggest Edit to confirm shop-based fleet & trailer repair only, Mon–Fri 8am–5pm, `27081 MO-5, Lebanon, MO 65536`, `417-991-6323`, `https://transporttruckservices.com/`. | **Action Required (Owner Claim)** |
| **TruckerPath** | https://truckerpath.com/locations/truck-repair-near-me/missouri/lebanon/transport-truck-and-trailer-services-llc-268606/ | Verify NAP, hours (Mon–Fri 8am–5pm), and website URL; ensure no roadside/mobile tags are active | Confirm shop-based fleet repair details and link `https://transporttruckservices.com/`. | **Verify via Owner Claim** |
| **Old GoDaddy Site (2018)** | https://transporttruckservices.com/ | Live `<meta name="description">` currently contains **"Mobile Repair"** | Automatically fixed the moment DNS cuts over to the new 14-page Version 3 Industrial site! | **Fixed by Website Launch** |

### Standard Replacement Copy for All Directories
> Transport Truck and Trailer Services — 27081 MO-5, Lebanon, MO 65536 — 417-991-6323 — https://transporttruckservices.com/  
> Hours: Monday to Friday, 8am to 5pm. Saturday and Sunday closed. Weekend drop-off with a note, no locked gates.  
> Description: Shop-based diesel truck, trailer, fire apparatus, and ambulance repair for 15 to 60 truck fleets within about 50 miles of Lebanon, MO. Hydraulics, welding, engine work, tires, brakes, suspensions, drive line, and PM services with parts stocked in house. No long contracts. Shop-based work at 27081 MO-5 in Lebanon.
