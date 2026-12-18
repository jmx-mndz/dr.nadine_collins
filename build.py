# -*- coding: utf-8 -*-
"""Builds the static pages for the Dr. Nadine Collins website.
Edit the settings below, run `python3 build.py`, and every page is regenerated."""
import os

# ---------------------------------------------------------------
# 1. CONTACT DETAILS (shown in the top bar, footer and mobile bar)
# ---------------------------------------------------------------
PHONE_DISPLAY = "+1 (000) 000-0000"     # <-- replace with Dr. Nadine's number
PHONE_TEL = "+10000000000"              # <-- same number, digits only
EMAIL = "info@nadinecollins.com"

# ---------------------------------------------------------------
# 2. LINKS — every button points to GoHighLevel (no Kajabi, Calendly or Flipsnack).
#    If you name a GHL funnel step differently, update its path here.
# ---------------------------------------------------------------
# Where things live after Kajabi, Calendly and Flipsnack are cancelled:
#   nadinecollins.com        -> this website (Netlify / Cloudflare Pages)
#   go.nadinecollins.com     -> GoHighLevel funnels, forms, booking pages, checkouts
#   learn.nadinecollins.com  -> GoHighLevel Client Portal (student login, courses, community)
GO = "https://go.nadinecollins.com"
PORTAL = "https://learn.nadinecollins.com"

L = {
    "facebook": "https://www.facebook.com/NadineCollinsAuthor/",
    "instagram": "https://www.instagram.com/drnadinecollins/",
    "youtube": "https://www.youtube.com/@DrNadineCollins/featured",
    "linkedin": "https://www.linkedin.com/in/drnadinecollins/",
    "newsletter_li": "https://www.linkedin.com/newsletters/wow-life-newsletter-6864587049031340032/",
    "amazon": "https://www.amazon.com/stores/author/B0B2GVSDKR/allbooks",
    # GHL booking pages (each page holds one GHL calendar)
    "cal_speaking": GO + "/book-speaking",
    "cal_discovery": GO + "/book-discovery",
    "cal_general": GO + "/book-connect",
    # GHL Client Portal
    "login": PORTAL,
    # GHL order forms / applications
    "cpc_enroll": GO + "/cpc-enroll",
    "ppp_enroll": GO + "/ppp-enroll",
    "r2s_enroll": GO + "/runway-to-soar-enroll",
    "smp_apply": GO + "/speaker-mentorship-apply",
    "pwp": GO + "/pregnant-with-purpose",
    "restore": GO + "/restore",
    # GHL opt-in funnels (free resources)
    "free_purpose": GO + "/uncover-your-purpose",
    "free_fear": GO + "/fear-to-freedom",
    "free_speaker": GO + "/masterful-speaker",
    "free_breakthrough": GO + "/breakthrough",
    "free_checklist": GO + "/publishing-checklist",
    # Blog (LinkedIn articles)
    "blog1": "https://www.linkedin.com/pulse/starting-from-000-never-felt-so-good-empowering-journey-collins-juhrc/",
    "blog2": "https://www.linkedin.com/pulse/3-steps-living-purpose-driven-life-dr-nadine-collins/",
    "blog3": "https://www.linkedin.com/pulse/3-reasons-why-uncovering-your-divine-path-freedom-dr-nadine-collins/",
}

# ---------------------------------------------------------------
# 3. IMAGES — her existing photos. Run localize_images.py to copy
#    them into assets/img/ before Kajabi and WordPress are cancelled.
# ---------------------------------------------------------------
WP = "https://nadinecollins.com/wp-content/uploads/"
IMG = {
    "hero": WP + "2024/12/1-1024x1536.jpg",
    "portrait_wide": WP + "2021/05/dr-nadine-collins.png",
    "stage": WP + "2024/12/3-1536x1024.jpg",
    "event": WP + "2024/12/2-1536x997.jpg",
    "cpc": WP + "2024/03/2-1-1200x720.png",
    "smp": WP + "2024/03/1-1-1200x720.png",
    "published": WP + "2024/03/3-1-1200x720.png",
    "r2s": WP + "2024/03/4-1-1200x720.png",
    "ppp": WP + "2024/03/5-1-1200x720.png",
    "pwp": WP + "2024/03/6-1-1200x720.png",
    "g_purpose": WP + "2024/03/Uncover-767x1024.jpeg",
    "g_fear": WP + "2024/03/WhatsApp-Image-2023-12-13-at-10.23.23-PM-791x1024.jpeg",
    "g_speaker": WP + "2024/03/WhatsApp-Image-2023-12-13-at-10.23.39-PM-791x1024.jpeg",
    "g_breakthrough": WP + "2024/03/WhatsApp-Image-2023-12-13-at-10.24.25-PM-791x1024.jpeg",
    "g_checklist": WP + "2024/03/431076812_1116322372723671_7247293277740023838_n.png",
    "blog1": WP + "2024/03/1700042855179-768x432.png",
    "blog2": WP + "2024/03/n-768x432.png",
    "blog3": WP + "2024/03/rsz_11644612117448-768x432.jpg",
    "restore": WP + "2026/01/Let-the-Walls-Fall-Down-6-1-724x1024.png",
    "cpc_portrait": WP + "2024/12/1-1024x1536.jpg",
    "cpc_hero": WP + "2024/12/2-1536x997.jpg",
    "ppp_hero": WP + "2024/12/3-1536x1024.jpg",
    "ppp_portrait": WP + "2024/12/3-1536x1024.jpg",
    "speaking_photo": WP + "2024/12/3-1536x1024.jpg",
    "author_photo": WP + "2022/12/IMG_8328-1024x683.jpg",
}
LOGOS = [WP + "2024/03/LF%d-removebg-preview-150x150.png" % i for i in (1, 2, 3, 4, 5, 6, 7)]

# (issue, label, link, cover, pages, readable_in_site_reader)
MAGAZINES = [
    (14, "July 2026", "assets/magazine/wow-life-issue-14.pdf", "assets/magazine/covers/issue-14.webp", 158, True),
    (13, "December 2025", "assets/magazine/wow-life-issue-13.pdf", "assets/magazine/covers/issue-13.webp", 132, True),
    (12, "July 2025", "assets/magazine/wow-life-issue-12.pdf", "assets/magazine/covers/issue-12.webp", 126, True),
    (11, "December 2024", "assets/magazine/wow-life-issue-11.pdf", "assets/magazine/covers/issue-11.webp", 104, True),
    (10, "June 2024", "assets/magazine/wow-life-issue-10.pdf", "assets/magazine/covers/issue-10.webp", 98, True),
    (9, "December 2023", "assets/magazine/wow-life-issue-09.pdf", "assets/magazine/covers/issue-09.webp", 74, True),
    (8, "July 2023", "assets/magazine/wow-life-issue-08.pdf", "assets/magazine/covers/issue-08.webp", 92, True),
    (7, "December 2022", "assets/magazine/wow-life-issue-07.pdf", "assets/magazine/covers/issue-07.webp", 88, True),
    (6, "July 2022", "assets/magazine/wow-life-issue-06.pdf", "assets/magazine/covers/issue-06.webp", 74, True),
    (5, "December 2021", "assets/magazine/wow-life-issue-05.pdf", "assets/magazine/covers/issue-05.webp", 90, True),
    (4, "July 2021", "assets/magazine/wow-life-issue-04.pdf", "assets/magazine/covers/issue-04.webp", 40, True),
    (3, "Issue 3", "https://www.yumpu.com/en/document/read/65162636/wow-life-le-magazine-feminin-issue-3", WP + "2024/03/3-1.jpeg", 0, False),
    (2, "Issue 2", "https://www.yumpu.com/en/document/view/63086502/magazine-december-issue-final-cut-133-feb-2020", WP + "2024/03/2.jpeg", 0, False),
    (1, "Issue 1", "https://www.yumpu.com/en/document/view/62736116/wow-life-le-magazine-feminin-2", WP + "2024/03/1.jpeg", 0, False),
]

# ---------------------------------------------------------------
# Icons (inline SVG)
# ---------------------------------------------------------------
def svg(path, vb="0 0 24 24", fill=False):
    if fill:
        return '<svg viewBox="%s" fill="currentColor" aria-hidden="true">%s</svg>' % (vb, path)
    return ('<svg viewBox="%s" fill="none" stroke="currentColor" stroke-width="1.6" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>') % (vb, path)

I = {
    "phone": svg('<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>'),
    "mail": svg('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>'),
    "pin": svg('<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>'),
    "cal": svg('<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>'),
    "user": svg('<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>'),
    "arrow": svg('<path d="M5 12h14M13 5l7 7-7 7"/>'),
    "up": svg('<path d="M12 19V5M5 12l7-7 7 7"/>'),
    "left": svg('<path d="M15 18l-6-6 6-6"/>'),
    "right": svg('<path d="M9 18l6-6-6-6"/>'),
    "play": svg('<path d="M8 5v14l11-7z"/>', fill=True),
    "mic": svg('<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M19 10v1a7 7 0 0 1-14 0v-1M12 18v4M8 22h8"/>'),
    "book": svg('<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>'),
    "cap": svg('<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>'),
    "heart": svg('<path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78L12 21.23l8.84-8.84a5.5 5.5 0 0 0 0-7.78z"/>'),
    "pray": svg('<path d="M12 3c1.5 2 2 4 2 6v4l3 3v5"/><path d="M12 3c-1.5 2-2 4-2 6v4l-3 3v5"/><path d="M12 9v12"/>'),
    "star": svg('<path d="m12 2 3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/>'),
    "compass": svg('<circle cx="12" cy="12" r="10"/><path d="m16.24 7.76-2.12 6.36-6.36 2.12 2.12-6.36 6.36-2.12z"/>'),
    "users": svg('<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>'),
    "globe": svg('<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>'),
    "pen": svg('<path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/>'),
    "tv": svg('<rect x="2" y="7" width="20" height="15" rx="2"/><path d="m17 2-5 5-5-5"/>'),
    "mag": svg('<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>'),
    "chat": svg('<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>'),
    "download": svg('<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5M12 15V3"/>'),
    "award": svg('<circle cx="12" cy="8" r="7"/><path d="M8.21 13.89 7 23l5-3 5 3-1.21-9.12"/>'),
    "facebook": svg('<path d="M14 8.5V6.8c0-.8.5-1 .9-1H17V2.1L14.1 2C10.9 2 10.2 4.4 10.2 6v2.5H8v3.8h2.2V22h3.8v-9.7h2.6l.4-3.8z"/>', fill=True),
    "instagram": svg('<rect x="2" y="2" width="20" height="20" rx="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><circle cx="17.5" cy="6.5" r=".6" fill="currentColor"/>'),
    "youtube": svg('<path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.8 15.1V8.9l5.8 3.1z"/>', fill=True),
    "linkedin": svg('<path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.3 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4z"/>', fill=True),
}

SOCIAL = [("facebook", "Facebook"), ("instagram", "Instagram"), ("youtube", "YouTube"), ("linkedin", "LinkedIn")]

def social_links(cls=""):
    return "".join('<a href="%s" target="_blank" rel="noopener" aria-label="%s"%s>%s</a>' %
                   (L[k], n, (' class="%s"' % cls) if cls else "", I[k]) for k, n in SOCIAL)

NAV = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("prayer.html", "Prayer"),
    ("academy.html", "Academy"),
    ("speaking.html", "Speaking"),
    ("books.html", "Books"),
    ("magazine.html", "WOW Life"),
    ("contact.html", "Contact"),
]

def head(title, desc, page):
    full = title if page == "index.html" else "%s | Dr. Nadine Collins" % title
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#2e0f17">
<meta property="og:type" content="website">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{ogimg}">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="apple-touch-icon" href="assets/img/logo-dn-256.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/styles.css">
<script>document.documentElement.classList.add("js");try{{if(sessionStorage.getItem("dn-loaded"))document.documentElement.classList.add("seen");}}catch(e){{}}setTimeout(function(){{document.documentElement.classList.add("loaded","ready");}},4500);</script>
</head>
""".format(full=full, desc=desc, ogimg=IMG["hero"])

def header(page):
    items = "".join('<li><a href="%s"%s>%s</a></li>' % (h, ' class="active" aria-current="page"' if h == page else "", t) for h, t in NAV)
    return """<body class="{bodycls}">
<div class="loader" aria-hidden="true">
  <div class="loader-inner">
    <svg class="loader-ring" viewBox="0 0 200 200"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7a3a22"/><stop offset=".5" stop-color="#f3d3b2"/><stop offset="1" stop-color="#b06a49"/></linearGradient></defs><circle cx="100" cy="100" r="92" fill="none" stroke="rgba(217,162,127,.15)" stroke-width="1"/><circle class="ring-draw" cx="100" cy="100" r="92" fill="none" stroke="url(#lg)" stroke-width="1.6" stroke-linecap="round"/></svg>
    <img class="loader-logo" src="assets/img/logo-dn-256.png" alt="">
  </div>
  <div class="loader-word">Live your <em>WOW</em> life now</div>
  <div class="loader-bar"><span></span></div>
</div>
<div class="scroll-progress" aria-hidden="true"><span></span></div>
<a class="skip-link" href="#main">Skip to content</a>
<div class="topbar">
  <div class="container">
    <div class="topbar-contact">
      <a class="topbar-phone" href="tel:{tel}"><span class="ico">{iphone}</span>{phone}</a>
      <a class="topbar-email" href="mailto:{email}">{imail}{email}</a>
    </div>
    <div class="topbar-social">{social}</div>
  </div>
</div>
<header class="site-header">
  <div class="container nav-wrap">
    <a class="brand" href="index.html" aria-label="Dr. Nadine Collins home">
      <img src="assets/img/logo-dn.png" alt="Dr. Nadine Collins logo" width="60" height="60">
      <span class="brand-name">Dr. Nadine Collins<small>Prayer · Purpose · Empowerment</small></span>
    </a>
    <nav class="main-nav" aria-label="Main"><ul>{items}</ul></nav>
    <div class="nav-cta">
      <a class="nav-login" href="{login}">{iuser}Student Login</a>
      <a class="btn btn-primary" href="contact.html#book">Invite Dr. Nadine</a>
      <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-drawer"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>
<div class="mobile-drawer" id="mobile-drawer">
  <ul>{items}<li><a href="resources.html">Free Resources</a></li><li><a href="{login}">Student Login</a></li></ul>
  <a class="btn btn-primary" href="contact.html#book">Invite Dr. Nadine</a>
  <a class="btn btn-outline" href="tel:{tel}">{iphone} Call {phone}</a>
  <div class="drawer-social">{social}</div>
</div>
<main id="main">
""".format(tel=PHONE_TEL, phone=PHONE_DISPLAY, email=EMAIL, iphone=I["phone"], imail=I["mail"],
           iuser=I["user"], social=social_links(), items=items, login=L["login"],
           bodycls="home" if page == "index.html" else "inner")

def footer():
    return """</main>
<footer class="site-footer">
  <div class="container footer-grid">
    <div class="footer-brand">
      <img src="assets/img/logo-dn.png" alt="Dr. Nadine Collins logo" width="96" height="96" loading="lazy">
      <p>International speaker, prayer educator, best-selling author and empowerment coach, helping people across the world live their WOW life through prayer, purpose and empowerment.</p>
      <div class="footer-social">{social}</div>
    </div>
    <div>
      <h4>Explore</h4>
      <ul>
        <li><a href="about.html">About Dr. Nadine</a></li>
        <li><a href="prayer.html">Prayer</a></li>
        <li><a href="academy.html">WOW Academy</a></li>
        <li><a href="speaking.html">Speaking</a></li>
        <li><a href="books.html">Books</a></li>
        <li><a href="magazine.html">WOW Life Magazine</a></li>
      </ul>
    </div>
    <div>
      <h4>Programs</h4>
      <ul>
        <li><a href="certified-prayer-counselor.html">Certified Prayer Counselor</a></li>
        <li><a href="speaker-mentorship.html">Speaker Mentorship</a></li>
        <li><a href="published.html">Published! Book Coaching</a></li>
        <li><a href="runway-to-soar.html">Runway to Soar</a></li>
        <li><a href="prayer-purpose-plan.html">Prayer, Purpose &amp; a Plan</a></li>
        <li><a href="resources.html">Free Resources</a></li>
      </ul>
    </div>
    <div>
      <h4>Get in Touch</h4>
      <ul class="footer-contact">
        <li>{iphone}<a href="tel:{tel}">{phone}</a></li>
        <li>{imail}<a href="mailto:{email}">{email}</a></li>
        <li>{ical}<a href="contact.html#book">Book a call with Dr. Nadine</a></li>
        <li>{iuser}<a href="{login}">Student Login</a></li>
      </ul>
    </div>
  </div>
  <div class="container footer-bottom">
    <span>&copy; <span data-year>2026</span> Dr. Nadine Collins. All rights reserved.</span>
    <span><a href="contact.html">Contact</a> &nbsp;·&nbsp; <a href="privacy.html">Privacy Policy</a> &nbsp;·&nbsp; <a href="terms.html">Terms</a></span>
  </div>
</footer>
<div class="float-cta" aria-label="Quick actions">
  <a class="call" href="tel:{tel}">{iphone} Call</a>
  <a class="book" href="contact.html#book">{ical} Book a Call</a>
</div>
<button class="back-top" aria-label="Back to top">{iup}</button>
<script src="assets/js/vendor/lenis.min.js"></script>
<script src="assets/js/main.js"></script>
<script src="assets/js/motion.js"></script>
</body>
</html>
""".format(social=social_links(), tel=PHONE_TEL, phone=PHONE_DISPLAY, email=EMAIL, iphone=I["phone"],
           imail=I["mail"], ical=I["cal"], iuser=I["user"], iup=I["up"], login=L["login"])

def page_hero(eyebrow, title, lead, img, crumb, buttons=""):
    return """<section class="page-hero" style="--hero-img:url('{img}')">
  <div class="container">
    <div class="breadcrumb"><a href="index.html">Home</a> &nbsp;/&nbsp; {crumb}</div>
    <span class="eyebrow">{eyebrow}</span>
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
    {buttons}
  </div>
</section>
""".format(img=img, crumb=crumb, eyebrow=eyebrow, title=title, lead=lead,
           buttons=('<div class="btn-row mt-40">%s</div>' % buttons) if buttons else "")

def initials(name):
    parts = [p for p in name.replace(".", " ").split() if p[0].isupper() and p.lower() not in ("dr", "pastor", "elder", "ph", "d")]
    return (parts[0][0] + (parts[-1][0] if len(parts) > 1 else "")) if parts else "W"

TESTIMONIALS = [
    ("Since then, she has become an annual speaker in our stable of great speakers from all over the world. I believe she is a gift to the world waiting to be discovered. Trust me, she will not disappoint you.",
     "Pastor Gbenga Adeoye", "Praise Outreach Community Center, Lagos, Nigeria"),
    ("Her communication skills are top-notch, and she commands the stage with confidence and charisma. She has a remarkable ability to connect with the audience, making her message not only engaging but also deeply impactful.",
     "Anysia Archibald", "Women's Ministries Director, Southwest Region Conference, Texas"),
    ("Dr. Nadine teaches with passion and a deep commitment and belief in the power of prayer. And it is contagious. Her books are filled with spirit-filled nuggets that jump off the page into your heart.",
     "Elder Shirley P. Scott", "Former Prayer & Women's Ministries Director, South Central Conference"),
    ("She paid close attention to detail and is clear and thoughtful in her presentations. In the end, all evaluation reports came back overwhelmingly positive because of the work that she did.",
     "Beulah Plunkett", "Women's Ministries Director, North England Conference, U.K."),
    ("Nadine stimulated, captivated and engaged her listeners. She had the audience spellbound. The general consensus was that she should be invited back for a second time.",
     "Claris William", "West Palm Beach, Florida, USA"),
]

def slider(items, dark=False):
    slides = "".join("""<div class="t-slide{act}">
        <span class="t-quote-mark">&ldquo;</span>
        <blockquote>{q}</blockquote>
        <div class="t-author"><span class="t-avatar">{ini}</span><div><strong>{n}</strong><span>{r}</span></div></div>
      </div>""".format(act=" active" if i == 0 else "", q=q, n=n, r=r, ini=initials(n)) for i, (q, n, r) in enumerate(items))
    return """<div class="testimonial-slider reveal">
      <div class="t-track">{slides}</div>
      <div class="t-controls">
        <button class="t-btn t-prev" aria-label="Previous testimonial">{l}</button>
        <div class="t-dots"></div>
        <button class="t-btn t-next" aria-label="Next testimonial">{r}</button>
      </div>
    </div>""".format(slides=slides, l=I["left"], r=I["right"])

def quote_cards(items):
    return '<div class="quote-grid">' + "".join("""<div class="quote-card reveal d%d"><p>&ldquo;%s&rdquo;</p>
      <div class="t-author"><span class="t-avatar">%s</span><div><strong>%s</strong><span>%s</span></div></div></div>""" %
        (i % 3 + 1, q, initials(n), n, r) for i, (q, n, r) in enumerate(items)) + "</div>"

def video(vid, poster, label):
    return """<div class="video-frame reveal">
      <button class="video-poster" data-video="{v}" aria-label="Play video: {label}">
        <img src="{p}" alt="" loading="lazy"><span class="play">{play}</span>
      </button>
    </div>""".format(v=vid, p=poster, label=label, play=I["play"])

def cta_band(title, text, buttons, img=None):
    return """<section class="section-sm"><div class="container">
  <div class="cta-band reveal" style="--cta-img:url('{img}')"><span class="cta-inner-frame"></span>
    <span class="eyebrow">Your Next Step</span>
    <h2>{t}</h2>
    <p>{x}</p>
    <div class="btn-row mt-40">{b}</div>
  </div>
</div></section>
""".format(img=img or IMG["stage"], t=title, x=text, b=buttons)

def newsletter():
    return """<section class="section-sm"><div class="container">
  <div class="cta-band reveal" style="--cta-img:url('{img}')"><span class="cta-inner-frame"></span>
    <div class="cta-split">
      <div>
        <span class="eyebrow">The WOW Life Community</span>
        <h2>Receive weekly prayer stories &amp; WOW Life inspiration</h2>
        <p class="mb-0">Join thousands of readers who receive Dr. Nadine's Thursday Prayer Story, new magazine issues and invitations to prayer experiences.</p>
      </div>
      <div>
        <!-- Replace this form with the GoHighLevel newsletter form embed -->
        <form class="newsletter-stack" data-demo-form>
          <label class="sr-only" for="nl-name">First name</label>
          <input id="nl-name" type="text" name="first_name" placeholder="First name" required>
          <label class="sr-only" for="nl-email">Email address</label>
          <input id="nl-email" type="email" name="email" placeholder="Email address" required>
          <button class="btn btn-copper" type="submit">Join the Community</button>
          <div class="form-success">Thank you! Please check your inbox to confirm.</div>
        </form>
      </div>
    </div>
  </div>
</div></section>
""".format(img=IMG["event"])

def write(page, title, desc, body):
    html = head(title, desc, page) + header(page) + body + footer()
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), page), "w", encoding="utf-8") as f:
        f.write(html)
    print("built", page)

# ---------------------------------------------------------------
# Shared content
# ---------------------------------------------------------------
PROGRAMS = [
    ("certified-prayer-counselor.html", "cpc", "Flagship Certification", "Certified Prayer Counselor",
     "A 12-module certification that combines proven strategies from psychology with Biblical truth, so you can build a powerful prayer life and minister to others.", "12 Modules"),
    ("prayer-purpose-plan.html", "ppp", "Signature Course", "Prayer, Purpose &amp; a Plan",
     "A 3-part course for the Christian woman who wants to use prayer to uncover her true purpose and build an action plan around it.", "3-Part Course"),
    ("speaker-mentorship.html", "smp", "Premium Mentorship", "Speaker Mentorship Program",
     "Find your voice, craft your signature message and get in front of the right audiences so you can take the global stage.", "12 Weeks"),
    ("published.html", "published", "Author Development", "Published! Birth Your First Best-Seller",
     "Write and publish your purpose-led book in just 6 months, with coaching from Dr. Nadine and done-for-you support from her team.", "6 Months"),
    ("runway-to-soar.html", "r2s", "Women's Empowerment", "Runway to Soar Coaching Experience",
     "Uncover your purpose, conquer fear, build a winning mindset and launch purpose-aligned products or services.", "8 Weeks"),
    ("events.html#pregnant-with-purpose", "pwp", "Annual Virtual Gala", "Pregnant with Purpose",
     "A transformative two-hour December gala uniting women globally on the path to their God-designed life.", "Every December"),
]

def program_cards(limit=None, cols=""):
    out = []
    for n, (href, img, tag, title, text, meta) in enumerate(PROGRAMS[:limit] if limit else PROGRAMS):
        out.append("""<article class="card reveal d{d}">
      <a class="card-media" href="{href}"><img src="{img}" alt="{alt}" loading="lazy"><span class="card-tag{flag}">{tag}</span></a>
      <div class="card-body">
        <div class="card-meta"><span>{meta}</span></div>
        <h3><a href="{href}" style="color:inherit">{title}</a></h3>
        <p>{text}</p>
        <a class="link-arrow" href="{href}">Explore the program</a>
      </div>
    </article>""".format(d=n % 3 + 1, href=href, img=IMG[img], alt=title.replace("&amp;", "and"), tag=tag, title=title, text=text,
                         meta=meta, flag=" flag" if n == 0 else ""))
    return '<div class="card-grid %s">%s</div>' % (cols, "".join(out))

RESOURCES = [
    ("g_breakthrough", "free_breakthrough", "Free eBook", "3 Steps to Your Next BIG Breakthrough",
     "Learn to distinguish God's voice, understand 'NO' answers and receive more 'YES' answers when you pray."),
    ("g_purpose", "free_purpose", "Free Guide", "Uncover Your Divine Purpose",
     "7 practical steps to connect with your calling and step forward with courage and confidence."),
    ("g_fear", "free_fear", "Free Guide", "From Fear to Freedom",
     "3 steps to remove fear and live in your true purpose: a guide for Christian women."),
    ("g_speaker", "free_speaker", "Free Masterclass", "Become a Masterful Speaker",
     "7 steps to go from 'unknown' to consistently booked, with a full speaking calendar."),
    ("g_checklist", "free_checklist", "Free Checklist", "Purpose-Led Publishing Plan",
     "The checklist aspiring authors use to plan, write and publish a purpose-led book."),
]

def resource_cards(items=RESOURCES):
    return '<div class="card-grid">' + "".join("""<article class="card resource-card reveal d{d}">
      <a class="card-media" href="{link}"><img src="{img}" alt="{t}" loading="lazy"><span class="card-tag">{tag}</span></a>
      <div class="card-body"><h3>{t}</h3><p>{x}</p><a class="btn btn-outline" href="{link}">{dl} Get it free</a></div>
    </article>""".format(d=n % 3 + 1, img=IMG[i], link=L[l], tag=tag, t=t, x=x, dl=I["download"]) for n, (i, l, tag, t, x) in enumerate(items)) + """
    <article class="card resource-card reveal d3">
      <a class="card-media" href="magazine.html"><img src="{img}" alt="WOW Life magazine" loading="lazy"><span class="card-tag">Free Magazine</span></a>
      <div class="card-body"><h3>WOW Life: Le Magazine F&eacute;minin</h3><p>Our international digital magazine for purpose-driven Christian women. 14 issues and counting.</p><a class="btn btn-outline" href="magazine.html">Read the issues</a></div>
    </article></div>""".format(img=MAGAZINES[0][3])

FEATURED = """<section class="featured" aria-label="As featured on">
  <div class="container">
    <span class="featured-label">As featured on</span>
    <div class="logo-strip">%s</div>
  </div>
</section>
""" % "".join('<img src="%s" alt="Media feature logo" loading="lazy" width="120" height="58">' % u for u in LOGOS)

BOOKS = [
    ("c1", "WOW Prayer Series", "Make Your Prayer Life Go WOW"),
    ("c2", "WOW Prayer Series", "Secrets of the WOW Praying Woman"),
    ("c3", "WOW Prayer Series", "WOW Prayer Battle Plan for Spiritual Warfare"),
    ("c4", "WOW Prayer Series", "WOW Prayer Journal"),
    ("c5", "WOW Prayer Series", "WOW Prayers for Your Spouse"),
    ("c6", "Women Empowerment Series", "The Pursuit of Purpose"),
]

def book_grid(items=BOOKS):
    return '<div class="books">' + "".join("""<a class="book reveal d{d}" href="{amz}" target="_blank" rel="noopener">
      <div class="book-cover {c}"><span class="series">{s}</span><span class="title">{t}</span><span class="author">Dr. Nadine Collins</span></div>
      <h4>{t}</h4><span>Available on Amazon</span></a>""".format(d=n % 4 + 1, amz=L["amazon"], c=c, s=s, t=t) for n, (c, s, t) in enumerate(items)) + "</div>"


R_ICON = {
    "zoom": svg('<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3M11 8v6M8 11h6"/>'),
    "full": svg('<path d="M8 3H5a2 2 0 0 0-2 2v3M21 8V5a2 2 0 0 0-2-2h-3M3 16v3a2 2 0 0 0 2 2h3M16 21h3a2 2 0 0 0 2-2v-3"/>'),
    "close": svg('<path d="M18 6 6 18M6 6l12 12"/>'),
}
READER = """
<div class="reader" id="reader" data-lenis-prevent role="dialog" aria-modal="true" aria-label="Magazine reader" hidden>
  <div class="reader-top">
    <div class="reader-title"><img src="assets/img/logo-dn-256.png" alt=""><span></span></div>
    <div class="reader-tools">
      <button class="r-btn" data-r="zoom" aria-label="Zoom" title="Zoom">{zoom}</button>
      <button class="r-btn" data-r="full" aria-label="Full screen" title="Full screen">{full}</button>
      <a class="r-btn" data-r="download" href="#" download aria-label="Download PDF" title="Download PDF">{dl}</a>
      <button class="r-btn r-close" data-r="close" aria-label="Close reader" title="Close">{close}</button>
    </div>
  </div>
  <div class="reader-stage">
    <button class="r-nav r-prev" data-r="prev" aria-label="Previous page">{left}</button>
    <div class="fbook"><div class="page-slot left"></div><div class="page-slot right"></div><div class="book-spine"></div></div>
    <button class="r-nav r-next" data-r="next" aria-label="Next page">{right}</button>
    <div class="reader-loading"><div class="loader-inner small"><svg class="loader-ring spin" viewBox="0 0 200 200"><circle cx="100" cy="100" r="92" fill="none" stroke="rgba(217,162,127,.15)" stroke-width="2"/><circle cx="100" cy="100" r="92" fill="none" stroke="#d9a27f" stroke-width="3" stroke-linecap="round" stroke-dasharray="140 440"/></svg><img src="assets/img/logo-dn-256.png" alt=""></div><span>Opening the magazine&hellip;</span></div>
  </div>
  <div class="reader-bottom">
    <span class="r-count">1 / 1</span>
    <input class="r-scrub" type="range" min="1" max="1" value="1" aria-label="Go to page">
    <span class="r-hint">Use &larr; &rarr; keys, click the page edges or swipe</span>
  </div>
</div>
<script src="assets/js/vendor/pdf.min.js" defer></script>
<script src="assets/js/magazine.js" defer></script>
""".format(zoom=R_ICON["zoom"], full=R_ICON["full"], close=R_ICON["close"], dl=I["download"], left=I["left"], right=I["right"])


# ===============================================================
# HOME
# ===============================================================
MARQ = "".join("<span>%s</span><i>&#10022;</i>" % w for w in ["Prayer", "Purpose", "Empowerment", "Live Your WOW Life Now", "Speaking", "Certification", "Publishing", "WOW Life Movement"])
home = """
<section class="hero hero-video" aria-label="Welcome">
  <div class="hero-bg-wrap"><video class="hero-bg" autoplay muted loop playsinline preload="auto" poster="assets/img/hero-poster-desktop.jpg"
         data-poster-mobile="assets/img/hero-poster-mobile.jpg"
         data-src-desktop="assets/video/hero-desktop.mp4" data-src-mobile="assets/video/hero-mobile.mp4" aria-hidden="true"></video></div>
  <div class="hero-shade"></div>
  <div class="grain"></div>
  <div class="container hero-grid hero-solo">
    <div class="hero-copy">
      <div class="hero-kicker hero-in" style="--i:0"><span>International Speaker</span><span>Prayer Educator</span><span>Author</span></div>
      <h1 class="split-lines"><span class="ln"><span>Transforming lives</span></span> <span class="ln"><span>through <em>prayer, purpose</em></span></span> <span class="ln"><span>&amp; empowerment.</span></span></h1>
      <p class="lead hero-in" style="--i:4">Dr. Nadine Collins equips individuals, churches and organizations to experience the transforming power of prayer, uncover their Divine purpose and live their WOW life now.</p>
      <div class="btn-row hero-in" style="--i:5">
        <a class="btn btn-copper magnetic" href="academy.html">Explore Programs {arrow}</a>
        <a class="btn btn-ghost-light magnetic" href="contact.html#book">Invite Dr. Nadine</a>
      </div>
      <div class="hero-proof hero-in" style="--i:6">
        <div><strong><span class="num">100</span><small>s</small></strong><span>Global stages</span></div>
        <div><strong>Ph.D.</strong><span>Education</span></div>
        <div><strong><span class="num">20</span>+</strong><span>Books published</span></div>
      </div>
    </div>
  </div>
  <div class="hero-side hero-in" style="--i:7">
    <span>Prayer</span><i></i><span>Purpose</span><i></i><span>Empowerment</span>
  </div>
  <a class="scroll-cue" href="#after-hero" aria-label="Scroll down"><span></span></a>
</section>

<div class="marquee" id="after-hero" aria-hidden="true"><div class="marquee-track">{marquee}{marquee}</div></div>

{featured}

<section class="section-sm bg-cream">
  <div class="container">
    <div class="stats reveal">
      <div class="stat"><strong>Ph.D.</strong><span>Educational Administration</span></div>
      <div class="stat"><strong><span class="num">100</span><small>s</small></strong><span>Stages Worldwide</span></div>
      <div class="stat"><strong><span class="num">20</span>+</strong><span>Books Published</span></div>
      <div class="stat"><strong><span class="num">1000</span><small>s</small></strong><span>Women Empowered</span></div>
    </div>
  </div>
</section>

<section class="section bg-white">
  <div class="container split">
    <div class="split-media portrait reveal"><img src="{hero}" alt="Dr. Nadine Collins" loading="lazy"><img class="media-seal" src="assets/img/logo-dn-256.png" alt="" aria-hidden="true"></div>
    <div class="reveal d2">
      <span class="eyebrow">Meet Dr. Nadine</span>
      <h2>Prayer is the assignment. <em class="script">Purpose</em> is the fruit.</h2>
      <p>Combining proven strategies from psychology with spiritual and Biblical truth, Dr. Nadine Collins helps people build a prayer life that actually works, gain clarity on God's vision for their lives and break through the Mentally Constructed Glass Ceiling&trade;.</p>
      <p>She has taught on two international networks, 3ABN and Hope Channel Kenya, and on Destiny TV in South Africa. She has published more than 20 books, launched the first online Certified Prayer Counselor class, and empowered thousands of women through her speaking, books and coaching.</p>
      <p class="quote-pull">&ldquo;If you hang out with me long enough, I will brainwash you into believing that you can do anything!&rdquo;</p>
      <a class="btn btn-primary" href="about.html">Read Her Story {arrow}</a>
    </div>
  </div>
</section>

<section class="section bg-white">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">How Dr. Nadine Serves</span>
      <h2>One mission. Five ways to go deeper.</h2>
      <p>Wherever you are on your journey, there is a next step: from a free prayer resource to certification, coaching or training for your whole organization.</p>
    </div>
    <div class="pillars">
      <a class="pillar reveal d1" href="prayer.html"><span class="icon">{ipray}</span><h3>Prayer Education</h3><p>Courses, certification and prayer experiences.</p><span class="link-arrow">Explore</span></a>
      <a class="pillar reveal d2" href="speaking.html"><span class="icon">{imic}</span><h3>Speaking &amp; Events</h3><p>Churches, conferences and institutions.</p><span class="link-arrow">Explore</span></a>
      <a class="pillar reveal d3" href="books.html"><span class="icon">{ibook}</span><h3>Books &amp; Publishing</h3><p>Books, resources and author development.</p><span class="link-arrow">Explore</span></a>
      <a class="pillar reveal d4" href="academy.html"><span class="icon">{icompass}</span><h3>Coaching &amp; Mentorship</h3><p>Purpose, leadership and speaking.</p><span class="link-arrow">Explore</span></a>
      <a class="pillar reveal d4" href="magazine.html"><span class="icon">{iheart}</span><h3>WOW Life Movement</h3><p>Magazine, women's empowerment and community.</p><span class="link-arrow">Explore</span></a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="flagship reveal">
      <div class="flagship-media"><img src="{cpc_img}" alt="Certified Prayer Counselor Class" loading="lazy"></div>
      <div class="flagship-body">
        <span class="eyebrow">Flagship Certification</span>
        <h2>Become a Certified Prayer Counselor</h2>
        <p>The first online prayer training program of its kind: 12 modules that will transform the way you pray and equip you to minister to others with confidence.</p>
        <ul class="check-list">
          <li>Distinguish God's voice from your own ideas</li>
          <li>Understand "NO" answers and receive more "YES"</li>
          <li>Pray with purpose, persistence and power</li>
          <li>Individual enrollment and group training for churches</li>
        </ul>
        <div class="btn-row">
          <a class="btn btn-copper" href="certified-prayer-counselor.html">Learn More {arrow}</a>
          <a class="btn btn-ghost-light" href="contact.html#book">Train Your Church</a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section bg-cream">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">WOW Academy</span>
      <h2>Start your WOW life journey here</h2>
      <p>Master prayer, discover your Divine purpose, become a masterful speaker and launch your purpose-led book.</p>
    </div>
    {programs}
    <div class="text-center mt-60 reveal"><a class="btn btn-primary" href="academy.html">View All Programs {arrow}</a></div>
  </div>
</section>

<section class="section bg-dark">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">Kind Words</span>
      <h2>What leaders around the world are saying</h2>
    </div>
    {slider}
  </div>
</section>

<section class="section">
  <div class="container split reverse">
    <div class="split-media wide reveal"><img src="{event}" alt="Dr. Nadine Collins at an event" loading="lazy"></div>
    <div class="reveal d2">
      <span class="eyebrow">Invite Dr. Nadine</span>
      <h2>Make your next event an unforgettable WOW experience</h2>
      <p>Keynotes, women's retreats, prayer summits, leadership training, church services and graduation programs, delivered in person or virtually, anywhere in the world.</p>
      <div class="pill-row mb-0" style="margin-bottom:32px">
        <span class="pill">Keynotes</span><span class="pill">Women's Retreats</span><span class="pill">Prayer Summits</span><span class="pill">Leadership Training</span><span class="pill">Church Services</span><span class="pill">Graduations</span>
      </div>
      <div class="btn-row"><a class="btn btn-primary" href="speaking.html">Speaking Topics {arrow}</a><a class="btn btn-outline" href="contact.html#book">Check Availability</a></div>
    </div>
  </div>
</section>

<section class="section bg-white">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">Free Resources</span>
      <h2>Elevate your WOW life journey, free</h2>
      <p>From conquering fear to unlocking your next big breakthrough, your path to freedom, purpose and empowerment begins here.</p>
    </div>
    {resources}
  </div>
</section>

<section class="section mag-home">
  <div class="container mag-feature">
    <div class="cover-fan reveal" data-cursor="Read">
      <a href="magazine.html#issue-12" class="fan-card f3" aria-label="Read Issue 12"><img src="{c12}" alt="WOW Life Issue 12 cover" loading="lazy"></a>
      <a href="magazine.html#issue-13" class="fan-card f2" aria-label="Read Issue 13"><img src="{c13}" alt="WOW Life Issue 13 cover" loading="lazy"></a>
      <a href="magazine.html#issue-14" class="fan-card f1" aria-label="Read Issue 14"><img src="{c14}" alt="WOW Life Issue 14 cover" loading="lazy"><span class="ribbon">New</span></a>
    </div>
    <div class="reveal d2">
      <span class="eyebrow">WOW Life: Le Magazine F&eacute;minin</span>
      <h2>An international digital magazine for <em>purpose-driven</em> Christian women</h2>
      <p>Stories, faith and strategy to help you build successful businesses, brands and ministries aligned with God's will. Read every issue right here, page by page.</p>
      <div class="btn-row"><a class="btn btn-primary" href="magazine.html#issue-14">Read Issue 14 {arrow}</a><a class="btn btn-outline" href="magazine.html">Browse the Archive</a></div>
    </div>
  </div>
  <div class="cover-ribbon" aria-hidden="true"><div class="cover-ribbon-track">{ribbon}{ribbon}</div></div>
</section>

<section class="section bg-cream">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">From the Blog</span>
      <h2>Insights on prayer, purpose &amp; leadership</h2>
    </div>
    <div class="card-grid">
      <article class="card post reveal d1"><a class="card-media" href="{b1}" target="_blank" rel="noopener"><img src="{b1i}" alt="" loading="lazy"></a><div class="card-body"><div class="card-meta"><span>Entrepreneurship</span></div><h3>Starting from $0.00 Never Felt So Good</h3><p>An empowering journey into entrepreneurship and re-defining purpose.</p><a class="link-arrow" href="{b1}" target="_blank" rel="noopener">Read article</a></div></article>
      <article class="card post reveal d2"><a class="card-media" href="{b2}" target="_blank" rel="noopener"><img src="{b2i}" alt="" loading="lazy"></a><div class="card-body"><div class="card-meta"><span>Purpose</span></div><h3>3 Steps to Living a Purpose-Driven Life</h3><p>Practical steps to align your daily life with what God created you to do.</p><a class="link-arrow" href="{b2}" target="_blank" rel="noopener">Read article</a></div></article>
      <article class="card post reveal d3"><a class="card-media" href="{b3}" target="_blank" rel="noopener"><img src="{b3i}" alt="" loading="lazy"></a><div class="card-body"><div class="card-meta"><span>Freedom</span></div><h3>3 Reasons Uncovering Your Divine Purpose Is Your Path to Freedom</h3><p>Why knowing your purpose changes everything else in your life.</p><a class="link-arrow" href="{b3}" target="_blank" rel="noopener">Read article</a></div></article>
    </div>
  </div>
</section>

<section class="section-sm">
  <div class="container">
    <div class="section-head center reveal" style="margin-bottom:40px">
      <span class="eyebrow">Stay Connected</span>
      <h2>Follow the WOW Life journey</h2>
    </div>
    <div class="social-band">
      <a class="social-tile reveal d1" href="{fb}" target="_blank" rel="noopener"><span class="icon">{ifb}</span><strong>Facebook</strong><span>Daily prayer stories &amp; live events</span></a>
      <a class="social-tile reveal d2" href="{ig}" target="_blank" rel="noopener"><span class="icon">{iig}</span><strong>Instagram</strong><span>@drnadinecollins</span></a>
      <a class="social-tile reveal d3" href="{yt}" target="_blank" rel="noopener"><span class="icon">{iyt}</span><strong>YouTube</strong><span>Teachings, interviews &amp; messages</span></a>
      <a class="social-tile reveal d4" href="{li}" target="_blank" rel="noopener"><span class="icon">{ili}</span><strong>LinkedIn</strong><span>WOW Life newsletter &amp; articles</span></a>
    </div>
  </div>
</section>

{newsletter}
""".format(arrow=I["arrow"], marquee=MARQ, hero=IMG["hero"], featured=FEATURED, stage=IMG["stage"], event=IMG["event"],
           ipray=I["pray"], imic=I["mic"], ibook=I["book"], icompass=I["compass"], iheart=I["heart"],
           cpc_img=IMG["cpc"], programs=program_cards(), slider=slider(TESTIMONIALS),
           resources=resource_cards(RESOURCES[:2] + RESOURCES[3:4] + RESOURCES[2:3] + RESOURCES[4:5]),
           c12=MAGAZINES[2][3], c13=MAGAZINES[1][3], c14=MAGAZINES[0][3],
           ribbon="".join('<a href="magazine.html#issue-%02d" tabindex="-1"><img src="%s" alt="" loading="lazy"></a>' % (m[0], m[3]) for m in MAGAZINES if m[5]),
           b1=L["blog1"], b2=L["blog2"], b3=L["blog3"], b1i=IMG["blog1"], b2i=IMG["blog2"], b3i=IMG["blog3"],
           fb=L["facebook"], ig=L["instagram"], yt=L["youtube"], li=L["linkedin"],
           ifb=I["facebook"], iig=I["instagram"], iyt=I["youtube"], ili=I["linkedin"], newsletter=newsletter())
write("index.html", "Dr. Nadine Collins | Prayer, Purpose & Empowerment",
      "International speaker, prayer educator and best-selling author Dr. Nadine Collins helps you live your WOW life through prayer, purpose and empowerment.", home)

# ===============================================================
# ABOUT
# ===============================================================
about = page_hero("About Dr. Nadine", "A woman with a ministry and a message for this time",
                  "International speaker, prayer educator, women's leadership expert, empowerment coach and best-selling author.",
                  IMG["stage"], "About", '<a class="btn btn-copper" href="contact.html#book">Invite Dr. Nadine</a><a class="btn btn-ghost-light" href="speaking.html">Speaking Topics</a>') + """
<section class="section">
  <div class="container split">
    <div class="split-media reveal"><img src="{portrait}" alt="Dr. Nadine Collins portrait" loading="lazy"></div>
    <div class="reveal d2">
      <span class="eyebrow">Her Story</span>
      <h2>I'm Dr. Nadine Collins</h2>
      <p>After completing doctoral studies in Educational Administration, with a Master's in Educational Psychology and an undergraduate degree in the Behavioral Sciences, I dedicated myself to full-time ministry.</p>
      <p>I have had the distinct privilege of travelling throughout the United States, the United Kingdom, Canada, Europe, Asia, Africa and the Caribbean as a speaker, to consult with organizations, facilitate programs and empower people to live a transformed life through the power of prayer.</p>
      <p>Combining proven strategies from psychology about how our minds work with spiritual and Biblical truths about our relationship with God, I have uncovered practical approaches to a powerful prayer life. Truly, prayer has been the avenue through which I have accomplished my dreams, travelled the world and gained a wide sphere of influence in the lives of others.</p>
      <p class="quote-pull">&ldquo;Effective prayer is the key to unlocking everything that you desire.&rdquo;</p>
    </div>
  </div>
</section>

<section class="section-sm bg-cream">
  <div class="container">
    <div class="stats reveal">
      <div class="stat"><strong>Ph.D.</strong><span>Education</span></div>
      <div class="stat"><strong><span class="num">100</span><small>s</small></strong><span>Stages Worldwide</span></div>
      <div class="stat"><strong><span class="num">20</span>+</strong><span>Books Published</span></div>
      <div class="stat"><strong><span class="num">2</span></strong><span>International TV Networks</span></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">Credentials &amp; Recognition</span>
      <h2>Academic depth. Spiritual authority.</h2>
    </div>
    <div class="features">
      <div class="feature reveal d1"><span class="icon">{icap}</span><div><h4>Ph.D. in Education</h4><p>Administration in Higher Education, with a dissertation focus on women leaders in higher education. Master's in Educational Psychology; B.Sc. in Behavioral Sciences.</p></div></div>
      <div class="feature reveal d2"><span class="icon">{ipen}</span><div><h4>Scholar &amp; Author</h4><p>Adjunct faculty, peer reviewer for scholarly journals and lead chapter author in <em>The SAGE Handbook of Qualitative Research in the Asian Context</em> (2022).</p></div></div>
      <div class="feature reveal d1"><span class="icon">{itv}</span><div><h4>Television</h4><p>Two international networks: 3ABN Dare-to-Dream, where a guest appearance led to the 13-part prayer program <em>The Missing Peace</em>, and Hope Channel Kenya, with a series on Blessings. Plus an empowerment series on Destiny TV, a local network in South Africa.</p></div></div>
      <div class="feature reveal d2"><span class="icon">{iaward}</span><div><h4>Honors</h4><p>Honored by the Massachusetts House of Representatives, and named a Trailblazer in Caribbean women's leadership by the Society of Adventist Academic Professionals.</p></div></div>
      <div class="feature reveal d1"><span class="icon">{ipray}</span><div><h4>Prayer Educator</h4><p>Founder of the first online Certified Prayer Counselor class and the Spiritual Wellness Coaching movement.</p></div></div>
      <div class="feature reveal d2"><span class="icon">{iglobe}</span><div><h4>Global Citizen</h4><p>A citizen of St. Lucia, Barbados and the United States who has also lived in Trinidad and Tobago and the Philippines.</p></div></div>
    </div>
  </div>
</section>

<section class="section bg-white">
  <div class="container split reverse">
    <div class="split-media wide reveal"><img src="{event}" alt="Dr. Nadine Collins with an audience" loading="lazy"></div>
    <div class="reveal d2">
      <span class="eyebrow">My Mission</span>
      <h2>Helping you break through the Mentally Constructed Glass Ceiling&trade;</h2>
      <p>I am on a fearless mission to empower people, especially Christian women, to break through indoctrinations and inhibiting beliefs, uncover their true purpose and build a successful life around it while making their unique impact on the world.</p>
      <p>Whether through speaking, mentorship or coaching, my goal is to help you gain clarity on God's vision for your life and accomplish all that He has destined for you, regardless of your starting point.</p>
      <div class="btn-row mt-40"><a class="btn btn-primary" href="academy.html">Work With Me {arrow}</a><a class="btn btn-outline" href="books.html">Read My Books</a></div>
    </div>
  </div>
</section>

<section class="section bg-dark">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Testimonials</span><h2>Leaders who have experienced the WOW</h2></div>
    {slider}
  </div>
</section>
""".format(portrait=IMG["cpc_portrait"], event=IMG["event"], icap=I["cap"], ipen=I["pen"], itv=I["tv"], iaward=I["award"],
           ipray=I["pray"], iglobe=I["globe"], arrow=I["arrow"], slider=slider(TESTIMONIALS)) + cta_band(
    "Ready to bring the WOW to your church, conference or organization?",
    "Book a short call to discuss your event, training or partnership.",
    '<a class="btn btn-copper" href="contact.html#book">Book a Call</a><a class="btn btn-ghost-light" href="tel:%s">Call %s</a>' % (PHONE_TEL, PHONE_DISPLAY))
write("about.html", "About", "Meet Dr. Nadine Collins: Ph.D. educator, international speaker, prayer educator and best-selling author.", about)

# ===============================================================
# PRAYER
# ===============================================================
prayer = page_hero("Prayer", "Prayer is the assignment",
                   "Practical, Biblical and life-changing prayer education to help you connect more meaningfully with God and receive more 'YES' answers.",
                   IMG["cpc_hero"], "Prayer", '<a class="btn btn-copper" href="%s">Get the Free Prayer eBook</a><a class="btn btn-ghost-light" href="certified-prayer-counselor.html">Become Certified</a>' % L["free_breakthrough"]) + """
<section class="section">
  <div class="container split">
    <div class="split-media reveal"><img src="{g}" alt="3 Steps to Your Next BIG Breakthrough eBook" loading="lazy" style="object-position:top"></div>
    <div class="reveal d2">
      <span class="eyebrow">Start Here: Free eBook</span>
      <h2>3 Steps to Your Next BIG Breakthrough</h2>
      <p>The key to a successful life is knowing how to pray effectively. In this free eBook you will learn three fundamental principles that will drastically change your prayer life.</p>
      <ul class="check-list">
        <li>Learn how to distinguish the voice of God</li>
        <li>Understand why you get "NO" responses to your prayers</li>
        <li>Learn how to get more "YES" answers when you pray</li>
      </ul>
      <a class="btn btn-primary" href="{link}">{dl} Download Free</a>
    </div>
  </div>
</section>

<section class="section bg-cream">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Your Prayer Pathway</span><h2>Grow from first steps to certified prayer counselor</h2></div>
    <div class="steps">
      <div class="step reveal d1"><div class="step-num">1</div><h4>Free eBook</h4><p>Begin with the 3 Steps to Your Next BIG Breakthrough.</p></div>
      <div class="step reveal d2"><div class="step-num">2</div><h4>Prayer Experiences</h4><p>Join live prayer walks, prayer watches and restoration events.</p></div>
      <div class="step reveal d3"><div class="step-num">3</div><h4>Prayer, Purpose &amp; a Plan</h4><p>Use prayer to uncover your purpose and build a plan.</p></div>
      <div class="step reveal d4"><div class="step-num">4</div><h4>Certification</h4><p>Become a Certified Prayer Counselor and minister to others.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Prayer Programs</span><h2>Go deeper in prayer</h2></div>
    <div class="card-grid two">{cards}</div>
  </div>
</section>

<section class="section bg-white">
  <div class="container split">
    <div class="reveal">
      <span class="eyebrow">Prayer on Television</span>
      <h2>Teaching prayer to audiences around the world</h2>
      <div class="timeline mt-40">
        <div class="tl-item"><h4>3ABN Dare-to-Dream Network</h4><p>A guest appearance on "How To Pray" led to <em>The Missing Peace</em>, a 13-part program on prayer.</p></div>
        <div class="tl-item"><h4>Hope Channel Kenya</h4><p>A series on Blessings headlined on the network.</p></div>
        <div class="tl-item"><h4>Destiny TV South Africa</h4><p>An empowerment series on this local South African network.</p></div>
      </div>
    </div>
    <div class="reveal d2">{video}</div>
  </div>
</section>

<section class="section bg-cream">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Prayer Books</span><h2>The WOW Prayer Series</h2><p>Spirit-filled books that will make your prayer life go WOW.</p></div>
    {books}
    <div class="text-center mt-60"><a class="btn btn-primary" href="books.html">Browse All Books</a></div>
  </div>
</section>
""".format(g=IMG["g_breakthrough"], link=L["free_breakthrough"], dl=I["download"],
           cards="".join(
               """<article class="card reveal d{d}"><a class="card-media" href="{h}"><img src="{i}" alt="" loading="lazy"><span class="card-tag">{tag}</span></a><div class="card-body"><h3>{t}</h3><p>{x}</p><a class="link-arrow" href="{h}">Learn more</a></div></article>""".format(
                   d=n + 1, h=PROGRAMS[k][0], i=IMG[PROGRAMS[k][1]], tag=PROGRAMS[k][2], t=PROGRAMS[k][3], x=PROGRAMS[k][4]) for n, k in enumerate((0, 1))),
           video=video("FvVE79Zogc8", IMG["cpc_hero"], "Certified Prayer Counselor introduction"),
           books=book_grid(BOOKS[:4])) + cta_band("Want to train your prayer team?",
    "Dr. Nadine offers Certified Prayer Counselor group training for churches, conferences and prayer ministries.",
    '<a class="btn btn-copper" href="contact.html#book">Request a Proposal</a><a class="btn btn-ghost-light" href="certified-prayer-counselor.html">About the Certification</a>', IMG["cpc_hero"]) + newsletter()
write("prayer.html", "Prayer", "Prayer education, free prayer resources and the Certified Prayer Counselor program with Dr. Nadine Collins.", prayer)

# ===============================================================
# ACADEMY
# ===============================================================
academy = page_hero("WOW Academy", "Courses, certification &amp; coaching",
                    "Online programs that help you master prayer, discover your Divine purpose, become a masterful speaker and publish your book.",
                    IMG["stage"], "Academy", '<a class="btn btn-copper" href="#programs">Browse Programs</a><a class="btn btn-ghost-light" href="%s">Student Login</a>' % L["login"]) + """
<section class="section" id="programs">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">All Programs</span><h2>Find the right program for your season</h2></div>
    {cards}
  </div>
</section>

<section class="section bg-cream">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Not Sure Where to Start?</span><h2>Choose by your goal</h2></div>
    <div class="card-grid">
      <div class="card reveal d1"><div class="card-body"><h3>I want a deeper prayer life</h3><p>Start with Prayer, Purpose &amp; a Plan, then become a Certified Prayer Counselor.</p><a class="link-arrow" href="prayer-purpose-plan.html">Start here</a></div></div>
      <div class="card reveal d2"><div class="card-body"><h3>I want to speak on global stages</h3><p>Join the Speaker Mentorship Program to craft your signature talk and get booked.</p><a class="link-arrow" href="speaker-mentorship.html">Start here</a></div></div>
      <div class="card reveal d3"><div class="card-body"><h3>I want to write my book</h3><p>Go from idea to published book in 6 months with Published!</p><a class="link-arrow" href="published.html">Start here</a></div></div>
    </div>
    <div class="text-center mt-60 reveal"><p class="muted">Still deciding? Book a short discovery call and Dr. Nadine will point you to the right next step.</p><a class="btn btn-primary" href="contact.html#book">Book a Discovery Call</a></div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Student Stories</span><h2>Lives transformed through the Academy</h2></div>
    {quotes}
  </div>
</section>
""".format(cards=program_cards(), quotes=quote_cards([
    ("This course is unlike any other course I have taken. Because of my experience in the CPC course, I am now living a WOW life!", "Racquel McLean", "Huntsville, Alabama, USA"),
    ("Regarding my journey thus far, this is the best course I've ever embarked on over any other earthly awards I've ever earned.", "Ellen Alfred-Hove", "Walsall, England"),
    ("Through her, I wrote and published my book. And now I'm a speaker!", "Dr. Ruth Finlay", "Published! graduate"),
])) + newsletter()
write("academy.html", "WOW Academy", "Online courses, certification and coaching programs with Dr. Nadine Collins.", academy)

# ===============================================================
# CERTIFIED PRAYER COUNSELOR
# ===============================================================
MODULES = [
    ("Understanding the History and True Purpose of Prayer", "Transform your prayer life from monologue to clear access from God, and learn to distinguish your own ideas from the voice of God."),
    ("The Intimacy Blueprint", "Use prayer to create true intimacy with God through a 3-step signature process and daily practices."),
    ("Developing Excellence in Prayer and Life", "Apply the success habits of history's greatest high performers to take your prayer life to the next level."),
    ("WOW Prayers for Your Everyday Life", "Use modeling and mentorship to develop mastery, with five powerful prayers for life's most important situations."),
    ("Understanding Misalignment and 'NO' Answers", "Discover why you receive 'NO' answers and how Galatians 2:20 can transform them into 'YES'."),
    ("When God Has No Choice But to Say 'YES'", "Daily actions to get more 'YES' answers, know the will of God and pray within it."),
    ("Developing a Faith-Based Mindset", "Understand the difference between hope and faith, and activate faith to change any situation."),
    ("Praying for Favor", "Clarify the concept of favor and uncover ways to receive God's favor and experience breakthroughs."),
    ("Praying with Purpose", "Connect purpose to your prayers so you can activate the plans of God in your life."),
    ("Persistent Praying", "Discover the true meaning of persistence and how it opens doors in your life."),
    ("Praying with Power", "Learn the different types of power and the 4 power angles that make prayers powerful."),
    ("Prayer as Spiritual Warfare", "Gain a transformed perspective on prayer as spiritual warfare and work on your WOW life."),
]
cpc = page_hero("Flagship Certification", "Certified Prayer Counselor Class",
                "Creating a WOW life through the power of prayer: a strategic, simple yet profound program for leaders and believers who want to help others pray effectively.",
                IMG["cpc_hero"], '<a href="academy.html">Academy</a> &nbsp;/&nbsp; Certified Prayer Counselor',
                '<a class="btn btn-copper" href="%s">Enroll Now</a><a class="btn btn-ghost-light" href="#modules">See the 12 Modules</a>' % L["cpc_enroll"]) + """
<section class="section">
  <div class="container split">
    <div class="split-media reveal"><img src="{portrait}" alt="Dr. Nadine Collins" loading="lazy"></div>
    <div class="reveal d2">
      <span class="eyebrow">Is It Time?</span>
      <h2>Enlarge your purpose, position &amp; passion</h2>
      <p>The Certified Prayer Counselor Class combines proven strategies from the field of psychology about our mindset with spiritual and Biblical truths about our relationship with God, helping you uncover a practical approach to a powerful and effective prayer life.</p>
      <p>Over 12 weeks of live training and video presentations, Dr. Nadine guides you through the fundamental building blocks that made the difference in her own life.</p>
      <ul class="check-list">
        <li>Become a more effective and powerful leader and prayer counselor</li>
        <li>Live with confidence in a deeper relationship with God</li>
        <li>Get more "YES" answers because you know God hears you</li>
        <li>Start making the impact you were born to make</li>
      </ul>
      <a class="btn btn-primary" href="{enroll}">Enroll Now {arrow}</a>
    </div>
  </div>
</section>

<section class="section bg-cream" id="modules">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">The Curriculum</span><h2>12 modules. One transformed prayer life.</h2></div>
    <div class="modules">{modules}</div>
  </div>
</section>

<section class="section">
  <div class="container split">
    <div class="reveal">
      <span class="eyebrow">Watch</span>
      <h2>Ready to take your prayer life and ministry to the next level?</h2>
      <p>Hear from Dr. Nadine about how the Certified Prayer Counselor Class will help you activate the full power of God in your life.</p>
      <div class="value-list mt-40">
        <div class="value-item"><div><h4>Special Bonus: WOW Prayer Introductory Series</h4><p>eBooks designed to take you step by step from where your prayer life is now to WOW.</p></div><span class="value-badge">Included</span></div>
      </div>
    </div>
    <div class="reveal d2">{video}</div>
  </div>
</section>

<section class="section bg-dark">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Graduates</span><h2>What students are saying</h2></div>
    {slider}
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Two Ways to Enroll</span><h2>Individual or group certification</h2></div>
    <div class="book-options two">
      <div class="book-option reveal d1"><span class="icon">{iuser}</span><span class="dur">Individuals</span><h3>Personal Enrollment</h3><p>Study at your own pace with live training and video lessons, worksheets and models.</p><a class="btn btn-primary" href="{enroll}">Enroll Now</a></div>
      <div class="book-option featured-opt reveal d2"><span class="icon">{iusers}</span><span class="dur">Churches &amp; Conferences</span><h3>Group Training</h3><p>Train an entire prayer ministry, women's department or conference team as certified prayer counselors.</p><a class="btn btn-copper" href="contact.html#book">Request a Proposal</a></div>
    </div>
  </div>
</section>
""".format(portrait=IMG["cpc_portrait"], enroll=L["cpc_enroll"], arrow=I["arrow"], iuser=I["user"], iusers=I["users"],
           modules="".join('<div class="module reveal d%d"><div class="module-num">%02d</div><h4>%s</h4><p>%s</p></div>' % (n % 3 + 1, n + 1, t, x) for n, (t, x) in enumerate(MODULES)),
           video=video("FvVE79Zogc8", IMG["cpc_hero"], "Certified Prayer Counselor"),
           slider=slider([
               ("When I signed up for the Certified Prayer Counselor course, I expected to receive spiritual knowledge, but the results exceeded my expectations! It offered me new insights regarding prayer as communication with God and it allowed me to solidify my true purpose as a counsellor.", "Racquel McLean", "Huntsville, Alabama, USA"),
               ("This is the best course I've ever embarked on over any other earthly awards I've ever earned. I needed this life-changing course at this very moment and time.", "Ellen Alfred-Hove", "Walsall, England"),
               ("Enrolling in the Certified Prayer Counselor class was one of the most practical blessings in my life. After going through this class, I even bought it as a gift to my mother because I know it will greatly enhance her work and ministry.", "Jhonte Dodd", "Arizona, USA"),
           ])) + cta_band("Your transformation begins with a decision and an action",
    "Join the Certified Prayer Counselor Class and create a WOW life through the power of prayer.",
    '<a class="btn btn-copper" href="%s">Enroll Now</a><a class="btn btn-ghost-light" href="contact.html#book">Ask a Question</a>' % L["cpc_enroll"], IMG["cpc_hero"])
write("certified-prayer-counselor.html", "Certified Prayer Counselor", "A 12-module prayer certification with Dr. Nadine Collins, for individuals and church groups.", cpc)

# ===============================================================
# PRAYER, PURPOSE & A PLAN
# ===============================================================
ppp = page_hero("Signature Course", "Prayer, Purpose &amp; a Plan",
                "A Christian woman's guide to creating great success. It is for the woman who wants to live intentionally and is ready to wake up from her dreams of 'one day' to living her reality now.",
                IMG["ppp_hero"], '<a href="academy.html">Academy</a> &nbsp;/&nbsp; Prayer, Purpose &amp; a Plan',
                '<a class="btn btn-copper" href="%s">Register Now</a>' % L["ppp_enroll"]) + """
<section class="section">
  <div class="container-narrow text-center reveal">
    <span class="eyebrow">You Know There Is More</span>
    <h2>Having a purpose is one thing. <em class="script">Living it is another story.</em></h2>
    <p class="lead-text">About 60% of the women Dr. Nadine has worked with knew, or had a vague idea of, their purpose but had no plan to build a successful life around it. Many lived in frustration because they did not feel at peace inside, even though to others they looked successful.</p>
  </div>
</section>
<section class="section bg-cream">
  <div class="container split">
    <div class="reveal">
      <span class="eyebrow">The Challenge</span>
      <h2>You are ready to make big changes</h2>
      <p>Most Christian women suffer from a lack of clarity on what God has called them to do. You have settled into the same habits, routines and patterns. Your family and relationships have become your priority, but you know you are meant to do more.</p>
      <p>This is a path to build a life aligned with your true purpose by having an effective prayer life, and then the fearless confidence to build success around it.</p>
      <h3 class="mt-40">You will also get</h3>
      <ul class="check-list"><li>A free digital worksheet</li><li>Free eBook copies of the WOW Prayer Introductory Series</li><li>A 30-60-90 Day Plan</li><li>An exclusive community of like-minded women</li></ul>
      <a class="btn btn-primary" href="{enroll}">Register Here {arrow}</a>
    </div>
    <div class="reveal d2">{video}</div>
  </div>
</section>
""".format(enroll=L["ppp_enroll"], arrow=I["arrow"], video=video("NwfZTgYZD8w", IMG["ppp_portrait"], "Prayer, Purpose and a Plan")) + cta_band(
    "So, what are you waiting for?", "Start your journey to a purpose-aligned, prayer-powered life today.",
    '<a class="btn btn-copper" href="%s">Register Now</a>' % L["ppp_enroll"], IMG["ppp_hero"])
write("prayer-purpose-plan.html", "Prayer, Purpose & a Plan", "A 3-part course with Dr. Nadine Collins on using prayer to uncover your purpose and build a plan.", ppp)

# ===============================================================
# SPEAKER MENTORSHIP
# ===============================================================
WEEKS = ["Onboarding Session", "Finding Your Voice as a Speaker", "Your Inner Theme &amp; Global Expert Positioning", "The Power of Purposeful Storytelling",
         "Developing Your Hook Story", "Mastering Your Core Message", "Defining Your Ideal Speaking Audience", "Your Mission &amp; Vision Statements",
         "Your Speaker Sheet &amp; WOW Introduction", "Your Signature Partnership Email", "Spreading Your Message to the World", "1:1 Coaching &amp; Exit Strategy"]
smp = page_hero("Premium Mentorship", "Speaker Mentorship Program",
                "Go from unknown to in-demand. Position yourself to take the stage, share your story and impact the world.",
                IMG["speaking_photo"], '<a href="academy.html">Academy</a> &nbsp;/&nbsp; Speaker Mentorship',
                '<a class="btn btn-copper" href="%s">Apply Now</a><a class="btn btn-ghost-light" href="%s">Free Masterclass</a>' % (L["smp_apply"], L["free_speaker"])) + """
<section class="section">
  <div class="container split">
    <div class="reveal">
      <span class="eyebrow">This Program Is for You If</span>
      <h2>You have a story the world needs to hear</h2>
      <ul class="check-list">
        <li>You have a deep desire to share your story, but do not know where to begin</li>
        <li>You are ready for global impact and need guidance to craft your unique message</li>
        <li>You need clarity on your "expert positioning" and speaking focus</li>
        <li>You want to build an international speaking platform and stand out</li>
        <li>You want to book paid international speaking engagements</li>
      </ul>
      <a class="btn btn-primary" href="{apply}">Apply Now {arrow}</a>
    </div>
    <div class="split-media reveal d2"><img src="{img}" alt="Speaker Mentorship Program" loading="lazy"></div>
  </div>
</section>
<section class="section bg-cream">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">12-Week Journey</span><h2>What you will walk away with</h2></div>
    <div class="modules">{weeks}</div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">What You Get</span><h2>Coaching, community &amp; visibility</h2></div>
    <div class="features">
      <div class="feature reveal d1"><span class="icon">{icap}</span><div><h4>12 Group Coaching Calls</h4><p>Plus an onboarding call, an exit session and a complimentary 1:1 coaching session.</p></div></div>
      <div class="feature reveal d2"><span class="icon">{iusers}</span><div><h4>An Intimate Cohort</h4><p>An exclusive community of 8 to 10 women, with laser coaching on the "Love Seat".</p></div></div>
      <div class="feature reveal d1"><span class="icon">{imag}</span><div><h4>Magazine Feature</h4><p>A feature in WOW Life: Le Magazine F&eacute;minin to practise telling your story to the press.</p></div></div>
      <div class="feature reveal d2"><span class="icon">{imic}</span><div><h4>Signature Talk &amp; Assets</h4><p>Develop your signature talk, speaker sheet and WOW Signature Introduction&trade;.</p></div></div>
    </div>
  </div>
</section>
""".format(apply=L["smp_apply"], arrow=I["arrow"], img=IMG["smp"], icap=I["cap"], iusers=I["users"], imag=I["mag"], imic=I["mic"],
           weeks="".join('<div class="module reveal d%d"><div class="module-num">W%d</div><h4>%s</h4></div>' % (n % 3 + 1, n + 1, w) for n, w in enumerate(WEEKS))) + cta_band(
    "It's time to make your speaking dreams a reality", "Applications are reviewed personally by Dr. Nadine.",
    '<a class="btn btn-copper" href="%s">Apply Now</a><a class="btn btn-ghost-light" href="contact.html#book">Book a Discovery Call</a>' % L["smp_apply"], IMG["speaking_photo"])
write("speaker-mentorship.html", "Speaker Mentorship Program", "A 12-week speaker mentorship with Dr. Nadine Collins for faith-based women ready to take the global stage.", smp)

# ===============================================================
# PUBLISHED
# ===============================================================
published = page_hero("Author Development", "Published! Birth Your First Best-Seller",
                      "Heed the call, fulfill your destiny and launch your legacy by writing and publishing your purpose-led book in just 6 months.",
                      IMG["author_photo"], '<a href="academy.html">Academy</a> &nbsp;/&nbsp; Published!',
                      '<a class="btn btn-copper" href="%s">Book a Call</a><a class="btn btn-ghost-light" href="%s">Free Checklist</a>' % (L["cal_discovery"], L["free_checklist"])) + """
<section class="section">
  <div class="container split">
    <div class="split-media reveal"><img src="{img}" alt="Dr. Nadine Collins" loading="lazy"></div>
    <div class="reveal d2">
      <span class="eyebrow">Is Your Best-Seller Waiting to Be Set Free?</span>
      <h2>Your story is too important to keep to yourself</h2>
      <p>You know you have a God-given mission to tell a story that could change thousands of lives, but you are not sure how to organise your book, what it is really about, or how to get it published.</p>
      <ul class="check-list">
        <li>You have a message you know you need to share</li>
        <li>You've lived through incredible experiences and want to give your testimony</li>
        <li>You're stuck in the stop-and-go writing cycle and ready to finish</li>
        <li>You want to speak on stages around the world and know a book matters</li>
      </ul>
      <a class="btn btn-primary" href="{call}">Chat With Dr. Nadine {arrow}</a>
    </div>
  </div>
</section>
<section class="section bg-cream">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">How It Works</span><h2>From vague idea to published book in 6 months</h2></div>
    <div class="steps">
      <div class="step reveal d1"><div class="step-num">01</div><h4>Live Group Coaching</h4><p>The step-by-step writing process, so the words keep flowing to the printers.</p></div>
      <div class="step reveal d2"><div class="step-num">02</div><h4>Done-for-You Team</h4><p>Behind-the-scenes book development by an award-winning team.</p></div>
      <div class="step reveal d3"><div class="step-num">03</div><h4>Publishing Support</h4><p>Set up your book on Amazon, your author website and more.</p></div>
      <div class="step reveal d4"><div class="step-num">04</div><h4>Membership Library</h4><p>Programs for your personal and professional development.</p></div>
    </div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Authors</span><h2>They wrote it. You can too.</h2></div>
    {quotes}
  </div>
</section>
""".format(img=IMG["published"], call=L["cal_discovery"], arrow=I["arrow"], quotes=quote_cards([
    ("She has a great talent for pushing you to look deep inside yourself and bring out that professional, quality product. Through her, I wrote and published my book. And now I'm a speaker!", "Dr. Ruth Finlay", "Author &amp; Speaker"),
    ("Since working with Dr. Nadine Collins, I have clarity as to my purpose. The book idea was an awesome journey in itself and the most cathartic experience.", "Celia Mitchell", "Author"),
    ("One thing that surprised me about Dr. Nadine is how she's able to pull things out of you. She shows you what you're trying to say.", "Delia Adams", "Author"),
])) + cta_band("Don't wait. Do it afraid.", "Dr. Nadine will walk with you every step of the way. Let's have a no-pressure chat.",
               '<a class="btn btn-copper" href="%s">Book a Call</a>' % L["cal_discovery"], IMG["author_photo"])
write("published.html", "Published! Book Coaching", "Write and publish your purpose-led book in 6 months with Dr. Nadine Collins.", published)

# ===============================================================
# RUNWAY TO SOAR
# ===============================================================
r2s = page_hero("Women's Empowerment", "Runway to Soar Coaching Experience",
                "Live a life aligned with your true purpose while experiencing great success, freedom and fulfillment, without compromising your Christian values.",
                IMG["event"], '<a href="academy.html">Academy</a> &nbsp;/&nbsp; Runway to Soar',
                '<a class="btn btn-copper" href="%s">Register Now</a>' % L["r2s_enroll"]) + """
<section class="section">
  <div class="container split">
    <div class="reveal">
      <span class="eyebrow">Dear WOW Woman</span>
      <h2>Why can't you?</h2>
      <p>Do you feel stuck in the same old patterns? Like you are not living out God's plan for you? Amazing God-fearing women just like you are making big changes and finding their true purpose all the time.</p>
      <p>Runway to Soar gives you a total mindset shift, using proven psychological techniques and Biblical principles to remove the doubt and fear holding you back, all while giving glory to God.</p>
      <ul class="check-list">
        <li>Uncover your true purpose and leave your comfort zone</li>
        <li>Release the beliefs blocking your breakthroughs</li>
        <li>Build relationships with like-minded women</li>
        <li>Experience a total mindset transformation</li>
      </ul>
    </div>
    <div class="split-media reveal d2"><img src="{img}" alt="Runway to Soar" loading="lazy"></div>
  </div>
</section>
<section class="section bg-cream">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Bonuses</span><h2>Included with your registration</h2></div>
    <div class="value-list" style="max-width:900px;margin:0 auto">
      <div class="value-item reveal"><div><h4>Certified Prayer Counselor Class</h4><p>Align yourself with the will of God through Dr. Nadine's signature prayer program.</p></div><span class="value-badge">Free Access</span></div>
      <div class="value-item reveal"><div><h4>1-Hour 1:1 Deep Dive Session</h4><p>Review your action plan with Dr. Nadine so you're ready to soar.</p></div><span class="value-badge">Included</span></div>
      <div class="value-item reveal"><div><h4>WOW Women Empowerment Event</h4><p>Free entrance to a Pregnant with Purpose event.</p></div><span class="value-badge">Included</span></div>
      <div class="value-item reveal"><div><h4>The Basics of Branding Your Business &amp; Your Life</h4><p>Create a consistent, attractive and powerful presence online and in person.</p></div><span class="value-badge">Included</span></div>
      <div class="value-item reveal"><div><h4>3-Part Freedom Mindset-Shift Training</h4><p>Address Fear, Faith, Finances and Focus.</p></div><span class="value-badge">Included</span></div>
    </div>
  </div>
</section>
<section class="section">
  <div class="price-panel reveal">
    <span class="eyebrow">Investment</span>
    <div class="was">Valued at $1,997</div>
    <div class="now">$997</div>
    <p class="muted">Secure your spot in this liberating experience.</p>
    <a class="btn btn-primary" href="{enroll}">Register Now {arrow}</a>
  </div>
</section>
""".format(img=IMG["r2s"], enroll=L["r2s_enroll"], arrow=I["arrow"])
write("runway-to-soar.html", "Runway to Soar", "An 8-week coaching experience with Dr. Nadine Collins to move from fear to freedom and live your God-given purpose.", r2s)

# ===============================================================
# SPEAKING
# ===============================================================
speaking = page_hero("Speaking &amp; Events", "Invite Dr. Nadine to speak",
                     "Turn your event into an unforgettable experience that inspires, uplifts and leaves a lasting WOW impression on your audience.",
                     IMG["event"], "Speaking", '<a class="btn btn-copper" href="#inquiry">Check Availability</a><a class="btn btn-ghost-light" href="#topics">Speaking Topics</a>') + FEATURED + """
<section class="section" id="topics">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Signature Topics</span><h2>Messages that move audiences to action</h2></div>
    <div class="card-grid">
      <div class="card reveal d1"><div class="card-body"><div class="card-meta"><span>Prayer</span></div><h3>The WOW Prayer Battle Plan</h3><p>Prayer as two-way communication and a constant relationship with God for Divine guidance in every step.</p></div></div>
      <div class="card reveal d2"><div class="card-body"><div class="card-meta"><span>Purpose</span></div><h3>Uncover Your Divine Purpose</h3><p>Believe you have a purpose, discover what it is and build success around it.</p></div></div>
      <div class="card reveal d3"><div class="card-body"><div class="card-meta"><span>Leadership</span></div><h3>Breaking the Mentally Constructed Glass Ceiling&trade;</h3><p>Transcend inhibiting beliefs and step into the leader God designed you to be.</p></div></div>
      <div class="card reveal d1"><div class="card-body"><div class="card-meta"><span>Freedom</span></div><h3>From Fear to Freedom</h3><p>Identify hidden fears, understand their root and let them push you to action.</p></div></div>
      <div class="card reveal d2"><div class="card-body"><div class="card-meta"><span>Education</span></div><h3>The Sky Is the Limit</h3><p>An Education Day message for youth on rising from humble beginnings.</p></div></div>
      <div class="card reveal d3"><div class="card-body"><div class="card-meta"><span>Women</span></div><h3>Pregnant with Purpose</h3><p>Unlock the code to your greatness and step into your next level.</p></div></div>
    </div>
  </div>
</section>
<section class="section bg-cream">
  <div class="container split">
    <div class="reveal">
      <span class="eyebrow">Event Types</span>
      <h2>In person or virtual, anywhere in the world</h2>
      <div class="pill-row" style="margin-bottom:30px">
        <span class="pill">Keynotes</span><span class="pill">Women's Retreats</span><span class="pill">Prayer Summits</span><span class="pill">Conferences</span><span class="pill">Training Programs</span><span class="pill">Church Services</span><span class="pill">Education Days</span><span class="pill">Graduations</span><span class="pill">Webinars</span>
      </div>
      <p>Dr. Nadine has spoken across the United States, the United Kingdom, Canada, Europe, Asia, Africa and the Caribbean, including as an annual speaker at a convention in Lagos, Nigeria.</p>
      <a class="btn btn-primary" href="#inquiry">Request Dr. Nadine {arrow}</a>
    </div>
    <div class="reveal d2">{video}</div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Event Organizers</span><h2>What hosts are saying</h2></div>
    {quotes}
  </div>
</section>
<section class="section bg-cream" id="inquiry">
  <div class="container split" style="align-items:start">
    <div class="reveal">
      <span class="eyebrow">Speaking Inquiry</span>
      <h2>Tell us about your event</h2>
      <p>Share a few details and our team will follow up with availability, honorarium and next steps. Prefer to talk first? Book a speaking inquiry call.</p>
      <ul class="check-list"><li>Reply within 2 business days</li><li>Virtual and in-person events</li><li>Speaker kit available on request</li></ul>
      <div class="btn-row"><a class="btn btn-primary" href="{cal}">{ical} Book a Speaking Call</a><a class="btn btn-outline" href="tel:{tel}">{iphone} {phone}</a></div>
    </div>
    <div class="form-card reveal d2">
      <!-- Replace this form with the GoHighLevel "Speaking Inquiry" form embed -->
      <form data-demo-form>
        <div class="form-grid">
          <div><label for="s-name">Full name</label><input id="s-name" required></div>
          <div><label for="s-email">Email</label><input id="s-email" type="email" required></div>
          <div><label for="s-org">Organization</label><input id="s-org"></div>
          <div><label for="s-country">Country</label><input id="s-country"></div>
          <div><label for="s-date">Event date</label><input id="s-date" type="date"></div>
          <div><label for="s-size">Audience size</label><select id="s-size"><option>Under 100</option><option>100 to 500</option><option>500 to 1,000</option><option>1,000+</option></select></div>
          <div><label for="s-format">Format</label><select id="s-format"><option>In person</option><option>Virtual</option><option>Hybrid</option></select></div>
          <div><label for="s-type">Event type</label><select id="s-type"><option>Keynote</option><option>Retreat</option><option>Prayer summit</option><option>Training</option><option>Church service</option><option>Other</option></select></div>
          <div class="full"><label for="s-msg">Event theme &amp; details</label><textarea id="s-msg"></textarea></div>
          <div class="full"><button class="btn btn-primary" type="submit" style="width:100%">Send Inquiry</button></div>
        </div>
        <div class="form-success">Thank you! Your inquiry has been received. We'll be in touch shortly.</div>
      </form>
    </div>
  </div>
</section>
""".format(arrow=I["arrow"], video=video("FvVE79Zogc8", IMG["stage"], "Dr. Nadine Collins speaking"),
           quotes=quote_cards([
               ("It was very relieving to have someone who started out from humble beginnings demonstrate to our youth that the sky is the limit. She was a flawless example.", "Michelle Gonsazlez", "West Palm Beach, Florida, USA"),
               ("Her WOW Prayer Battle Plan certainly WOW-ed the Golden Gate All Nations SDA congregation. She is a powerful advertisement for the critical importance of women's voices at the highest levels of ministry.", "Meryl James-Sebro, Ph.D.", "Director of Women's Ministries, Naples, Florida"),
               ("She has a unique way of presenting communicating with God in such a simple way that even the smallest child would be encouraged to pray.", "Brenda Browne-Ashe", "Women's Ministries, Antigua &amp; Barbuda"),
           ]), cal=L["cal_speaking"], ical=I["cal"], tel=PHONE_TEL, phone=PHONE_DISPLAY, iphone=I["phone"])
write("speaking.html", "Speaking", "Invite Dr. Nadine Collins to speak at your church, conference, retreat or organization.", speaking)

# ===============================================================
# BOOKS
# ===============================================================
books = page_hero("Books &amp; Publishing", "Books that make your prayer life go WOW",
                  "More than 20 published books on prayer, purpose and women's empowerment by best-selling author Dr. Nadine Collins.",
                  IMG["author_photo"], "Books", '<a class="btn btn-copper" href="%s" target="_blank" rel="noopener">Shop on Amazon</a><a class="btn btn-ghost-light" href="published.html">Write Your Book</a>' % L["amazon"]) + """
<section class="section">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">The Collection</span><h2>Featured books</h2><p>Find every title, including children's and youth prayer books, on Dr. Nadine's Amazon author page.</p></div>
    {books}
    <div class="text-center mt-60 reveal"><a class="btn btn-primary" href="{amz}" target="_blank" rel="noopener">See All Books on Amazon {arrow}</a></div>
  </div>
</section>
<section class="section bg-cream">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Readers</span><h2>What readers are saying</h2></div>
    <div class="quote-grid two">
      <div class="quote-card reveal d1"><p>&ldquo;Every time I am struggling with something, the next chapter helps me with the problem. It feels like it was made for me. I love your books.&rdquo;</p><div class="t-author"><span class="t-avatar">TE</span><div><strong>Tabitha Escober</strong><span>Reader</span></div></div></div>
      <div class="quote-card reveal d2"><p>&ldquo;I have been so blessed so far by the Secrets of the WOW Praying Woman. I need to get it for a few of my ladies.&rdquo;</p><div class="t-author"><span class="t-avatar">KC</span><div><strong>Keshia Careolan</strong><span>Reader</span></div></div></div>
    </div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="book-options">
      <div class="book-option reveal d1"><span class="icon">{iusers}</span><span class="dur">Churches</span><h3>Bulk Orders</h3><p>Order books for your women's ministry, prayer team or study group.</p><a class="btn btn-outline" href="contact.html">Request Bulk Pricing</a></div>
      <div class="book-option featured-opt reveal d2"><span class="icon">{ipen}</span><span class="dur">Aspiring Authors</span><h3>Publish Your Book</h3><p>Write and publish your purpose-led book in 6 months with Published!</p><a class="btn btn-copper" href="published.html">Learn More</a></div>
      <div class="book-option reveal d3"><span class="icon">{idl}</span><span class="dur">Free</span><h3>Publishing Checklist</h3><p>The Purpose-Led Publishing Plan Checklist.</p><a class="btn btn-outline" href="{chk}">Download Free</a></div>
    </div>
  </div>
</section>
""".format(books=book_grid(), amz=L["amazon"], arrow=I["arrow"], iusers=I["users"], ipen=I["pen"], idl=I["download"], chk=L["free_checklist"])
write("books.html", "Books", "Books on prayer, purpose and women's empowerment by Dr. Nadine Collins, including the WOW Prayer Series.", books)

# ===============================================================
# MAGAZINE
# ===============================================================
def mag_card(k, m):
    n, label, link, cover, pages, local = m
    year = label[-4:] if label[-4:].isdigit() else "Early"
    if local:
        actions = ('<button class="mag-read" data-reader="%s" data-issue="%d" data-title="WOW Life Issue %d &middot; %s">Read online</button>'
                   '<a class="mag-dl" href="%s" download aria-label="Download Issue %d PDF" title="Download PDF">%s</a>') % (link, n, n, label, link, n, I["download"])
        meta = "%s &middot; %d pages" % (label, pages)
        cover_attr = 'data-reader="%s" data-issue="%d" data-title="WOW Life Issue %d &middot; %s" data-cursor="Read" role="button" tabindex="0" aria-label="Read Issue %d"' % (link, n, n, label, n)
    else:
        actions = '<a class="mag-read" href="%s" target="_blank" rel="noopener">Read on Yumpu</a>' % link
        meta = "Archive edition"
        cover_attr = ""
    return """<article class="mag2 reveal d{d}" id="issue-{nn}" data-yr="{year}">
      <div class="mag2-cover" {cover_attr}>
        <img src="{cover}" alt="WOW Life magazine issue {n} cover" loading="lazy">
        <span class="mag2-num">N&deg; {nn}</span>{rib}
        <span class="mag2-peel"></span>
      </div>
      <div class="mag2-body"><h4>Issue {n}</h4><span>{meta}</span><div class="mag2-actions">{actions}</div></div>
    </article>""".format(d=k % 4 + 1, nn="%02d" % n, n=n, year=year, cover=cover, meta=meta, actions=actions,
                         rib='<span class="ribbon">New</span>' if k == 0 else "", cover_attr=cover_attr)

years = []
for m in MAGAZINES:
    y = m[1][-4:] if m[1][-4:].isdigit() else "Early"
    if y not in years:
        years.append(y)
chips = '<button class="chip active" data-filter="all">All issues</button>' + "".join('<button class="chip" data-filter="%s">%s</button>' % (y, y if y != "Early" else "2019 to 2020") for y in years)
latest = MAGAZINES[0]
def rd(m):
    return 'data-reader="%s" data-issue="%d" data-title="WOW Life Issue %d &middot; %s"' % (m[2], m[0], m[0], m[1])
magazine = """
<section class="mag-hero">
  <div class="grain"></div>
  <div class="container mag-hero-grid">
    <div class="mag-hero-copy">
      <div class="breadcrumb"><a href="index.html">Home</a> &nbsp;/&nbsp; WOW Life Magazine</div>
      <span class="eyebrow">WOW Life Movement</span>
      <h1>WOW Life: <em>Le Magazine F&eacute;minin</em></h1>
      <p class="lead">Our international digital magazine for purpose-driven Christian women. Build successful businesses, brands and ministries aligned with God's will, and boldly embrace your true identity.</p>
      <div class="btn-row">
        <button class="btn btn-copper" {r0}>Read Issue {ln} {arrow}</button>
        <a class="btn btn-ghost-light" href="#issues">Browse the Archive</a>
      </div>
      <div class="mag-hero-facts"><div><strong>14</strong><span>Issues</span></div><div><strong>1,000+</strong><span>Pages of WOW</span></div><div><strong>Free</strong><span>To read</span></div></div>
    </div>
    <div class="mag-stack" data-cursor="Read">
      <button class="stack-card s3" {r2} aria-label="Read Issue 12"><img src="{c12}" alt=""></button>
      <button class="stack-card s2" {r1} aria-label="Read Issue 13"><img src="{c13}" alt=""></button>
      <button class="stack-card s1" {r0} aria-label="Read Issue {ln}"><img src="{c14}" alt="WOW Life Issue {ln} cover"><span class="ribbon">New</span></button>
    </div>
  </div>
</section>

<section class="section" id="issues">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">The Archive</span><h2>Every issue, <em>page by page</em></h2><p>Open any issue to read it right here, turning the pages like a real magazine, or download the PDF to keep.</p></div>
    <div class="chips reveal" role="group" aria-label="Filter by year">{chips}</div>
    <div class="mag2-grid">{items}</div>
  </div>
</section>

<section class="section bg-cream">
  <div class="container book-options">
    <div class="book-option reveal d1"><span class="icon">{imag}</span><span class="dur">Subscribe</span><h3>Get Every Issue</h3><p>Receive each new issue in your inbox, free.</p><a class="btn btn-outline" href="#subscribe">Subscribe Free</a></div>
    <div class="book-option featured-opt reveal d2"><span class="icon">{ipen}</span><span class="dur">Contributors</span><h3>Be Featured</h3><p>Share your story with thousands of loyal readers around the world.</p><a class="btn btn-copper" href="contact.html">Pitch Your Story</a></div>
    <div class="book-option reveal d3"><span class="icon">{istar}</span><span class="dur">Partners</span><h3>Advertise &amp; Sponsor</h3><p>Reach purpose-driven Christian women in business and ministry.</p><a class="btn btn-outline" href="contact.html">Partner With Us</a></div>
  </div>
</section>
<div id="subscribe"></div>
""".format(items="".join(mag_card(k, m) for k, m in enumerate(MAGAZINES)), chips=chips, ln=latest[0],
           r0=rd(MAGAZINES[0]), r1=rd(MAGAZINES[1]), r2=rd(MAGAZINES[2]),
           c12=MAGAZINES[2][3], c13=MAGAZINES[1][3], c14=latest[3], arrow=I["arrow"],
           imag=I["mag"], ipen=I["pen"], istar=I["star"]) + newsletter() + READER
write("magazine.html", "WOW Life Magazine", "Read WOW Life: Le Magazine Féminin, the international digital magazine for purpose-driven Christian women.", magazine)

# ===============================================================
# RESOURCES
# ===============================================================
resources = page_hero("Free Resources", "Free resources to elevate your WOW life",
                      "Guides, eBooks and checklists to move you from fear to freedom, purpose and empowerment.",
                      IMG["stage"], "Free Resources") + """
<section class="section"><div class="container">{cards}</div></section>
""".format(cards=resource_cards()) + newsletter()
write("resources.html", "Free Resources", "Free guides, eBooks and checklists from Dr. Nadine Collins.", resources)

# ===============================================================
# EVENTS
# ===============================================================
events = page_hero("Events", "Prayer experiences &amp; live events",
                   "Join Dr. Nadine and women around the world for prayer walks, prayer watches, masterclasses and the annual Pregnant with Purpose gala.",
                   IMG["event"], "Events") + """
<section class="section">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Upcoming &amp; Recurring</span><h2>Find your next WOW experience</h2></div>
    <div class="event-list">
      <div class="event reveal"><div class="event-date"><strong>7</strong><span>Days</span></div><div><h3>Restore: 7-Day Jericho Walk</h3><p>A daily guided prayer experience to see the walls fall down in your life.</p></div><a class="btn btn-primary" href="{restore}">Register</a></div>
      <div class="event reveal" id="pregnant-with-purpose"><div class="event-date"><strong>Dec</strong><span>Annual Gala</span></div><div><h3>Pregnant with Purpose</h3><p>Our annual two-hour virtual gala in December, preparing women to unlock the code to their greatness for the new year.</p></div><a class="btn btn-primary" href="{pwp}">Learn More</a></div>
      <div class="event reveal"><div class="event-date"><strong>24</strong><span>Hours</span></div><div><h3>24-Hour Prayer Watch</h3><p>Join a global community covering our children and families in prayer.</p></div><a class="btn btn-outline" href="#subscribe">Get Notified</a></div>
      <div class="event reveal"><div class="event-date"><strong>Live</strong><span>Masterclass</span></div><div><h3>Become a Masterful Speaker</h3><p>Three keys to stand out as the expert in the room.</p></div><a class="btn btn-outline" href="{spk}">Register</a></div>
    </div>
  </div>
</section>
<div id="subscribe"></div>
""".format(restore=L["restore"], pwp=L["pwp"], spk=L["free_speaker"]) + newsletter()
write("events.html", "Events", "Prayer experiences, masterclasses and the Pregnant with Purpose gala with Dr. Nadine Collins.", events)

# ===============================================================
# CONTACT
# ===============================================================
contact = page_hero("Contact", "Let's connect",
                    "Whether you want to invite Dr. Nadine to speak, enroll in a program or partner with the ministry, we would love to hear from you.",
                    IMG["stage"], "Contact") + """
<section class="section" id="book">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Book a Call</span><h2>Choose the call that fits</h2></div>
    <div class="book-options">
      <div class="book-option reveal d1"><span class="icon">{imic}</span><span class="dur">Event Organizers</span><h3>Speaking Inquiry</h3><p>Discuss your event, audience and the message you'd like Dr. Nadine to bring.</p><a class="btn btn-outline" href="{c1}">Book Speaking Call</a></div>
      <div class="book-option featured-opt reveal d2"><span class="icon">{icompass}</span><span class="dur">Programs &amp; Coaching</span><h3>Discovery Call</h3><p>Find the right program, coaching or publishing path for your season.</p><a class="btn btn-copper" href="{c2}">Book Discovery Call</a></div>
      <div class="book-option reveal d3"><span class="icon">{ichat}</span><span class="dur">Everything Else</span><h3>General Inquiry</h3><p>Partnerships, media, institutional training and other questions.</p><a class="btn btn-outline" href="{c3}">Connect With Dr. Nadine</a></div>
    </div>
  </div>
</section>
<section class="section bg-cream">
  <div class="container split" style="align-items:start">
    <div class="reveal">
      <span class="eyebrow">Send a Message</span>
      <h2>We'll be in touch soon</h2>
      <ul class="footer-contact" style="list-style:none;padding:0;display:grid;gap:18px;margin:30px 0">
        <li style="display:flex;gap:14px;align-items:center"><span class="feature"><span class="icon">{iphone}</span></span><div><strong>Phone / WhatsApp</strong><br><a href="tel:{tel}">{phone}</a></div></li>
        <li style="display:flex;gap:14px;align-items:center"><span class="feature"><span class="icon">{imail}</span></span><div><strong>Email</strong><br><a href="mailto:{email}">{email}</a></div></li>
      </ul>
      <div class="footer-social" style="gap:10px">{social}</div>
    </div>
    <div class="form-card reveal d2">
      <!-- Replace this form with the GoHighLevel "Contact" form embed -->
      <form data-demo-form>
        <div class="form-grid">
          <div><label for="c-first">First name</label><input id="c-first" required></div>
          <div><label for="c-last">Last name</label><input id="c-last"></div>
          <div><label for="c-email">Email</label><input id="c-email" type="email" required></div>
          <div><label for="c-phone">Phone</label><input id="c-phone" type="tel"></div>
          <div class="full"><label for="c-topic">I'm interested in</label><select id="c-topic"><option>Speaking engagement</option><option>Certified Prayer Counselor</option><option>Coaching &amp; mentorship</option><option>Publishing my book</option><option>Institutional / group training</option><option>WOW Life magazine</option><option>Other</option></select></div>
          <div class="full"><label for="c-msg">Message</label><textarea id="c-msg"></textarea></div>
          <div class="full"><label class="consent"><input type="checkbox"> I agree to receive emails and text messages from Dr. Nadine Collins. Message &amp; data rates may apply. Reply STOP to opt out.</label></div>
          <div class="full"><button class="btn btn-primary" type="submit" style="width:100%">Send Message</button></div>
        </div>
        <div class="form-success">Thank you! Your message has been received.</div>
      </form>
    </div>
  </div>
</section>
""".format(imic=I["mic"], icompass=I["compass"], ichat=I["chat"], c1=L["cal_speaking"], c2=L["cal_discovery"], c3=L["cal_general"],
           iphone=I["phone"], imail=I["mail"], tel=PHONE_TEL, phone=PHONE_DISPLAY, email=EMAIL, social=social_links())
write("contact.html", "Contact", "Contact Dr. Nadine Collins to book a speaking engagement, discovery call or general inquiry.", contact)

# ===============================================================
# LEGAL — text lives in legal.py (fill in business name, address, state there)
# ===============================================================
import legal
for fname, title, fn, lead in (
        ("privacy.html", "Privacy Policy", legal.privacy, "How we collect, use and protect your personal information."),
        ("terms.html", "Terms &amp; Conditions", legal.terms, "The terms that apply to our website, programs, events and services.")):
    body = page_hero("Legal", title, lead, IMG["stage"], title) + """
<section class="section bg-white"><div class="container-narrow legal">%s
  <div class="legal-note"><a href="privacy.html">Privacy Policy</a> &nbsp;·&nbsp; <a href="terms.html">Terms &amp; Conditions</a> &nbsp;·&nbsp; <a href="contact.html">Contact</a></div>
</div></section>
""" % fn(EMAIL, PHONE_DISPLAY)
    write(fname, title.replace("&amp;", "&"), title.replace("&amp;", "&") + " for nadinecollins.com, Dr. Nadine Collins.", body)
