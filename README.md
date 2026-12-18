# Dr. Nadine Collins: website files

Premium multi-page website for **nadinecollins.com**. Plain HTML, CSS and JavaScript, mobile-first, with no framework needed.

## Folder layout

```
index.html                       Home
about.html                       About Dr. Nadine
prayer.html                      Prayer hub (free eBook, pathway, TV, books)
academy.html                     WOW Academy: all programs
certified-prayer-counselor.html  Flagship CPC page (12 modules)
prayer-purpose-plan.html         Prayer, Purpose & a Plan
speaker-mentorship.html          Speaker Mentorship Program
published.html                   Published! book coaching
runway-to-soar.html              Runway to Soar
speaking.html                    Speaking topics + inquiry form
books.html                       Books
magazine.html                    WOW Life magazine (issues 1 to 14)
resources.html                   Free resources
events.html                      Prayer experiences & Pregnant with Purpose
contact.html                     Booking options + contact form
privacy.html / terms.html        Legal placeholders (needed for A2P SMS)
assets/css/styles.css            All styling (colors and fonts at the top)
assets/js/main.js                Menu, slider, video, animations, forms
assets/img/                      Logo, favicon
build.py                         Page generator (edit content and links here)
localize_images.py               Copies her photos into assets/img/photos/
```

## How it fits together (no Kajabi, Calendly or Flipsnack)

| Address | What lives there |
|---|---|
| nadinecollins.com | This website (host on Netlify or Cloudflare Pages) |
| go.nadinecollins.com | GoHighLevel funnels: opt-ins, booking pages, order forms, applications |
| learn.nadinecollins.com | GoHighLevel Client Portal: student login, courses, community |

All buttons already point to these addresses. The full list (and the GHL page each one needs) is in `build.py` under `L = {...}` and in the GHL Setup Guide.

## Before going live

1. **Phone number.** At the top of `build.py`, set `PHONE_DISPLAY` and `PHONE_TEL`, then run `python3 build.py`.
2. **Photos.** Run `python3 localize_images.py` on your computer while the old WordPress site is still online. It saves every photo into `assets/img/photos/` and rewrites the pages. After that the site no longer needs WordPress.
3. **Magazine PDFs.** Issues 4 to 14 are already in `assets/magazine/` (compressed for the web) and open in the built-in page-turning reader on magazine.html. Issues 1 to 3 still link to Yumpu. To add one: save it as `assets/magazine/wow-life-issue-NN.pdf`, add a cover as `assets/magazine/covers/issue-NN.webp`, add a line to `MAGAZINES` in build.py and run `python3 build.py`.
   The reader needs the site to be served over http(s) (any host works). Opening the HTML file straight from your computer falls back to opening the PDF in a new tab.
4. **GHL pages.** Build each funnel step listed in `build.py` on go.nadinecollins.com with the same path (for example `/cpc-enroll`). If you choose a different path, change it in `build.py` and run it again.
5. **Forms.** Replace each form marked `<!-- Replace this form with the GoHighLevel ... form embed -->` with the GHL form embed code.
6. **Logo.** Ask for a high-resolution PNG or SVG of the DN seal.
7. **Legal.** The Privacy Policy and Terms are written (text in `legal.py`). Fill in the business name, mailing address and governing state at the top of `legal.py`, run `python3 build.py`, and have Dr. Nadine review them.

> If you edit an HTML file by hand, running `build.py` again overwrites it. Keep edits in `build.py`, or stop using it once you start hand-editing.

## Using it in GoHighLevel

- **Recommended:** upload this folder to Netlify or Cloudflare Pages (free) and point nadinecollins.com there. GHL handles everything on go. and learn.
- **GHL builder route:** use these pages as the approved design. Rebuild each section in the GHL website builder, or paste sections into Custom Code elements with `styles.css` added under Settings → Custom CSS.

## Design system

- Colors: ivory `#fbf7f2`, cream `#f4ece2`, copper `#b06a49`, deep burgundy `#4b1a26` / `#2e0f17`, ink `#1f1816`
- Fonts: Cormorant Garamond (headings) + Montserrat (body), from Google Fonts
- Breakpoints: 1200px (mobile menu), 1024px (tablet), 720px (phone)
