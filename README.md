# Magnetics Pump — Website

A complete, original, responsive multi-page website for a fictional industrial pump manufacturer, "Magnetics Pump." Built with plain HTML5, CSS3 and vanilla JavaScript (no frameworks, no build step required).

## How to view it
Open `index.html` directly in a browser, or serve the folder with any static server (e.g. `python3 -m http.server`) from this directory.

## Pages
`index.html`, `about.html`, `products.html`, `product-details.html`, `product-category.html`, plus the 8 category pages (`centrifugal-pumps.html`, `submersible-pumps.html`, `self-priming-pumps.html`, `monoblock-pumps.html`, `industrial-pumps.html`, `agricultural-pumps.html`, `high-pressure-pumps.html`, `special-purpose-pumps.html`), `services.html`, `infrastructure.html`, `gallery.html`, `clients.html`, `news.html`, `events.html`, `contact.html`.

## Structure
- `css/style.css` — all shared styles (variables, layout, components, responsive rules)
- `js/main.js` — all shared behaviour (sticky header, mobile nav, mega-menu, sliders, lightbox gallery, product filter/search, tabs, counters, scroll reveal, form validation, back-to-top)
- `images/` — organized by section; currently populated with placeholder photography (see below)
- `_build/` — the Python scripts used to generate the HTML pages from shared header/footer partials. Not required to run the site; kept so the pages can be regenerated consistently if content changes.

## About the placeholder content
Per your brief's own content rules, nothing here should be mistaken for verified company information:
- **Images** are neutral placeholder photography (via picsum.photos, loaded live from the page — an internet connection is needed to see them). Swap each `<img src="...">` for real, licensed Magnetics Pump photography in the matching `images/` subfolder before launch — filenames and alt text are already written to describe what should go there.
- **Contact details, years of experience, client names/logos, testimonials, certifications and specific technical specs** are clearly marked placeholders (e.g. `[Phone Number]`, sample model numbers like MP-01–MP-12). Nothing here should be published as-is; replace with verified data.
- Client logos are rendered as text wordmarks so real logo files can be dropped in without restructuring the section.

## Notes
- Fonts (Manrope, Inter, JetBrains Mono) load from Google Fonts — also requires an internet connection.
- All sliders, the lightbox, product filter/search and the contact form are fully functional with vanilla JS — no external libraries.
- Respects `prefers-reduced-motion`, uses visible focus states, and is responsive from 375px up to 1920px.
