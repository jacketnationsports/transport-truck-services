#!/usr/bin/env python3
"""
Build script for Transport Truck and Trailer Services (Version 3 Industrial).
Generates all 14 indexable HTML pages, 404.html, sitemap.xml, robots.txt,
.nojekyll, and CNAME.example using clean relative paths that work both on
https://transporttruckservices.com/ and on GitHub Pages preview URLs.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://transporttruckservices.com"
SHOP_NAME = "Transport Truck and Trailer Services"
SHOP_ADDRESS = "27081 MO-5, Lebanon, MO 65536"
SHOP_PHONE = "417-991-6323"
SHOP_TEL = "tel:+14179916323"
SHOP_HOURS_SHORT = "Monday to Friday, 8am to 5pm. Saturday and Sunday closed."
SHOP_HOURS_FULL = (
    "Monday to Friday, 8am to 5pm. Saturday and Sunday closed. "
    "Weekend drop-off with a note, no locked gates."
)
PLAIN_LIMIT_LINE = (
    "Shop-based work at 27081 MO-5 in Lebanon. "
    "No roadside or emergency breakdown work, no tow truck."
)
LINE_15_HOME = "Running 15 trucks? You are not too small for this shop."
LINE_15_CALL = "Running 15 trucks? Call. That is a fleet to us."

SERVICES = [
    ("01", "Hydraulics", "Hoses, pumps, cylinders, and the leaks that sideline a working truck."),
    ("02", "Welding", "Frames, brackets, trailers, and the fabrication a repair actually needs."),
    ("03", "Engine work", "Diesel diagnostics and repair to keep fleet trucks pulling."),
    ("04", "Tires", "Tire service for trucks and trailers, handled in the same stop."),
    ("05", "Brakes", "Brake inspection, service, and repair for trucks, trailers, and apparatus."),
    ("06", "Suspensions", "Suspension repair that keeps loads safe and drivers in the seat."),
    ("07", "Drive line", "Drive line service and repair, front to back."),
    ("08", "PM services", "Preventive maintenance on a rhythm your fleet can plan around."),
]

TOWNS = [
    {
        "slug": "lebanon-mo",
        "name": "Lebanon",
        "eyebrow": "Home shop / 27081 MO-5",
        "card_class": "town-card town-card--home",
        "h1": "Fleet Truck Repair in Lebanon, MO",
        "title": "Fleet Truck Repair for Lebanon, MO | Transport Truck and Trailer Services",
        "meta": (
            "Shop-based fleet truck, fire, and ambulance repair in Lebanon, MO for 15 to 60 truck fleets. "
            "27081 MO-5, parts stocked in house, weekend drop-off. Call 417-991-6323."
        ),
        "summary": "Home shop at 27081 MO-5. Parking, parts in house, driver pickup, motel runs, company car, weekend drop-off.",
        "paragraph": (
            "This is home. The shop at 27081 MO-5 in Lebanon is where area fleets, fire departments, "
            "and ambulance districts drop trucks and apparatus and get them back earning. Plenty of parking, "
            "parts stocked in house, driver pickup and delivery, motel runs, and a company car loaner when "
            "a driver needs one. Drop off on the weekend with a note, there are no locked gates, and we will "
            "work to your schedule Monday to Friday, 8am to 5pm."
        ),
        "extra": (
            "Running 15 trucks? You are not too small for this shop. Whether you run 15 trucks or 60 out of "
            "Laclede County, we set up planned PM services and repairs without locking you into long contracts."
        ),
        "tags": ["15-60 truck fleets", "Fire & ambulance", "Weekend drop-off", "No long contracts"],
        "farther": False,
        "points": [
            "Home shop right on MO-5 with plenty of parking for trucks and trailers waiting on work",
            "Parts stocked in house for quick turnaround on common fleet and apparatus repairs",
            "Driver pickup and delivery, motel runs, and a company car loaner when a driver is stuck",
            "Weekend drop-off with a note and no locked gates; shop hours Monday to Friday, 8am to 5pm",
        ],
    },
    {
        "slug": "conway-mo",
        "name": "Conway",
        "eyebrow": "Service area / Conway, MO",
        "card_class": "town-card",
        "h1": "Fleet Truck Repair for Conway, MO",
        "title": "Fleet Truck Repair for Conway, MO | Transport Truck and Trailer Services",
        "meta": (
            "Shop-based fleet truck repair for Conway, MO 15 to 60 truck fleets and local districts at our "
            "Lebanon shop on MO-5. Stocked parts, driver pickup. Call 417-991-6323."
        ),
        "summary": "No dealer trip for every repair. Volume bays, stocked parts, driver looked after, no long contract.",
        "paragraph": (
            "Conway fleets and local fire and ambulance crews do not need a dealer trip for every repair. "
            "Bring planned fleet and apparatus work to the Lebanon shop on MO-5, where the bays are sized "
            "for volume and the parts shelf is stocked for quick turnaround. We look after your driver while "
            "the truck is with us, and we would rather earn the next truck than lock you into a long contract."
        ),
        "extra": (
            "For Conway operations running 15 to 60 trucks, a short run up to Lebanon gets you diesel engine "
            "work, brakes, hydraulics, welding, tires, suspensions, drive line, and PM services under one roof."
        ),
        "tags": ["Fleet PM & repair", "Apparatus welcome", "Driver pickup", "Parts in house"],
        "farther": False,
        "points": [
            "Short run from Conway to 27081 MO-5 in Lebanon — skip the Springfield dealer backlog",
            "Volume bays and stocked parts in house so trucks get back on routes faster",
            "Driver pickup, delivery, motel runs, and company car loaner when a driver needs a ride",
            "No long service contracts — we earn the next truck on every repair",
        ],
    },
    {
        "slug": "marshfield-mo",
        "name": "Marshfield",
        "eyebrow": "Service area / Marshfield, MO",
        "card_class": "town-card",
        "h1": "Fleet Truck Repair for Marshfield, MO",
        "title": "Fleet Truck Repair for Marshfield, MO | Transport Truck and Trailer Services",
        "meta": (
            "Fleet truck repair for Marshfield, MO fleets running 15 to 60 trucks. Shop-based service in "
            "Lebanon with schedule flexibility and weekend drop-off. Call 417-991-6323."
        ),
        "summary": "15 to 60 trucks, 15 included. Middle ground between a small local shop and a Springfield dealer.",
        "paragraph": (
            "For Marshfield area fleets running 15 to 60 trucks, the choice is usually a small local shop "
            "that cannot handle the volume or a Springfield dealer that works on dealer terms. Transport Truck "
            "and Trailer Services in Lebanon is the middle that actually fits: big enough for repeat fleet work, "
            "flexible enough to schedule around your loads, with parking, driver pickup, and weekend drop-off "
            "with a note."
        ),
        "extra": (
            "Running 15 trucks? You are not too small for this shop. We work to your dispatch calendar, "
            "handle the repairs that need to be right rather than pretty, and welcome Marshfield area fire "
            "and ambulance districts too."
        ),
        "tags": ["15-60 truck fleets", "Repeat fleet work", "Works to your schedule", "No locked gates"],
        "farther": False,
        "points": [
            "Built for Marshfield fleets with 15 to 60 trucks — 15 trucks is a real fleet to us",
            "Real middle ground between a cramped one-bay shop and a slow Springfield dealer",
            "Schedule PMs and repairs around your loads, with weekend drop-off and no locked gates",
            "Yard calls when it makes sense, plus plenty of lot space for trucks and trailers",
        ],
    },
    {
        "slug": "strafford-mo",
        "name": "Strafford",
        "eyebrow": "Service area / Strafford, MO",
        "card_class": "town-card",
        "h1": "Fleet Truck Repair for Strafford, MO",
        "title": "Fleet Truck Repair for Strafford, MO | Transport Truck and Trailer Services",
        "meta": (
            "Dealer alternative for Strafford, MO 15 to 60 truck fleets and districts. Full shop-based diesel "
            "and trailer service in Lebanon, MO. Call 417-991-6323."
        ),
        "summary": "Dealer alternative near Springfield. Full service list under one roof, company car loaner, first-call attitude.",
        "paragraph": (
            "Strafford sits in the pull of the Springfield dealer shops, and plenty of fleets there know what "
            "dealer scheduling feels like. If you would rather have a shop that treats service as the pitch, "
            "not an afterthought, planned fleet, fire, and ambulance work is welcome at our Lebanon shop. "
            "Hydraulics, welding, engine work, brakes, suspensions, drive line, and PM services under one roof."
        ),
        "extra": (
            "Running 15 to 60 trucks out of the Strafford corridor? Bring trucks up I-44 to Lebanon, take "
            "our company car loaner or driver pickup, and deal with a shop that works hard to never say no."
        ),
        "tags": ["Dealer alternative", "Full service list", "Company car loaner", "First-call attitude"],
        "farther": False,
        "points": [
            "Practical alternative to Springfield dealer schedules for Strafford 15 to 60 truck fleets",
            "Full 8-line shop work order under one roof: hydraulics, welding, engine, tires, brakes, suspension, drive line, PM",
            "Company car loaner, driver pickup and delivery, and motel runs to keep drivers moving",
            "No long contracts — straight shop-based service earned truck by truck",
        ],
    },
    {
        "slug": "camdenton-mo",
        "name": "Camdenton",
        "eyebrow": "Lake area / Camdenton, MO",
        "card_class": "town-card",
        "h1": "Fleet Truck Repair for Camdenton, MO",
        "title": "Fleet Truck Repair for Camdenton, MO | Transport Truck and Trailer Services",
        "meta": (
            "Shop-based fleet truck and district apparatus repair for Camdenton, MO 15 to 60 truck fleets in "
            "Lebanon, MO, plus motorhomes and boat trailers. Call 417-991-6323."
        ),
        "summary": "Lake area fleets and districts, plus Class A and Class C motorhomes and boat trailer brake and bearing service.",
        "paragraph": (
            "Camdenton and lake area work comes in two kinds, and we handle both. Fleets, fire departments, "
            "and ambulance districts get the same repeat, planned shop work we do for Lebanon. And because "
            "almost nobody will touch them, Class A and Class C motorhomes and boat trailer brake and bearing "
            "service are a smaller line here too. Either way, it is shop-based work in Lebanon, scheduled straight."
        ),
        "extra": (
            "Straight down MO-5 from Camdenton to 27081 MO-5 in Lebanon: 15 to 60 truck fleets get full diesel "
            "PM and repair, fire and ambulance rigs get readiness scheduling, and lake equipment gets straight answers."
        ),
        "tags": ["Fleets & districts", "Motorhomes", "Boat trailer brakes & bearings", "Planned shop work"],
        "farther": False,
        "points": [
            "Direct run down MO-5 from Camdenton and the lake area to our Lebanon shop",
            "Repeat planned fleet work for 15 to 60 truck operations plus fire and ambulance districts",
            "Smaller specialty line: Class A and Class C motorhomes and boat trailer brake and bearing service",
            "Plenty of lot parking and weekend drop-off with a note, no locked gates",
        ],
    },
    {
        "slug": "rolla-mo",
        "name": "Rolla",
        "eyebrow": "Farther out / Fire, ambulance & larger fleets",
        "card_class": "town-card town-card--far",
        "h1": "Fleet & Apparatus Repair for Rolla, MO",
        "title": "Fleet and Apparatus Repair for Rolla, MO | Transport Truck and Trailer Services",
        "meta": (
            "Shop-based fire apparatus, ambulance, and larger fleet repair for Rolla, MO districts and fleets "
            "making planned trips to Lebanon, MO. Call 417-991-6323."
        ),
        "summary": "Farther up I-44. Not everyday one-off work. Districts and larger fleets, planned trips, call ahead.",
        "paragraph": (
            "Rolla is farther up I-44, so this page is not about everyday one-off work. It is for fire and "
            "ambulance districts with apparatus almost nobody will work on, and larger fleets where a planned "
            "trip to the Lebanon shop beats waiting on a dealer. If the work is worth the drive, call first "
            "and we will talk timing, parts, and how we get your people looked after while the rig is here."
        ),
        "extra": (
            "For fire trucks, we go farther than our usual fleet radius because so few shops will take them on. "
            "Call ahead so we can line up parts stocked in house and bay time around your district's readiness."
        ),
        "tags": ["Fire & ambulance first", "Larger fleets", "Planned trips", "Call ahead"],
        "farther": True,
        "points": [
            "Honest framing: built for Rolla fire and ambulance districts and larger fleets, not everyday one-off stops",
            "We work on fire trucks and apparatus when local shops will not touch them",
            "Call ahead on timing and parts so a planned trip to 27081 MO-5 in Lebanon gets turned quickly",
            "Driver pickup, motel runs, and company car loaner available while your rig is in the bay",
        ],
    },
    {
        "slug": "jefferson-city-mo",
        "name": "Jefferson City",
        "eyebrow": "Farther out / Fire, ambulance & larger fleets",
        "card_class": "town-card town-card--far",
        "h1": "Fleet & Apparatus Repair for Jefferson City, MO",
        "title": "Fleet and Apparatus Repair for Jefferson City, MO | Transport Truck and Trailer Services",
        "meta": (
            "Shop-based fire apparatus, ambulance, and larger fleet repair for Jefferson City, MO districts "
            "and fleets at our Lebanon, MO shop. Call 417-991-6323."
        ),
        "summary": "Farther out: districts and larger fleets where the Lebanon shop is worth the drive. 40+ years, stocked parts.",
        "paragraph": (
            "Jefferson City area districts and larger fleets: same honest framing as Rolla. We are not your "
            "everyday one-off shop from that far out. But for fire trucks and ambulances that local shops will "
            "not touch, and fleet work big enough to plan around, the Lebanon shop is worth the drive. Over 40 "
            "years of experience, parts stocked in house, and a crew that works hard to never say no."
        ),
        "extra": (
            "Call ahead before scheduling a run down to Lebanon. We will talk straight about bay timing, "
            "parts on the shelf, readiness scheduling for apparatus, and getting your driver taken care of."
        ),
        "tags": ["Districts & larger fleets", "Worth-the-drive work", "40+ years experience", "No long contracts"],
        "farther": True,
        "points": [
            "Straight talk: built for Jefferson City fire and ambulance districts and larger fleets, not everyday one-offs",
            "Fire trucks and district apparatus welcome — scheduled around readiness, not dealer backlog",
            "Over 40 years of experience, parts stocked in house, and zero long service contracts",
            "Planned shop-based work at 27081 MO-5 in Lebanon; call ahead to align timing and parts",
        ],
    },
]

NAV_ITEMS = [
    ("fleet-service/", "Fleet"),
    ("fire-and-ambulance/", "Fire & Ambulance"),
    ("services/", "Services"),
    ("about/", "Why Us"),
    ("service-areas/", "Service Area"),
    ("contact/", "Contact"),
]


def rel(prefix: str, target: str) -> str:
    if target == "":
        return prefix if prefix else "./"
    return f"{prefix}{target}"


def build_schema(canonical_url: str, page_description: str, town_name: str | None = None) -> str:
    area_list = [
        {"@type": "City", "name": f"{t['name']}, MO"} for t in TOWNS
    ]
    data: dict = {
        "@context": "https://schema.org",
        "@type": ["AutoRepair", "LocalBusiness"],
        "@id": f"{DOMAIN}/#shop",
        "name": SHOP_NAME,
        "url": canonical_url,
        "telephone": "+1-417-991-6323",
        "description": page_description,
        "image": f"{DOMAIN}/assets/icons/og-card.png",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "27081 MO-5",
            "addressLocality": "Lebanon",
            "addressRegion": "MO",
            "postalCode": "65536",
            "addressCountry": "US",
        },
        "openingHoursSpecification": [
            {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                "opens": "08:00",
                "closes": "17:00",
            }
        ],
        "areaServed": [{"@type": "City", "name": f"{town_name}, MO"}] if town_name else area_list,
    }
    return json.dumps(data, indent=2)


def render_page(
    *,
    rel_path: str,
    title: str,
    meta: str,
    active_nav: str,
    body_html: str,
    town_name: str | None = None,
    noindex: bool = False,
) -> str:
    # Determine relative path prefix from page depth
    if rel_path in ("index.html", "404.html"):
        prefix = ""
    else:
        depth = len(Path(rel_path).parts) - 1
        prefix = "../" * depth

    if rel_path == "index.html":
        canonical = f"{DOMAIN}/"
    elif rel_path == "404.html":
        canonical = f"{DOMAIN}/404.html"
    else:
        folder = str(Path(rel_path).parent).replace("\\", "/")
        canonical = f"{DOMAIN}/{folder}/"

    robots_meta = '<meta name="robots" content="noindex, follow">' if noindex else '<meta name="robots" content="index, follow">'
    base_script = ""
    if rel_path == "404.html":
        base_script = (
            '\n  <script>'
            '(function(){var b=document.createElement("base");'
            'b.href=location.hostname.endsWith("github.io")?"/transport-truck-services/":"/";'
            'document.head.appendChild(b);})();'
            '</script>'
        )

    # Desktop & Mobile nav links
    desktop_links = []
    mobile_links = []
    for href, label in NAV_ITEMS:
        current = ' aria-current="page"' if href == active_nav else ""
        full_href = rel(prefix, href)
        desktop_links.append(f'<a class="nav-link" href="{full_href}"{current}>{label}</a>')
        mobile_links.append(f'<li><a href="{full_href}"{current}><span>{label}</span><span aria-hidden="true">→</span></a></li>')

    footer_main_links = "\n".join(
        f'<li><a href="{rel(prefix, href)}">{label}</a></li>' for href, label in NAV_ITEMS
    )
    footer_town_links = "\n".join(
        f'<li><a href="{rel(prefix, "service-areas/" + t["slug"] + "/")}">{t["name"]}, MO</a></li>'
        for t in TOWNS
    )

    schema_json = build_schema(canonical, meta, town_name)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">{base_script}
  <title>{title}</title>
  <meta name="description" content="{meta}">
  {robots_meta}
  <link rel="canonical" href="{canonical}">

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{SHOP_NAME}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{meta}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{DOMAIN}/assets/icons/og-card.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{meta}">
  <meta name="twitter:image" content="{DOMAIN}/assets/icons/og-card.png">
  <meta name="theme-color" content="#0c0c0c">

  <link rel="icon" type="image/svg+xml" href="{prefix}assets/icons/favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="{prefix}assets/icons/favicon-32.png">
  <link rel="apple-touch-icon" sizes="180x180" href="{prefix}assets/icons/apple-touch-icon.png">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Barlow:wght@400;500;600;700&family=IBM+Plex+Mono:wght@500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}assets/css/industrial.css">

  <script type="application/ld+json">
{schema_json}
  </script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to main content</a>
  <div class="hazard-bar" aria-hidden="true"></div>

  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="{rel(prefix, '')}" aria-label="{SHOP_NAME} — Home">
        <span class="brand-mark" aria-hidden="true"><span>TT</span><span>TS</span></span>
        <span class="brand-text">
          <span class="brand-name">Transport Truck <span class="accent">&amp;</span><br>Trailer Services</span>
          <span class="brand-sub">Fleet Repair / Lebanon, MO / 40+ Years</span>
        </span>
      </a>

      <nav class="nav-desktop" aria-label="Main navigation">
        {''.join(desktop_links)}
      </nav>

      <div class="header-actions">
        <a class="header-call" href="{SHOP_TEL}"><span class="call-label">Call </span>{SHOP_PHONE}</a>
        <button class="menu-toggle" type="button" data-menu-toggle aria-expanded="false" aria-controls="mobile-drawer" aria-label="Open menu">
          Menu
        </button>
      </div>
    </div>

    <nav id="mobile-drawer" class="mobile-drawer" data-mobile-drawer aria-label="Mobile navigation">
      <div class="container">
        <ul class="mobile-nav-list">
          {''.join(mobile_links)}
        </ul>
      </div>
    </nav>
  </header>

  <main id="main">
{body_html}
  </main>

  <div class="hazard-bar" aria-hidden="true"></div>

  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <a class="brand" href="{rel(prefix, '')}">
            <span class="brand-mark" aria-hidden="true"><span>TT</span><span>TS</span></span>
            <span class="brand-text">
              <span class="brand-name">Transport Truck <span class="accent">&amp;</span><br>Trailer Services</span>
              <span class="brand-sub">transporttruckservices.com</span>
            </span>
          </a>
          <p class="footer-nap">
            <strong>{SHOP_ADDRESS}</strong><br>
            {SHOP_HOURS_FULL}
          </p>
          <p class="footer-nap">
            <strong>{PLAIN_LIMIT_LINE}</strong>
          </p>
          <div class="btn-row">
            <a class="btn btn-primary" href="{SHOP_TEL}">Call {SHOP_PHONE}</a>
            <a class="btn btn-secondary" href="{rel(prefix, 'contact/')}">Send Fleet Inquiry</a>
          </div>
        </div>

        <div>
          <p class="footer-heading">Shop Pages</p>
          <ul class="footer-links">
            {footer_main_links}
          </ul>
        </div>

        <div>
          <p class="footer-heading">Service Area Towns</p>
          <ul class="footer-links footer-towns">
            {footer_town_links}
          </ul>
        </div>
      </div>

      <div class="footer-bottom">
        <span>&copy; 2026 {SHOP_NAME} &middot; {SHOP_ADDRESS}</span>
        <span>Phone: <a href="{SHOP_TEL}">{SHOP_PHONE}</a> &middot; transporttruckservices.com</span>
      </div>
    </div>
  </footer>

  <div class="mobile-call-bar" role="region" aria-label="Quick contact actions">
    <a class="mcb-call" href="{SHOP_TEL}">Call {SHOP_PHONE}</a>
    <a class="mcb-form" href="{rel(prefix, 'contact/')}">Fleet Inquiry</a>
  </div>

  <script src="{prefix}assets/js/site-config.js"></script>
  <script src="{prefix}assets/js/site.js"></script>
</body>
</html>
"""


def photo_slot(slot_num: int, title: str, detail: str) -> str:
    return f"""
      <div class="photo-slot" role="img" aria-label="Placeholder for real shop photo: {title}">
        <span class="photo-slot-tag">Photo Placeholder 0{slot_num} / Real Shop Photo To Come</span>
        <p class="photo-slot-caption">{detail}</p>
        <p class="photo-slot-note">No stock stand-ins. Real photo of Charlie's shop and bays goes here after the shoot.</p>
      </div>
    """


def plain_limits_band(cta_label: str = f"Call the shop: {SHOP_PHONE}") -> str:
    return f"""
  <section class="section section--yellow" aria-labelledby="limits-heading">
    <div class="container grid-2">
      <div>
        <p class="kicker kicker--ink">Plain Limits</p>
        <h2 id="limits-heading" class="section-h2 section-h2--ink">Shop-based. Straight about it.</h2>
        <p class="lead lead--ink">
          We do not run roadside or emergency breakdown work, and we do not pretend to. What we do is planned,
          repeat fleet and apparatus work, done right in a shop built for volume. That focus is why fleets keep coming back.
        </p>
        <p class="callout-line callout-line--paper">{PLAIN_LIMIT_LINE}</p>
        <div class="btn-row">
          <a class="btn btn-dark" href="{SHOP_TEL}">{cta_label}</a>
        </div>
      </div>

      <div class="card card--paper-darkshadow">
        <span class="badge-mono badge-mono--ink">What We Do &amp; Do Not Do</span>
        <ul class="limits-list">
          <li><span class="mark-no" aria-hidden="true">&times;</span><span>No roadside or emergency breakdown work</span></li>
          <li><span class="mark-no" aria-hidden="true">&times;</span><span>No tow truck, no dedicated service truck</span></li>
          <li><span class="mark-yes" aria-hidden="true">&#10003;</span><span>Weekend drop-off with a note, no locked gates</span></li>
          <li><span class="mark-yes" aria-hidden="true">&#10003;</span><span>Yard calls when it makes sense</span></li>
          <li><span class="mark-yes" aria-hidden="true">&#10003;</span><span>Driver pickup, motel runs, company car loaner</span></li>
        </ul>
      </div>
    </div>
  </section>
"""


def build_home() -> str:
    work_order_rows = "\n".join(
        f"""
        <div class="work-order-row">
          <span class="wo-num">{num}</span>
          <span class="wo-name">{name}</span>
          <p class="wo-desc">{desc}</p>
        </div>"""
        for num, name, desc in SERVICES
    )

    town_cards = "\n".join(
        f"""
        <a class="{t['card_class']}" href="service-areas/{t['slug']}/">
          <div>
            <span class="town-card-eyebrow">{t['eyebrow']}</span>
            <h3>{t['name']}, MO</h3>
            <p>{t['summary']}</p>
          </div>
          <span class="town-card-go">View {t['name']} page &rarr;</span>
        </a>"""
        for t in TOWNS
    )

    return f"""
  <section class="hero" aria-labelledby="home-h1">
    <div class="container hero-grid">
      <div>
        <p class="kicker">Shop-based fleet repair / Lebanon, Missouri</p>
        <h1 id="home-h1" class="display-h1">
          Your fleet.<br>
          <span class="hl">Back on</span><br>
          <span class="outline">the road.</span>
        </h1>
        <p class="lead">
          Transport Truck and Trailer Services keeps 15 to 60 truck fleets rolling within about 50 miles of Lebanon,
          plus fire departments and ambulance districts that cannot find anyone else to work on their rigs.
          Service and flexibility first. No long contracts. We work to your schedule, not the other way around.
        </p>
        <p class="callout-line">{LINE_15_HOME}</p>

        <div class="btn-row">
          <a class="btn btn-primary" href="{SHOP_TEL}">Call the shop: {SHOP_PHONE}</a>
          <a class="btn btn-secondary" href="fleet-service/">Fleet Service</a>
          <a class="btn btn-secondary" href="fire-and-ambulance/">Fire &amp; Ambulance</a>
        </div>

        <div class="meta-strip">
          <div class="meta-pill">40+ years experience</div>
          <div class="meta-pill">4.7 Google rating, about 20 reviews</div>
          <div class="meta-pill">Mon to Fri, 8am to 5pm</div>
          <div class="meta-pill">Weekend drop-off, no locked gates</div>
        </div>
      </div>

      <aside class="ticket" aria-label="Shop summary work order">
        <div class="ticket-bar">
          <span>Work Order</span>
          <span>No. 001 / Fleet</span>
        </div>
        <div class="ticket-body">
          <h2 class="ticket-title">The shop, on paper</h2>
          <p class="ticket-sub">Everything a fleet manager needs before the first call.</p>
          <dl class="ticket-rows">
            <div class="ticket-row">
              <dt>Shop</dt>
              <dd><strong>27081 MO-5</strong>Lebanon, MO 65536</dd>
            </div>
            <div class="ticket-row">
              <dt>Hours</dt>
              <dd><strong>Mon to Fri, 8am to 5pm</strong>Sat and Sun closed</dd>
            </div>
            <div class="ticket-row">
              <dt>Drop-off</dt>
              <dd><strong>Weekends OK, leave a note</strong>No locked gates</dd>
            </div>
            <div class="ticket-row">
              <dt>Best fit</dt>
              <dd><strong>15 to 60 truck fleets</strong>Fire and ambulance</dd>
            </div>
            <div class="ticket-row">
              <dt>Parts</dt>
              <dd><strong>Stocked in house</strong>for quick turnaround</dd>
            </div>
          </dl>
          <div class="ticket-cta">
            <a class="btn btn-dark btn-full" href="{SHOP_TEL}">Call {SHOP_PHONE}</a>
          </div>
          <p class="ticket-domain">transporttruckservices.com</p>
        </div>
      </aside>
    </div>
  </section>

  <section class="stat-strip" aria-label="Shop facts">
    <div class="container stat-grid">
      <div class="stat-cell">
        <div class="stat-value">40+</div>
        <div class="stat-label">Years of experience</div>
      </div>
      <div class="stat-cell">
        <div class="stat-value">15–60</div>
        <div class="stat-label">Truck fleets, our sweet spot</div>
      </div>
      <div class="stat-cell">
        <div class="stat-value">~50 mi</div>
        <div class="stat-label">Fleet radius from Lebanon</div>
      </div>
      <div class="stat-cell">
        <div class="stat-value">4.7 &#9733;</div>
        <div class="stat-label">Google rating, about 20 reviews</div>
      </div>
    </div>
  </section>

  <section class="section section--black" aria-labelledby="home-fleet-h2">
    <div class="container grid-2">
      <div class="card card--yellow-top">
        <span class="badge-mono">01 / Fleet Service</span>
        <h2 id="home-fleet-h2" class="section-h2">Built for fleets, not one-offs.</h2>
        <p>
          Repeat fleet work is the whole point of this shop. If you run 15 to 60 trucks and you are too big for a
          small shop but not big enough to staff your own, this is your bay. {LINE_15_HOME}
        </p>
        <ul class="shop-list">
          <li>Plenty of parking for trucks and trailers waiting on work</li>
          <li>Driver pickup and delivery, motel runs, and a company car loaner when a driver is stuck</li>
          <li>Weekend drop-off with a note, no locked gates</li>
          <li>No long service contracts — earn the next truck, every truck</li>
        </ul>
        <div class="btn-row">
          <a class="btn btn-primary" href="{SHOP_TEL}">Talk fleet: {SHOP_PHONE}</a>
          <a class="btn btn-secondary" href="fleet-service/">See Fleet Service &rarr;</a>
        </div>
      </div>

      <div class="card card--yellow-top">
        <span class="badge-mono">02 / Fire &amp; Ambulance</span>
        <h2 class="section-h2">Fire trucks? We work on them.</h2>
        <p>
          Almost nobody will. Fire departments and ambulance districts across the region have the same problem:
          apparatus that has to be ready, and no local shop willing to touch it. We will, and for fire trucks
          we will go farther than our usual fleet radius.
        </p>
        <ul class="shop-list">
          <li>Apparatus back in service: engine, brakes, suspensions, drive line, hydraulics, welding</li>
          <li>Ambulance units that cannot sit: PM services and repairs planned around readiness</li>
          <li>Parts stocked in house for quick turnaround</li>
          <li>Serving districts around Lebanon and farther out, including Rolla and Jefferson City</li>
        </ul>
        <div class="btn-row">
          <a class="btn btn-primary" href="{SHOP_TEL}">Call about apparatus: {SHOP_PHONE}</a>
          <a class="btn btn-secondary" href="fire-and-ambulance/">Fire &amp; Ambulance &rarr;</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--charcoal" aria-labelledby="home-services-h2">
    <div class="container">
      <p class="kicker">03 / Services</p>
      <h2 id="home-services-h2" class="section-h2">The work order, line by line.</h2>
      <p class="lead">
        Diesel focused, shop based, and stocked. Parts on the shelf in house means less time waiting on a delivery
        truck and more time with your truck earning.
      </p>

      <div class="work-order">
        <div class="work-order-head">
          <span>{SHOP_NAME}</span>
          <span>Service List / 01 to 08</span>
        </div>
        {work_order_rows}
        <div class="work-order-foot">
          <p>Parts stocked in house for quick turnaround.</p>
          <div class="btn-row" style="margin-top:0">
            <a class="btn btn-primary" href="{SHOP_TEL}">Book a bay: {SHOP_PHONE}</a>
            <a class="btn btn-secondary" href="services/">Full Services Page &rarr;</a>
          </div>
        </div>
      </div>

      <div class="secondary-strip">
        <p class="secondary-strip-label">Also in the shop, smaller line</p>
        <ul class="secondary-items">
          <li>Class A and Class C motorhomes</li>
          <li>Boat trailer brake and bearing service</li>
          <li>Race haulers passing through</li>
        </ul>
      </div>
    </div>
  </section>

  {plain_limits_band()}

  <section class="section section--black" aria-labelledby="home-areas-h2">
    <div class="container">
      <p class="kicker">05 / Service Area</p>
      <h2 id="home-areas-h2" class="section-h2">Lebanon based. Regional reach.</h2>
      <p class="lead">
        Fleet work centers on about 50 miles around Lebanon. Fire truck work goes farther, because so few shops
        will take it on. Pick your community below to see how we work with your area.
      </p>

      <div class="town-grid">
        {town_cards}
      </div>

      <div class="btn-row mt-32">
        <a class="btn btn-primary" href="{SHOP_TEL}">Call {SHOP_PHONE}</a>
        <a class="btn btn-secondary" href="service-areas/">All Service Areas &rarr;</a>
        <a class="btn btn-secondary" href="about/">Why Fleets Stay &rarr;</a>
      </div>
    </div>
  </section>

  <section class="section section--charcoal" aria-labelledby="home-contact-h2">
    <div class="container grid-2">
      <div>
        <p class="kicker">06 / Put Your Fleet On The Board</p>
        <h2 id="home-contact-h2" class="section-h2">Put your fleet on the board.</h2>
        <p class="lead">
          Fastest is a phone call during shop hours, Monday to Friday 8am to 5pm. {LINE_15_CALL}
        </p>
        <div class="limit-strip">
          <p>{PLAIN_LIMIT_LINE}</p>
        </div>
      </div>
      <div class="card card--paper">
        <span class="badge-mono badge-mono--ink">Shop Direct</span>
        <h3 class="card-h3">{SHOP_PHONE}</h3>
        <p><strong>{SHOP_ADDRESS}</strong><br>{SHOP_HOURS_FULL}</p>
        <div class="btn-row">
          <a class="btn btn-dark" href="{SHOP_TEL}">Call {SHOP_PHONE}</a>
          <a class="btn btn-outline-ink" href="contact/">Send Fleet Inquiry &rarr;</a>
        </div>
      </div>
    </div>
  </section>
"""


def build_fleet_service() -> str:
    return f"""
  <section class="subhero" aria-labelledby="fleet-h1">
    <div class="container">
      <p class="breadcrumb"><a href="../">Home</a> / <span>Fleet Service</span></p>
      <p class="kicker">01 / Fleet Service — 15 to 60 Truck Fleets</p>
      <h1 id="fleet-h1" class="page-h1">Built for fleets, not one-offs.</h1>
      <p class="lead">
        Repeat fleet work is the whole point of this shop. If you run 15 to 60 trucks within about 50 miles of
        Lebanon and you are too big for a small shop but not big enough to staff your own, this is your bay.
      </p>
      <p class="callout-line">{LINE_15_HOME} {LINE_15_CALL}</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="{SHOP_TEL}">Talk fleet: {SHOP_PHONE}</a>
        <a class="btn btn-secondary" href="../contact/">Send Fleet Inquiry</a>
        <a class="btn btn-secondary" href="../services/">See Services 01–08</a>
      </div>
    </div>
  </section>

  <section class="section section--charcoal">
    <div class="container grid-2">
      <div class="card card--yellow-top">
        <span class="badge-mono">How Fleet Work Runs Here</span>
        <h2 class="section-h2">First call. Hard to say no to.</h2>
        <p>
          We want to be the first number your drivers and dispatch call, and we work hard to never say no.
          Big enough to handle volume, flexible enough to work around your loads, with parts stocked in house
          for quick turnaround.
        </p>
        <ul class="shop-list">
          <li>Plenty of parking for trucks and trailers waiting on work</li>
          <li>Driver pickup and delivery, motel runs, and a company car loaner when a driver is stuck</li>
          <li>Weekend drop-off with a note, no locked gates</li>
          <li>Works to the fleet's schedule, including repairs that need to be right, not pretty</li>
          <li>No long service contracts. Earn the next truck, every truck</li>
          <li>Will go to customer yards to fix things when it makes sense</li>
        </ul>
      </div>

      <div class="stack-20">
        {photo_slot(1, "Shop front, bays, and fleet trucks in for service", "Shop front, bays, and fleet trucks in for service. Real photos of Charlie's shop and crew will go here after the photo shoot.")}

        <div class="card card--paper">
          <span class="badge-mono badge-mono--ink">The Honest Pitch</span>
          <h2 class="section-h2 section-h2--ink">Service, not a price war.</h2>
          <p>
            The big dealer shops in Springfield can sell you a new truck. Keeping your current fleet earning,
            on your schedule, with a shop that picks up your driver and lends him a car, is a different job.
            That is the job we do.
          </p>
          <p>
            Preventive maintenance runs on a rhythm your dispatch can plan around, backed by parts stocked in
            house and zero long service contracts.
          </p>
          <div class="btn-row">
            <a class="btn btn-dark" href="{SHOP_TEL}">Talk fleet: {SHOP_PHONE}</a>
          </div>
        </div>
      </div>
    </div>

    <div class="container">
      <div class="limit-strip">
        <p>{PLAIN_LIMIT_LINE}</p>
      </div>
    </div>
  </section>

  <section class="section section--black" aria-label="Next steps for fleet managers">
    <div class="container grid-3">
      <div class="card">
        <span class="badge-mono badge-mono--dark">Apparatus &amp; Districts</span>
        <h3 class="card-h3">Fire &amp; Ambulance</h3>
        <p>Also maintain fire apparatus or ambulance units? We work on them and schedule around readiness.</p>
        <div class="btn-row">
          <a class="btn btn-secondary" href="../fire-and-ambulance/">Fire &amp; Ambulance &rarr;</a>
        </div>
      </div>
      <div class="card">
        <span class="badge-mono badge-mono--dark">Full Work Order</span>
        <h3 class="card-h3">01 to 08 Services</h3>
        <p>Hydraulics, welding, engine work, tires, brakes, suspensions, drive line, and PM services.</p>
        <div class="btn-row">
          <a class="btn btn-secondary" href="../services/">View Services &rarr;</a>
        </div>
      </div>
      <div class="card">
        <span class="badge-mono badge-mono--dark">Put Your Fleet On The Board</span>
        <h3 class="card-h3">Contact the Shop</h3>
        <p>{LINE_15_CALL} Call during shop hours or send your fleet details online.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="../contact/">Contact Us &rarr;</a>
        </div>
      </div>
    </div>
  </section>
"""


def build_fire_and_ambulance() -> str:
    return f"""
  <section class="subhero" aria-labelledby="fire-h1">
    <div class="container">
      <p class="breadcrumb"><a href="../">Home</a> / <span>Fire &amp; Ambulance</span></p>
      <p class="kicker">02 / Fire Departments &amp; Ambulance Districts</p>
      <h1 id="fire-h1" class="page-h1">Fire trucks? We work on them.</h1>
      <p class="lead">
        Almost nobody will. Fire departments and ambulance districts across the region have the same problem:
        apparatus that has to be ready, and no local shop willing to touch it. We will, and for fire trucks
        we will go farther than our usual fleet radius.
      </p>
      <div class="btn-row">
        <a class="btn btn-primary" href="{SHOP_TEL}">Call about apparatus: {SHOP_PHONE}</a>
        <a class="btn btn-secondary" href="../contact/">Send District Inquiry</a>
        <a class="btn btn-secondary" href="../services/">See Services 01–08</a>
      </div>
    </div>
  </section>

  <section class="section section--charcoal">
    <div class="container grid-3">
      <div class="card card--yellow-top">
        <span class="badge-mono">Fire Departments</span>
        <h2 class="section-h2">Apparatus back in service</h2>
        <p>
          Engine work, brakes, suspensions, drive line, hydraulics, and welding on the trucks your district
          depends on, scheduled around readiness, not around our convenience.
        </p>
        <ul class="shop-list">
          <li>We go farther than our ~50-mile fleet radius for fire trucks</li>
          <li>Districts in Lebanon, Conway, Marshfield, Strafford, Camdenton, Rolla, and Jefferson City</li>
          <li>Will go to customer yards when it makes sense</li>
        </ul>
      </div>

      <div class="card card--yellow-top">
        <span class="badge-mono">Ambulance Districts</span>
        <h2 class="section-h2">Units that cannot sit</h2>
        <p>
          PM services and repairs planned so a unit is down for the shortest time possible, with parts stocked
          in house for quick turnaround.
        </p>
        <ul class="shop-list">
          <li>Readiness scheduling that respects active unit coverage</li>
          <li>Parts stocked in house to cut wait time</li>
          <li>No long service contracts — earn the next unit every time</li>
        </ul>
      </div>

      {photo_slot(2, "A fire truck or ambulance in the bay", "A fire truck or ambulance in the bay. Real photo after the shoot, no stock stand-ins.")}
    </div>

    <div class="container mt-32">
      <div class="card card--paper">
        <span class="badge-mono badge-mono--ink">Farther-Out Districts</span>
        <h3 class="card-h3">Rolla, Jefferson City &amp; Beyond</h3>
        <p>
          For districts farther up I-44 or toward Jefferson City where nobody local will touch fire apparatus,
          call ahead so we can line up bay timing, stocked parts, and driver support before the truck rolls in.
        </p>
        <div class="btn-row">
          <a class="btn btn-dark" href="{SHOP_TEL}">Call about apparatus: {SHOP_PHONE}</a>
          <a class="btn btn-outline-ink" href="../service-areas/rolla-mo/">Rolla Area &rarr;</a>
          <a class="btn btn-outline-ink" href="../service-areas/jefferson-city-mo/">Jefferson City Area &rarr;</a>
        </div>
      </div>

      <div class="limit-strip">
        <p>{PLAIN_LIMIT_LINE}</p>
      </div>
    </div>
  </section>

  <section class="section section--black" aria-label="Related shop pages">
    <div class="container grid-3">
      <div class="card">
        <span class="badge-mono badge-mono--dark">15 to 60 Trucks</span>
        <h3 class="card-h3">Fleet Service</h3>
        <p>Repeat diesel fleet maintenance and repairs built around your schedule.</p>
        <div class="btn-row">
          <a class="btn btn-secondary" href="../fleet-service/">Fleet Service &rarr;</a>
        </div>
      </div>
      <div class="card">
        <span class="badge-mono badge-mono--dark">Line By Line</span>
        <h3 class="card-h3">Shop Services</h3>
        <p>See all eight numbered shop services plus parts stocked in house.</p>
        <div class="btn-row">
          <a class="btn btn-secondary" href="../services/">Services 01–08 &rarr;</a>
        </div>
      </div>
      <div class="card">
        <span class="badge-mono badge-mono--dark">Schedule A Bay</span>
        <h3 class="card-h3">Contact the Shop</h3>
        <p>Call 417-991-6323 Mon to Fri 8am to 5pm, or send district details online.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="../contact/">Contact Us &rarr;</a>
        </div>
      </div>
    </div>
  </section>
"""


def build_services() -> str:
    work_order_rows = "\n".join(
        f"""
        <div class="work-order-row">
          <span class="wo-num">{num}</span>
          <span class="wo-name">{name}</span>
          <p class="wo-desc">{desc}</p>
        </div>"""
        for num, name, desc in SERVICES
    )

    return f"""
  <section class="subhero" aria-labelledby="services-h1">
    <div class="container">
      <p class="breadcrumb"><a href="../">Home</a> / <span>Services</span></p>
      <p class="kicker">03 / Diesel Focused, Shop Based</p>
      <h1 id="services-h1" class="page-h1">The work order, line by line.</h1>
      <p class="lead">
        Diesel focused, shop based, and stocked. Parts on the shelf in house means less time waiting on a delivery
        truck and more time with your truck earning.
      </p>
      <div class="btn-row">
        <a class="btn btn-primary" href="{SHOP_TEL}">Book a bay: {SHOP_PHONE}</a>
        <a class="btn btn-secondary" href="../fleet-service/">Fleet Service</a>
        <a class="btn btn-secondary" href="../fire-and-ambulance/">Fire &amp; Ambulance</a>
      </div>
    </div>
  </section>

  <section class="section section--charcoal">
    <div class="container">
      <div class="work-order" style="margin-top:0">
        <div class="work-order-head">
          <span>{SHOP_NAME}</span>
          <span>Service List / Shop Copy</span>
        </div>
        {work_order_rows}
        <div class="work-order-foot">
          <p>Parts stocked in house for quick turnaround.</p>
          <a class="btn btn-primary" href="{SHOP_TEL}">Book a bay: {SHOP_PHONE}</a>
        </div>
      </div>

      <div class="secondary-strip">
        <p class="secondary-strip-label">Also in the shop, smaller line</p>
        <ul class="secondary-items">
          <li>Class A and Class C motorhomes</li>
          <li>Boat trailer brake and bearing service</li>
          <li>Race haulers passing through</li>
        </ul>
      </div>
    </div>
  </section>

  {plain_limits_band(f"Call the shop: {SHOP_PHONE}")}

  <section class="section section--black" aria-label="Next steps">
    <div class="container grid-3">
      <div class="card">
        <span class="badge-mono badge-mono--dark">15 to 60 Truck Fleets</span>
        <h3 class="card-h3">Fleet Service</h3>
        <p>{LINE_15_HOME} See how repeat fleet scheduling, parking, and driver support work here.</p>
        <div class="btn-row">
          <a class="btn btn-secondary" href="../fleet-service/">Fleet Service &rarr;</a>
        </div>
      </div>
      <div class="card">
        <span class="badge-mono badge-mono--dark">Apparatus Ready</span>
        <h3 class="card-h3">Fire &amp; Ambulance</h3>
        <p>Fire trucks and ambulance district units scheduled around readiness.</p>
        <div class="btn-row">
          <a class="btn btn-secondary" href="../fire-and-ambulance/">Fire &amp; Ambulance &rarr;</a>
        </div>
      </div>
      <div class="card">
        <span class="badge-mono badge-mono--dark">Get On The Board</span>
        <h3 class="card-h3">Contact the Shop</h3>
        <p>Call {SHOP_PHONE} Mon to Fri 8am to 5pm or send a fleet inquiry online.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="../contact/">Contact Us &rarr;</a>
        </div>
      </div>
    </div>
  </section>
"""


def build_about() -> str:
    return f"""
  <section class="subhero" aria-labelledby="about-h1">
    <div class="container">
      <p class="breadcrumb"><a href="../">Home</a> / <span>About / Why Us</span></p>
      <p class="kicker">04 / About / Why Us</p>
      <h1 id="about-h1" class="page-h1">40 years of figuring it out.</h1>
      <p class="lead">
        Over 40 years of experience, a 4.7 Google rating across about 20 reviews, and a simple rule:
        be the shop fleets call first, then earn it again on the next truck.
      </p>
      <div class="btn-row">
        <a class="btn btn-primary" href="{SHOP_TEL}">Call the shop: {SHOP_PHONE}</a>
        <a class="btn btn-secondary" href="../fleet-service/">Fleet Service</a>
        <a class="btn btn-secondary" href="../contact/">Contact Us</a>
      </div>
    </div>
  </section>

  <section class="section section--charcoal">
    <div class="container grid-2">
      <div class="stack-20">
        {photo_slot(3, "Charlie and the crew at work in the bays", "Charlie and the crew at work in the bays. Real people, real shop, after the photo shoot.")}

        <div class="card card--paper">
          <span class="badge-mono badge-mono--ink">On The Record</span>
          <h2 class="section-h2 section-h2--ink">4.7 stars, about 20 reviews.</h2>
          <p>
            That is the Google rating as it stands — 4.7 stars with about 20 reviews. No invented quotes and no
            cherry-picked review text on this page. Call the shop, talk to Charlie, and judge the fit for your
            fleet yourself.
          </p>
          <div class="btn-row">
            <a class="btn btn-dark" href="{SHOP_TEL}">Call {SHOP_PHONE}</a>
          </div>
        </div>
      </div>

      <div class="card card--yellow-top">
        <span class="badge-mono">Why Fleets Stay</span>
        <h2 class="section-h2">Flexible beats franchise.</h2>
        <p>
          Dealer shops work on dealer terms. We work on yours: your schedule, your drivers looked after,
          your trucks parked in a lot with room to spare, and a straight answer on what a repair needs and
          what it does not.
        </p>
        <ul class="shop-list">
          <li><strong>Volume ready:</strong> sized for 15 to 60 truck fleets, not just the truck in front of us</li>
          <li><strong>Parts in house:</strong> stocked on the shelf for quick turnaround</li>
          <li><strong>No long contracts:</strong> the work keeps you, not paperwork</li>
          <li><strong>Never say no attitude:</strong> if it rolls and it matters to your fleet, we will figure it out</li>
        </ul>
        <p class="callout-line">{LINE_15_HOME}</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="{SHOP_TEL}">Talk fleet: {SHOP_PHONE}</a>
          <a class="btn btn-secondary" href="../services/">See Services 01–08</a>
        </div>
      </div>
    </div>

    <div class="container">
      <div class="limit-strip">
        <p>{PLAIN_LIMIT_LINE}</p>
      </div>
    </div>
  </section>
"""


def build_service_areas_index() -> str:
    local_cards = "\n".join(
        f"""
        <a class="{t['card_class']}" href="{t['slug']}/">
          <div>
            <span class="town-card-eyebrow">{t['eyebrow']}</span>
            <h3>{t['name']}, MO</h3>
            <p>{t['summary']}</p>
          </div>
          <span class="town-card-go">Open {t['name']} page &rarr;</span>
        </a>"""
        for t in TOWNS if not t["farther"]
    )
    far_cards = "\n".join(
        f"""
        <a class="{t['card_class']}" href="{t['slug']}/">
          <div>
            <span class="town-card-eyebrow">{t['eyebrow']}</span>
            <h3>{t['name']}, MO</h3>
            <p>{t['summary']}</p>
          </div>
          <span class="town-card-go">Open {t['name']} page &rarr;</span>
        </a>"""
        for t in TOWNS if t["farther"]
    )

    return f"""
  <section class="subhero" aria-labelledby="areas-h1">
    <div class="container">
      <p class="breadcrumb"><a href="../">Home</a> / <span>Service Areas</span></p>
      <p class="kicker">05 / Service Area</p>
      <h1 id="areas-h1" class="page-h1">Lebanon based. Regional reach.</h1>
      <p class="lead">
        Fleet work centers on about 50 miles around Lebanon for 15 to 60 truck fleets. Fire truck work goes
        farther, because so few shops will take it on. Every community below has its own page so fleet managers
        and district chiefs can see straight up how we work for their area.
      </p>
      <div class="btn-row">
        <a class="btn btn-primary" href="{SHOP_TEL}">Call {SHOP_PHONE}</a>
        <a class="btn btn-secondary" href="../fleet-service/">Fleet Service</a>
        <a class="btn btn-secondary" href="../fire-and-ambulance/">Fire &amp; Ambulance</a>
      </div>
    </div>
  </section>

  <section class="section section--charcoal" aria-labelledby="core-area-h2">
    <div class="container">
      <p class="kicker">Core Fleet Radius (~50 Miles Of Lebanon)</p>
      <h2 id="core-area-h2" class="section-h2">15 to 60 truck fleets &amp; local districts</h2>
      <div class="town-grid">
        {local_cards}
      </div>
    </div>
  </section>

  <section class="section section--black" aria-labelledby="far-area-h2">
    <div class="container">
      <p class="kicker">Farther Out — Planned Trips</p>
      <h2 id="far-area-h2" class="section-h2">Fire, ambulance &amp; larger fleets</h2>
      <p class="lead">
        Rolla and Jefferson City are farther out, so we frame them honestly: not everyday one-off work,
        but fire apparatus, ambulances, and larger fleets where a planned trip to 27081 MO-5 in Lebanon
        beats waiting on a dealer.
      </p>
      <div class="grid-2 mt-24">
        {far_cards}
      </div>

      <p class="callout-line mt-32">
        Running a fleet near one of these towns, or a fire district farther out with apparatus nobody will work on?
        Call and ask. If we can help, we will say so plainly.
      </p>

      <div class="limit-strip">
        <p>{PLAIN_LIMIT_LINE}</p>
      </div>

      <div class="btn-row mt-24">
        <a class="btn btn-primary" href="{SHOP_TEL}">Call {SHOP_PHONE}</a>
        <a class="btn btn-secondary" href="../contact/">Send Fleet Inquiry &rarr;</a>
      </div>
    </div>
  </section>
"""


def build_town_page(town: dict) -> str:
    tags_html = "".join(f'<span class="tag-chip">{tag}</span>' for tag in town["tags"])
    points_html = "".join(f"<li>{pt}</li>" for pt in town["points"])
    other_towns = "".join(
        f'<a class="btn btn-secondary" href="../{t["slug"]}/">{t["name"]}, MO</a>'
        for t in TOWNS if t["slug"] != town["slug"]
    )

    return f"""
  <section class="subhero" aria-labelledby="town-h1">
    <div class="container">
      <p class="breadcrumb">
        <a href="../../">Home</a> /
        <a href="../">Service Areas</a> /
        <span>{town['name']}, MO</span>
      </p>
      <p class="kicker">{town['eyebrow']}</p>
      <h1 id="town-h1" class="page-h1">{town['h1']}</h1>
      <p class="lead">{town['paragraph']}</p>
      <div class="tag-row">{tags_html}</div>
      <div class="btn-row">
        <a class="btn btn-primary" href="{SHOP_TEL}">Call {SHOP_PHONE}</a>
        <a class="btn btn-secondary" href="../../contact/">Send Fleet Inquiry</a>
        <a class="btn btn-secondary" href="../../fleet-service/">Fleet Service</a>
      </div>
    </div>
  </section>

  <section class="section section--charcoal">
    <div class="container grid-2">
      <div class="card card--yellow-top">
        <span class="badge-mono">How We Work For {town['name']}</span>
        <h2 class="section-h2">Straight shop work in Lebanon.</h2>
        <p>{town['extra']}</p>
        <ul class="shop-list">
          {points_html}
        </ul>
      </div>

      <aside class="ticket" aria-label="Shop information">
        <div class="ticket-bar">
          <span>Shop Work Order</span>
          <span>{town['name']}, MO</span>
        </div>
        <div class="ticket-body">
          <h2 class="ticket-title">27081 MO-5, Lebanon</h2>
          <p class="ticket-sub">All work is performed at our Lebanon shop, built for volume and repeat fleet service.</p>
          <dl class="ticket-rows">
            <div class="ticket-row">
              <dt>Phone</dt>
              <dd><strong><a href="{SHOP_TEL}">{SHOP_PHONE}</a></strong>Shop direct line</dd>
            </div>
            <div class="ticket-row">
              <dt>Hours</dt>
              <dd><strong>Mon to Fri, 8am to 5pm</strong>Saturday and Sunday closed</dd>
            </div>
            <div class="ticket-row">
              <dt>Drop-off</dt>
              <dd><strong>Weekend drop-off with a note</strong>No locked gates</dd>
            </div>
            <div class="ticket-row">
              <dt>Best fit</dt>
              <dd><strong>{'Fire, ambulance & larger fleets' if town['farther'] else '15 to 60 truck fleets'}</strong>{'Planned trips — call ahead' if town['farther'] else 'Fire & ambulance welcome'}</dd>
            </div>
          </dl>
          <div class="ticket-cta">
            <a class="btn btn-dark btn-full" href="{SHOP_TEL}">Call {SHOP_PHONE}</a>
          </div>
          <p class="ticket-domain">transporttruckservices.com</p>
        </div>
      </aside>
    </div>

    <div class="container">
      <div class="limit-strip">
        <p>{PLAIN_LIMIT_LINE}</p>
      </div>
      <div class="btn-row mt-24">
        <a class="btn btn-primary" href="{SHOP_TEL}">Call {SHOP_PHONE}</a>
        <a class="btn btn-secondary" href="../">&larr; All Service Areas</a>
        <a class="btn btn-secondary" href="../../fleet-service/">Fleet Service</a>
        <a class="btn btn-secondary" href="../../fire-and-ambulance/">Fire &amp; Ambulance</a>
        <a class="btn btn-secondary" href="../../contact/">Contact the Shop</a>
      </div>
    </div>
  </section>

  <section class="section section--black" aria-label="Other communities served">
    <div class="container">
      <p class="kicker">Other Communities Served</p>
      <div class="btn-row" style="margin-top:12px">
        {other_towns}
      </div>
    </div>
  </section>
"""


def build_contact() -> str:
    return f"""
  <section class="subhero" aria-labelledby="contact-h1">
    <div class="container">
      <p class="breadcrumb"><a href="../">Home</a> / <span>Contact</span></p>
      <p class="kicker">06 / Contact The Shop</p>
      <h1 id="contact-h1" class="page-h1">Put your fleet on the board.</h1>
      <p class="lead">
        Fastest is a phone call during shop hours, Monday to Friday 8am to 5pm. Fleet managers, business owners,
        and fire and ambulance district personnel: tell us what you run and what you need, and we will talk
        straight about fit and timing.
      </p>
      <p class="callout-line">{LINE_15_CALL}</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="{SHOP_TEL}">Call {SHOP_PHONE}</a>
        <a class="btn btn-secondary" href="#fleet-inquiry">Jump to Fleet Form</a>
      </div>
    </div>
  </section>

  <section class="section section--charcoal">
    <div class="container grid-2">
      <div class="stack-20">
        <div class="info-list">
          <div class="info-box">
            <p class="info-box-label">Call First</p>
            <p class="info-box-val"><a href="{SHOP_TEL}">{SHOP_PHONE}</a></p>
            <p class="info-box-sub">Shop phone, Monday to Friday 8am to 5pm</p>
          </div>
          <div class="info-box">
            <p class="info-box-label">Shop Address</p>
            <p class="info-box-val">{SHOP_NAME}</p>
            <p class="info-box-sub">{SHOP_ADDRESS}</p>
          </div>
          <div class="info-box">
            <p class="info-box-label">Hours &amp; Weekend Drop-off</p>
            <p class="info-box-val">Mon to Fri, 8am to 5pm</p>
            <p class="info-box-sub">Saturday and Sunday closed. Weekend drop-off with a note, no locked gates.</p>
          </div>
          <div class="info-box">
            <p class="info-box-label">Website</p>
            <p class="info-box-val">transporttruckservices.com</p>
            <p class="info-box-sub">Best fit: 15 to 60 truck fleets, fire departments, and ambulance districts.</p>
          </div>
        </div>

        <div class="limit-strip" style="margin-top:0">
          <p>{PLAIN_LIMIT_LINE}</p>
        </div>

        {photo_slot(4, "Shop exterior and the parking lot fleets drop into, weekends included", "Shop exterior and the parking lot fleets drop into, weekends included.")}
      </div>

      <div id="fleet-inquiry" class="inquiry-card">
        <span class="badge-mono badge-mono--ink">Fleet Inquiry</span>
        <h2 class="section-h2 section-h2--ink">Tell us about your fleet.</h2>
        <p class="lead lead--ink" style="margin-top:8px; font-size:1rem;">
          Fill out the details below and we will follow up during shop hours, Monday to Friday 8am to 5pm.
          Need us sooner? Call <a href="{SHOP_TEL}"><strong>{SHOP_PHONE}</strong></a>.
        </p>

        <form class="form-grid" data-fleet-form novalidate>
          <!-- Honeypot spam trap -->
          <div class="hp-field" aria-hidden="true">
            <label for="website_url">Leave this field blank</label>
            <input id="website_url" name="_honey" type="text" tabindex="-1" autocomplete="off">
          </div>

          <div class="field">
            <label for="f-name">Your name <span class="req" aria-hidden="true">*</span></label>
            <input id="f-name" name="name" type="text" required autocomplete="name" placeholder="Fleet manager, owner, chief">
          </div>

          <div class="field">
            <label for="f-company">Company / fleet / district <span class="req" aria-hidden="true">*</span></label>
            <input id="f-company" name="company" type="text" required autocomplete="organization" placeholder="Fleet or department name">
          </div>

          <div class="field">
            <label for="f-phone">Phone <span class="req" aria-hidden="true">*</span></label>
            <input id="f-phone" name="phone" type="tel" required autocomplete="tel" placeholder="Best number to reach you">
          </div>

          <div class="field">
            <label for="f-email">Email</label>
            <input id="f-email" name="email" type="email" autocomplete="email" placeholder="you@company.com">
          </div>

          <div class="field">
            <label for="f-fleet-size">Fleet size</label>
            <select id="f-fleet-size" name="fleet_size">
              <option value="15 trucks">15 trucks</option>
              <option value="16 to 30">16 to 30 trucks</option>
              <option value="31 to 60">31 to 60 trucks</option>
              <option value="More than 60">More than 60 trucks</option>
              <option value="Fire department">Fire department</option>
              <option value="Ambulance district">Ambulance district</option>
              <option value="Motorhome / boat trailer / race hauler">Motorhome / boat trailer / race hauler</option>
              <option value="Something else">Something else</option>
            </select>
          </div>

          <div class="field">
            <label for="f-town">Town (home base)</label>
            <input id="f-town" name="town" type="text" autocomplete="address-level2" placeholder="Lebanon, Marshfield, Rolla...">
          </div>

          <div class="field">
            <label for="f-message">What do you need?</label>
            <textarea id="f-message" name="message" placeholder="Trucks, trailers, apparatus, PM schedule, or repairs that keep piling up..."></textarea>
          </div>

          <div class="field">
            <fieldset>
              <legend>Preferred contact</legend>
              <div class="radio-row">
                <label class="radio-opt">
                  <input type="radio" name="preferred_contact" value="Phone" checked>
                  <span>Phone</span>
                </label>
                <label class="radio-opt">
                  <input type="radio" name="preferred_contact" value="Email">
                  <span>Email</span>
                </label>
              </div>
            </fieldset>
          </div>

          <div>
            <button class="btn btn-dark btn-full" type="submit">Send fleet inquiry</button>
          </div>

          <div class="form-status" data-form-status role="status" aria-live="polite" tabindex="-1"></div>
        </form>
      </div>
    </div>
  </section>
"""


def build_404() -> str:
    return f"""
  <section class="subhero" aria-labelledby="err-h1">
    <div class="container">
      <p class="kicker">Error 404 / Page Not Found</p>
      <h1 id="err-h1" class="page-h1">That bay is empty.</h1>
      <p class="lead">
        The page you followed is not here. If you need fleet, fire apparatus, or ambulance shop work in Lebanon,
        call us directly or head back to the main board.
      </p>
      <div class="btn-row">
        <a class="btn btn-primary" href="{SHOP_TEL}">Call {SHOP_PHONE}</a>
        <a class="btn btn-secondary" href="./">Back to Home</a>
        <a class="btn btn-secondary" href="fleet-service/">Fleet Service</a>
        <a class="btn btn-secondary" href="contact/">Contact the Shop</a>
      </div>
      <div class="limit-strip">
        <p>{PLAIN_LIMIT_LINE}</p>
      </div>
    </div>
  </section>
"""


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    pages = [
        (
            "index.html",
            "Fleet Truck Repair in Lebanon, MO | Transport Truck and Trailer Services",
            "Shop-based repair for 15 to 60 truck fleets, fire departments, and ambulance districts near Lebanon, MO. Call 417-991-6323, Mon to Fri 8am to 5pm.",
            "",
            build_home(),
            None,
            False,
        ),
        (
            "fleet-service/index.html",
            "Fleet Service for 15 to 60 Truck Fleets | Lebanon, MO",
            "Repeat diesel fleet service with PM programs, driver pickup, weekend drop-off, and no long contracts. Running 15 trucks? Call 417-991-6323.",
            "fleet-service/",
            build_fleet_service(),
            None,
            False,
        ),
        (
            "fire-and-ambulance/index.html",
            "Fire Truck Repair and Ambulance Service | Lebanon, MO",
            "Apparatus and ambulance repair scheduled around readiness. We work on fire trucks and travel farther for districts. Call 417-991-6323.",
            "fire-and-ambulance/",
            build_fire_and_ambulance(),
            None,
            False,
        ),
        (
            "services/index.html",
            "Truck and Trailer Services | Hydraulics, Welding, Engine, Brakes, PM",
            "Hydraulics, welding, engine work, tires, brakes, suspensions, drive line, and PM services, parts stocked in house. Shop-based in Lebanon, MO.",
            "services/",
            build_services(),
            None,
            False,
        ),
        (
            "about/index.html",
            "About Transport Truck and Trailer Services | 40+ Years in Lebanon, MO",
            "Over 40 years of experience and a 4.7 Google rating. Flexible fleet and apparatus repair, no long contracts. Call 417-991-6323.",
            "about/",
            build_about(),
            None,
            False,
        ),
        (
            "service-areas/index.html",
            "Service Areas | Fleet Truck Repair Near Lebanon, MO",
            "Fleet, fire, and ambulance repair for Lebanon, Conway, Marshfield, Strafford, Camdenton, Rolla, and Jefferson City area fleets and districts.",
            "service-areas/",
            build_service_areas_index(),
            None,
            False,
        ),
        (
            "contact/index.html",
            "Contact the Shop | Transport Truck and Trailer Services",
            "Call 417-991-6323 Mon to Fri 8am to 5pm, or send a fleet inquiry. 27081 MO-5, Lebanon, MO 65536. Weekend drop-off, no locked gates.",
            "contact/",
            build_contact(),
            None,
            False,
        ),
    ]

    for t in TOWNS:
        pages.append(
            (
                f"service-areas/{t['slug']}/index.html",
                t["title"],
                t["meta"],
                "service-areas/",
                build_town_page(t),
                t["name"],
                False,
            )
        )

    # 404 page (excluded from sitemap)
    pages.append(
        (
            "404.html",
            "Page Not Found | Transport Truck and Trailer Services",
            "Page not found on Transport Truck and Trailer Services. Call 417-991-6323 Mon to Fri 8am to 5pm.",
            "",
            build_404(),
            None,
            True,
        )
    )

    sitemap_urls = []
    for rel_path, title, meta, active_nav, body_html, town_name, noindex in pages:
        html = render_page(
            rel_path=rel_path,
            title=title,
            meta=meta,
            active_nav=active_nav,
            body_html=body_html,
            town_name=town_name,
            noindex=noindex,
        )
        write_text(ROOT / rel_path, html)
        if not noindex:
            if rel_path == "index.html":
                sitemap_urls.append(f"{DOMAIN}/")
            else:
                folder = str(Path(rel_path).parent).replace("\\", "/")
                sitemap_urls.append(f"{DOMAIN}/{folder}/")

    sitemap_entries = "\n".join(
        f"  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-14</lastmod>\n  </url>"
        for u in sitemap_urls
    )
    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{sitemap_entries}\n"
        "</urlset>\n"
    )
    write_text(ROOT / "sitemap.xml", sitemap_xml)

    robots_txt = (
        "User-agent: *\n"
        "Allow: /\n\n"
        f"Sitemap: {DOMAIN}/sitemap.xml\n"
    )
    write_text(ROOT / "robots.txt", robots_txt)
    write_text(ROOT / ".nojekyll", "")
    write_text(ROOT / "CNAME.example", "transporttruckservices.com\n")

    print(f"Built {len(pages)} HTML files ({len(sitemap_urls)} indexable pages + 404.html) successfully.")


if __name__ == "__main__":
    main()
