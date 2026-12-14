# Launch, DNS Cutover, Form Destination & Real Photo Swap Guide

## 1. Publishing to `transporttruckservices.com` (Owner Action #1)
The current `transporttruckservices.com` site is a 2018 one-page GoDaddy Website Builder site (verified via `sitemap.website.xml` — only `/` exists, so no old subpage URLs break).

### Option A: Point GoDaddy DNS to GitHub Pages (Fastest, Free HTTPS)
1. Rename `CNAME.example` → `CNAME` (containing `transporttruckservices.com`) and push to the `main` branch.
2. In the GitHub repo **Settings → Pages → Custom domain**, enter `transporttruckservices.com` and enable **Enforce HTTPS**.
3. In GoDaddy DNS for `transporttruckservices.com`, replace the old Website Builder A/CNAME records with GitHub Pages records:
   - **A** `@` → `185.199.108.153`
   - **A** `@` → `185.199.109.153`
   - **A** `@` → `185.199.110.153`
   - **A** `@` → `185.199.111.153`
   - **CNAME** `www` → `jacketnationsports.github.io`
4. Wait 10–30 minutes for DNS + GitHub SSL provisioning, then verify `https://transporttruckservices.com/` and `https://www.transporttruckservices.com/`.

### Option B: Upload Static Folder to Cloudflare Pages, Netlify, or Standard Hosting
- Upload the entire project root (`index.html`, `fleet-service/`, `fire-and-ambulance/`, `services/`, `about/`, `service-areas/`, `contact/`, `assets/`, `404.html`, `sitemap.xml`, `robots.txt`).
- Zero build step or server runtime required — pure static HTML/CSS/JS.

---

## 2. Setting the Fleet Inquiry Form Destination (Owner Action #3)
No page redesign is needed. Edit **one file**: `assets/js/site-config.js`.

### Option A: Direct Email Delivery via FormSubmit (Zero Account Needed)
```js
window.TTTS_CONFIG = {
  provider: "formsubmit",
  recipientEmail: "CONFIRMED_SHOP_INBOX@example.com",
  endpoint: "",
  confirmationMessage:
    "Got it. We will get back to you during shop hours, Monday to Friday 8am to 5pm. Need us sooner? Call 417-991-6323.",
  shopPhoneDisplay: "417-991-6323",
  shopPhoneHref: "tel:+14179916323"
};
```
After updating and pushing, submit one test inquiry on `/contact/` and click FormSubmit's one-time activation link in the confirmed inbox. FormSubmit also sends the automatic email confirmation (`_autoresponse`) to any lead who fills out their email address.

### Option B: Formspree / Cloudflare Worker / Webhook
```js
window.TTTS_CONFIG = {
  provider: "endpoint",
  recipientEmail: "",
  endpoint: "https://formspree.io/f/YOUR_FORM_ID",
  confirmationMessage:
    "Got it. We will get back to you during shop hours, Monday to Friday 8am to 5pm. Need us sooner? Call 417-991-6323.",
  shopPhoneDisplay: "417-991-6323",
  shopPhoneHref: "tel:+14179916323"
};
```

---

## 3. Swapping Real Shop Photos After the Shoot (Owner Action #4)
Four labeled placeholder slots are built into the site (zero stock photos used):
1. **Slot 01 (`/fleet-service/`):** Shop front, bays, and fleet trucks in for service.
2. **Slot 02 (`/fire-and-ambulance/`):** A fire truck or ambulance in the bay.
3. **Slot 03 (`/about/`):** Charlie and the crew at work in the bays.
4. **Slot 04 (`/contact/`):** Shop exterior and the parking lot fleets drop into, weekends included.
5. **Open Graph Social Card (`assets/icons/og-card.png`):** Replace with a compressed 1200×630 real shop exterior photo once available.

Compress all real photos to WebP/JPEG under ~180 KB, save them in `assets/images/`, update `scripts/build_site.py`, and re-run `python3 scripts/build_site.py && python3 scripts/audit_site.py`.
