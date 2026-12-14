#!/usr/bin/env python3
"""
Automated verification audit for Transport Truck and Trailer Services (Developer Pack).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

INDEXABLE_PAGES = [
    "index.html",
    "fleet-service/index.html",
    "fire-and-ambulance/index.html",
    "services/index.html",
    "about/index.html",
    "service-areas/index.html",
    "service-areas/lebanon-mo/index.html",
    "service-areas/conway-mo/index.html",
    "service-areas/marshfield-mo/index.html",
    "service-areas/strafford-mo/index.html",
    "service-areas/camdenton-mo/index.html",
    "service-areas/rolla-mo/index.html",
    "service-areas/jefferson-city-mo/index.html",
    "contact/index.html",
]

ALL_HTML = INDEXABLE_PAGES + ["404.html"]
FORBIDDEN_SEO_TERMS = ["roadside", "emergency", "towing", "tow truck", "24/7", "24-7"]
PLAIN_LIMIT = "Shop-based work at 27081 MO-5 in Lebanon. No roadside or emergency breakdown work, no tow truck."

errors: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        errors.append(msg)


def main() -> None:
    titles = set()
    metas = set()
    inbound_targets = set()

    for rel in ALL_HTML:
        p = ROOT / rel
        check(p.exists(), f"Missing file: {rel}")
        if not p.exists():
            continue
        html = p.read_text(encoding="utf-8")

        # 1. Exactly one H1
        h1s = re.findall(r"<h1\b[^>]*>(.*?)</h1>", html, re.S | re.I)
        check(len(h1s) == 1, f"{rel}: expected 1 H1, found {len(h1s)}")

        # 2. Title & Meta description
        m_title = re.search(r"<title>(.*?)</title>", html, re.S)
        m_meta = re.search(r'<meta name="description" content="(.*?)">', html, re.S)
        check(bool(m_title), f"{rel}: missing <title>")
        check(bool(m_meta), f"{rel}: missing meta description")
        title_txt = m_title.group(1) if m_title else ""
        meta_txt = m_meta.group(1) if m_meta else ""
        if rel != "404.html":
            check(title_txt not in titles, f"{rel}: duplicate title: {title_txt}")
            check(meta_txt not in metas, f"{rel}: duplicate meta: {meta_txt}")
            titles.add(title_txt)
            metas.add(meta_txt)

        # 3. No forbidden terms in title, meta, alt, aria-label, or schema
        m_schema = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
        check(bool(m_schema), f"{rel}: missing JSON-LD schema")
        schema_txt = m_schema.group(1) if m_schema else ""
        if schema_txt:
            try:
                parsed = json.loads(schema_txt)
                check(parsed.get("telephone") == "+1-417-991-6323", f"{rel}: schema phone mismatch")
            except Exception as exc:
                errors.append(f"{rel}: invalid JSON-LD: {exc}")

        alts = " ".join(re.findall(r'(?:alt|aria-label)="([^"]*)"', html))
        seo_surface = f"{title_txt} {meta_txt} {alts} {schema_txt}".lower()
        for term in FORBIDDEN_SEO_TERMS:
            check(term not in seo_surface, f"{rel}: forbidden SEO/schema term '{term}' found")

        # 4. No 40 to 60 or 40-60 anywhere
        check(not re.search(r"\b40\s*(?:to|-|–)\s*60\b", html, re.I), f"{rel}: found old '40 to 60' fleet copy")

        # 5. No draft / not live anywhere
        check("draft" not in html.lower(), f"{rel}: found 'draft' text")
        check("not live" not in html.lower(), f"{rel}: found 'not live' text")

        # 6. Only shop phone allowed in tel: links or 10-digit numbers
        tels = re.findall(r'href="(tel:[^"]+)"', html)
        check(len(tels) >= 3, f"{rel}: expected at least 3 tel: call buttons, found {len(tels)}")
        for t in tels:
            check(t == "tel:+14179916323", f"{rel}: unexpected tel link {t}")

        phones = set(re.findall(r"\b\d{3}[-.\s]\d{3}[-.\s]\d{4}\b", html))
        for ph in phones:
            check(ph == "417-991-6323", f"{rel}: unexpected phone number found: {ph}")

        # 7. Plain limit line present
        check(PLAIN_LIMIT in html, f"{rel}: missing exact plain limit line")

        # 8. Internal links check
        hrefs = re.findall(r'href="([^"]+)"', html)
        base_dir = p.parent
        for h in hrefs:
            if h.startswith(("http://", "https://", "tel:", "mailto:", "#")):
                continue
            clean = h.split("#")[0].split("?")[0]
            if not clean:
                continue
            target = (base_dir / clean).resolve()
            if target.is_dir():
                target = target / "index.html"
            check(target.exists(), f"{rel}: broken internal link '{h}' -> {target}")
            if target.exists() and target.suffix == ".html":
                try:
                    inbound_targets.add(str(target.relative_to(ROOT)))
                except ValueError:
                    pass

    # 9. Check both 15-truck lines across site
    home_html = (ROOT / "index.html").read_text(encoding="utf-8")
    fleet_html = (ROOT / "fleet-service/index.html").read_text(encoding="utf-8")
    contact_html = (ROOT / "contact/index.html").read_text(encoding="utf-8")
    check("Running 15 trucks? You are not too small for this shop." in home_html, "Home missing 15-truck line 1")
    check("Running 15 trucks? You are not too small for this shop." in fleet_html, "Fleet Service missing 15-truck line 1")
    check("Running 15 trucks? Call. That is a fleet to us." in contact_html, "Contact missing 15-truck line 2")

    # 10. Check contact form fields in exact order
    expected_fields = ['name="name"', 'name="company"', 'name="phone"', 'name="email"', 'name="fleet_size"', 'name="town"', 'name="message"', 'name="preferred_contact"']
    positions = [contact_html.find(f) for f in expected_fields]
    check(all(pos > -1 for pos in positions), f"Contact form missing required fields: {positions}")
    check(positions == sorted(positions), f"Contact form fields out of order: {positions}")
    check('<option value="15 trucks">15 trucks</option>' in contact_html, "Contact form missing explicit 15 trucks option")
    check('name="_honey"' in contact_html, "Contact form missing honeypot field")
    check("Send fleet inquiry" in contact_html, "Contact form missing exact submit button text")

    # 11. Zero orphan pages among the 14 indexable pages
    for page in INDEXABLE_PAGES:
        check(page in inbound_targets, f"Orphan page detected (no inbound internal links): {page}")

    # 12. Check sitemap.xml has all 14 URLs
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    loc_count = len(re.findall(r"<loc>", sitemap))
    check(loc_count == 14, f"sitemap.xml should have 14 URLs, found {loc_count}")

    if errors:
        print("AUDIT FAILED:")
        for e in errors:
            print("  FAIL:", e)
        sys.exit(1)
    else:
        print(f"AUDIT PASSED: All {len(INDEXABLE_PAGES)} indexable pages + 404.html passed every check!")
        print(f"  - Unique titles: {len(titles)}/14")
        print(f"  - Unique meta descriptions: {len(metas)}/14")
        print(f"  - All internal links verified, 0 broken links, 0 orphan pages")
        print(f"  - Phone 417-991-6323 only, 0 personal mobile numbers, 0 '40 to 60', 0 'draft', 0 forbidden SEO/schema terms")


if __name__ == "__main__":
    main()
