/* ==========================================================================
   Transport Truck and Trailer Services — Form & Site Configuration
   Change the fleet inquiry destination here without editing any HTML or CSS.
   ========================================================================== */
window.TTTS_CONFIG = {
  // Provider options:
  //   "formsubmit"  -> posts JSON to https://formsubmit.co/ajax/<recipientEmail>
  //   "endpoint"    -> posts JSON to any custom HTTPS endpoint (Formspree, Cloudflare Worker, Make, Zapier)
  provider: "endpoint",

  // OWNER ACTION: Confirm the final shop email inbox (or Formspree/Worker URL)
  // and update endpoint/recipientEmail below. No page redesign required.
  // Example FormSubmit setup once inbox is confirmed:
  //   provider: "formsubmit",
  //   recipientEmail: "confirmed-inbox@example.com",
  // Example Formspree / custom webhook setup:
  //   provider: "endpoint",
  //   endpoint: "https://formspree.io/f/YOUR_FORM_ID",
  recipientEmail: "",
  endpoint: "",

  // Confirmation text shown on screen (exact Developer Pack copy)
  confirmationMessage:
    "Got it. We will get back to you during shop hours, Monday to Friday 8am to 5pm. Need us sooner? Call 417-991-6323.",

  // Shop contact fallback
  shopPhoneDisplay: "417-991-6323",
  shopPhoneHref: "tel:+14179916323"
};
