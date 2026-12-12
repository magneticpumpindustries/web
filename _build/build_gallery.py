# -*- coding: utf-8 -*-
import build_common as c

head_html = c.head(
    "Gallery | Factory, Products &amp; Infrastructure — Magnetics Pump",
    "Browse photos of the Magnetics Pump factory, product range, manufacturing process, team and infrastructure.",
    "gallery.html"
)

CATS = [("all", "All"), ("factory", "Factory"), ("products", "Products"), ("manufacturing", "Manufacturing"), ("events", "Events"), ("team", "Team"), ("infrastructure", "Infrastructure")]

IMAGES = []
for i, cat in enumerate((["factory"]*5 + ["products"]*6 + ["manufacturing"]*5 + ["events"]*4 + ["team"]*4 + ["infrastructure"]*5)):
    IMAGES.append(dict(cat=cat, seed=f"gallery-{cat}-{i}", h=[520,380,460,600,340][i % 5]))

def filter_btns():
    out = ""
    for i, (val, label) in enumerate(CATS):
        active = " active" if val == "all" else ""
        out += f'<button class="filter-btn{active}" data-gfilter="{val}">{label}</button>'
    return out

def masonry_item(im):
    full = c.img(im["seed"], 1000, im["h"]*2)
    thumb = c.img(im["seed"], 500, im["h"])
    return f'''<div class="masonry-item" data-gcat="{im['cat']}" data-lightbox-item data-full="{full}">
  <img src="{thumb}" alt="Magnetics Pump {im['cat']} gallery photo" loading="lazy">
  <div class="zoom-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3M11 8v6M8 11h6"/></svg></div>
</div>'''

body = f'''
<section class="page-hero">
  <div class="hero-bg"><img src="{c.img('gallery-hero',1920,1000)}" alt="Magnetics Pump gallery" loading="eager"></div>
  <div class="container page-hero-inner" data-reveal>
    <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>Gallery</span></div>
    <h1>Gallery</h1>
    <p class="lead">A visual look at our factory, products, manufacturing process, team and infrastructure.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="gallery-filters" data-reveal>{filter_btns()}</div>
    <div class="masonry" data-gallery-grid data-reveal>
      {"".join(masonry_item(im) for im in IMAGES)}
    </div>
  </div>
</section>
'''

with open("gallery.html", "w", encoding="utf-8") as f:
    f.write(c.page("page-gallery", head_html, body))

print("gallery.html written")
