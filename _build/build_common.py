# -*- coding: utf-8 -*-
"""Shared partials for assembling Magnetics Pump pages."""

ICON_LOGO = '''<svg viewBox="0 0 24 24" fill="none"><path d="M4 12c0-4.4 3.6-8 8-8s8 3.6 8 8-3.6 8-8 8" stroke="#fff" stroke-width="2" stroke-linecap="round"/><circle cx="12" cy="12" r="2.4" fill="#fff"/></svg>'''

def nav_icon(path):
    return '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' + path + '</svg>'

PRODUCT_CATS = [
    ("centrifugal-pumps.html", "Centrifugal Pumps", '<path d="M12 2v6M12 16v6M2 12h6M16 12h6"/><circle cx="12" cy="12" r="4"/>'),
    ("submersible-pumps.html", "Submersible Pumps", '<path d="M4 14c0-5 3.6-9 8-9s8 4 8 9"/><path d="M2 18h20M2 21h20"/>'),
    ("self-priming-pumps.html", "Self Priming Pumps", '<path d="M4 12a8 8 0 1 1 3 6.2"/><path d="M4 18v-5h5"/>'),
    ("monoblock-pumps.html", "Monoblock Pumps", '<rect x="4" y="7" width="16" height="10" rx="2"/><path d="M8 7V5h8v2"/>'),
    ("industrial-pumps.html", "Industrial Pumps", '<path d="M3 21V9l6-4 6 4v12"/><path d="M9 21v-6h4v6M15 9h6v12h-6"/>'),
    ("agricultural-pumps.html", "Agricultural Pumps", '<path d="M12 2v8"/><path d="M8 6l4 4 4-4"/><path d="M4 22c0-5 3.6-9 8-9s8 4 8 9"/>'),
    ("high-pressure-pumps.html", "High Pressure Pumps", '<path d="M13 2 4 14h6l-1 8 9-12h-6l1-8Z"/>'),
    ("special-purpose-pumps.html", "Special Purpose Pumps", '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/>'),
]

def mega_menu():
    items = ""
    for href, label, path in PRODUCT_CATS:
        items += ('<a href="' + href + '"><span class="ico">' + nav_icon(path) + '</span>' + label + '</a>')
    return items

NAV_ITEMS = [
    ("index.html", "Home", False),
    ("about.html", "About", False),
    ("products.html", "Products", True),
    ("services.html", "Services", False),
    ("infrastructure.html", "Infrastructure", False),
    ("gallery.html", "Gallery", False),
    ("clients.html", "Clients", False),
    ("news.html", "News", False),
    ("events.html", "Events", False),
    ("contact.html", "Contact", False),
]

def main_nav_desktop():
    out = ""
    for href, label, has_dd in NAV_ITEMS:
        if has_dd:
            out += ('<li class="has-dropdown"><a href="' + href + '" data-nav-link>' + label +
                    ' <svg class="caret" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m6 9 6 6 6-6"/></svg></a>'
                    '<div class="mega-menu">' + mega_menu() + '</div></li>')
        else:
            out += '<li><a href="' + href + '" data-nav-link>' + label + '</a></li>'
    return out

def mobile_nav():
    out = ""
    for href, label, has_dd in NAV_ITEMS:
        if has_dd:
            sub = "".join('<a href="' + h + '">' + l + '</a>' for h, l, _ in PRODUCT_CATS)
            out += ('<li><a href="' + href + '" data-nav-link>' + label +
                    ' <button type="button" data-sub-toggle aria-label="Toggle submenu">'
                    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m6 9 6 6 6-6"/></svg></button></a>'
                    '<div class="sub">' + sub + '</div></li>')
        else:
            out += '<li><a href="' + href + '" data-nav-link>' + label + '</a></li>'
    return out

HEAD_META = '''<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://www.magneticspump.example/{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Magnetics Pump">
<link rel="icon" href="images/logo/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
{extra_head}'''

def head(title, desc, canonical, extra_head=""):
    return HEAD_META.format(title=title, desc=desc, canonical=canonical, extra_head=extra_head)

HEADER = '''<header class="site-header">
  <div class="container">
    <a href="index.html" class="brand">
      <span class="mark">''' + ICON_LOGO + '''</span>
      <span>Magnetics Pump<small>Engineering Flow</small></span>
    </a>
    <nav class="main-nav" aria-label="Primary">
      <ul>''' + main_nav_desktop() + '''</ul>
    </nav>
    <div class="header-cta">
      <a href="contact.html" class="btn btn-primary btn-sm">Get a Quote</a>
      <button class="hamburger" aria-label="Toggle menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </div>
</header>
<div class="nav-overlay"></div>
<nav class="mobile-nav" aria-label="Mobile">
  <ul>''' + mobile_nav() + '''</ul>
  <a href="contact.html" class="btn btn-primary btn-block">Get a Quote</a>
</nav>'''

FOOTER = '''<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div class="footer-col footer-brand">
        <a href="index.html" class="brand">
          <span class="mark">''' + ICON_LOGO + '''</span>
          <span>Magnetics Pump<small>Engineering Flow</small></span>
        </a>
        <p>Magnetics Pump designs and manufactures industrial pumping systems engineered for performance, reliability and long-term efficiency across agriculture, infrastructure and industrial applications.</p>
        <div class="footer-social">
          <a href="#" aria-label="LinkedIn"><svg viewBox="0 0 24 24" fill="none" stroke-width="1.8"><path d="M4 4h16v16H4z" opacity="0"/><path d="M6.5 9v9M6.5 6.2v.1M11 18v-5.2c0-1.8 1-3 2.7-3 1.6 0 2.3 1.1 2.3 3V18M11 18v-9"/></svg></a>
          <a href="#" aria-label="Twitter/X"><svg viewBox="0 0 24 24" fill="none" stroke-width="1.8"><path d="M4 4l16 16M20 4 4 20"/></svg></a>
          <a href="#" aria-label="YouTube"><svg viewBox="0 0 24 24" fill="none" stroke-width="1.8"><rect x="3" y="6" width="18" height="12" rx="3"/><path d="m10 10 5 2-5 2z" fill="#fff" stroke="none"/></svg></a>
          <a href="#" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke-width="1.8"><rect x="4" y="4" width="16" height="16" rx="4"/><circle cx="12" cy="12" r="3.4"/><circle cx="17" cy="7" r="1" fill="currentColor" stroke="none"/></svg></a>
        </div>
      </div>
      <div class="footer-col">
        <h4>Quick Links</h4>
        <ul>
          <li><a href="index.html">Home</a></li>
          <li><a href="about.html">About Us</a></li>
          <li><a href="products.html">Products</a></li>
          <li><a href="services.html">Services</a></li>
          <li><a href="infrastructure.html">Infrastructure</a></li>
          <li><a href="gallery.html">Gallery</a></li>
          <li><a href="clients.html">Clients</a></li>
          <li><a href="news.html">News</a></li>
          <li><a href="events.html">Events</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Products</h4>
        <ul>
          <li><a href="centrifugal-pumps.html">Centrifugal Pumps</a></li>
          <li><a href="submersible-pumps.html">Submersible Pumps</a></li>
          <li><a href="monoblock-pumps.html">Monoblock Pumps</a></li>
          <li><a href="industrial-pumps.html">Industrial Pumps</a></li>
          <li><a href="agricultural-pumps.html">Agricultural Pumps</a></li>
          <li><a href="high-pressure-pumps.html">High Pressure Pumps</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Infrastructure</h4>
        <ul>
          <li><a href="infrastructure.html#manufacturing">Manufacturing</a></li>
          <li><a href="infrastructure.html#quality">Quality Control</a></li>
          <li><a href="infrastructure.html#testing">Testing Facility</a></li>
          <li><a href="infrastructure.html#warehouse">Warehouse</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Contact</h4>
        <ul>
          <li><a href="contact.html">[Company Address], [City], [State] - [PIN]</a></li>
          <li><a href="tel:+910000000000">[Phone Number]</a></li>
          <li><a href="mailto:info@magneticspump.example">[Email Address]</a></li>
          <li><a href="#">WhatsApp: [WhatsApp Number]</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; 2026 Magnetics Pump. All Rights Reserved.</span>
      <div class="legal-links">
        <a href="#">Privacy Policy</a>
        <a href="#">Terms &amp; Conditions</a>
      </div>
    </div>
  </div>
</footer>'''

FLOATING = '''<div class="floating-stack">
  <button class="fab back-to-top" aria-label="Back to top">
    <svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg>
  </button>
  <a href="https://wa.me/910000000000" class="fab fab-whatsapp" aria-label="Chat on WhatsApp" target="_blank" rel="noopener">
    <svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2Zm0 18a8 8 0 0 1-4.1-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8 8 0 1 1 12 20Zm4.4-5.9c-.2-.1-1.4-.7-1.6-.8-.2-.1-.4-.1-.6.1s-.7.8-.8 1-.3.2-.6.1a6.6 6.6 0 0 1-1.9-1.2 7.2 7.2 0 0 1-1.3-1.7c-.1-.2 0-.4.1-.5l.4-.4c.1-.1.2-.3.2-.4a.5.5 0 0 0 0-.5c0-.1-.6-1.4-.8-1.9s-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3.9 2.6 1.1 2.8s1.7 2.7 4.2 3.7a5.2 5.2 0 0 0 3.2.7 2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .1-1.3c-.1-.1-.2-.2-.4-.3Z"/></svg>
  </a>
  <a href="contact.html" class="fab fab-quote">
    <svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>
    <span>Get a Quote</span>
  </a>
</div>
<div class="lightbox">
  <button class="lightbox-close" aria-label="Close"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
  <button class="lightbox-prev" aria-label="Previous image"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m15 6-6 6 6 6"/></svg></button>
  <img src="" alt="">
  <button class="lightbox-next" aria-label="Next image"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m9 6 6 6-6 6"/></svg></button>
</div>
<script src="js/main.js"></script>'''

def page(body_class, head_html, body_html):
    return '''<!DOCTYPE html>
<html lang="en">
<head>
''' + head_html + '''
</head>
<body class="''' + body_class + '''">
''' + HEADER + '''
''' + body_html + '''
''' + FOOTER + '''
''' + FLOATING + '''
</body>
</html>'''

def img(seed, w=1200, h=800, alt=""):
    return "https://picsum.photos/seed/" + seed + "/" + str(w) + "/" + str(h)
