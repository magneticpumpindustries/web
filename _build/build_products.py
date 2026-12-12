# -*- coding: utf-8 -*-
import build_common as c

head_html = c.head(
    "Pump Products | Centrifugal, Submersible &amp; Industrial Pumps — Magnetics Pump",
    "Browse the full Magnetics Pump catalog: centrifugal, submersible, monoblock, agricultural, self priming and high pressure pumps.",
    "products.html"
)

CATS = [
    ("all", "All Products"),
    ("centrifugal", "Centrifugal"),
    ("submersible", "Submersible"),
    ("self-priming", "Self Priming"),
    ("monoblock", "Monoblock"),
    ("agricultural", "Agricultural"),
    ("high-pressure", "High Pressure"),
]

PRODUCTS = [
    dict(slug="mp-01", name="Magnetics MP-01", cat="centrifugal", catlabel="Centrifugal Pumps", tag="Industrial", desc="Industrial centrifugal pump built for continuous high-flow duty in process applications.", flow="450 LPM", head="38 M", power="5 HP", seed="mp01-product"),
    dict(slug="mp-02", name="Magnetics MP-02", cat="monoblock", catlabel="Monoblock Pumps", tag="Heavy Duty", desc="Heavy duty monoblock pump engineered for compact installation and reliable output.", flow="320 LPM", head="30 M", power="3 HP", seed="mp02-product"),
    dict(slug="mp-03", name="Magnetics MP-03", cat="high-pressure", catlabel="High Pressure Pumps", tag="High Pressure", desc="High pressure pump designed for demanding fire-fighting and process transfer duty.", flow="500 LPM", head="80 M", power="10 HP", seed="mp03-product"),
    dict(slug="mp-04", name="Magnetics MP-04", cat="agricultural", catlabel="Agricultural Pumps", tag="Agriculture", desc="Agricultural water pump built for irrigation systems and field-level reliability.", flow="600 LPM", head="24 M", power="7.5 HP", seed="mp04-product"),
    dict(slug="mp-05", name="Magnetics MP-05", cat="submersible", catlabel="Submersible Pumps", tag="Submersible", desc="Submersible pump engineered for borewell and deep-set water extraction applications.", flow="210 LPM", head="60 M", power="5 HP", seed="mp05-product"),
    dict(slug="mp-06", name="Magnetics MP-06", cat="self-priming", catlabel="Self Priming Pumps", tag="Self Priming", desc="Self priming pump suited to applications with intermittent suction lift requirements.", flow="380 LPM", head="28 M", power="5 HP", seed="mp06-product"),
    dict(slug="mp-07", name="Magnetics MP-07", cat="centrifugal", catlabel="Centrifugal Pumps", tag="Industrial", desc="Multi-stage centrifugal pump for higher head applications in process industries.", flow="280 LPM", head="65 M", power="7.5 HP", seed="mp07-product"),
    dict(slug="mp-08", name="Magnetics MP-08", cat="submersible", catlabel="Submersible Pumps", tag="Submersible", desc="Compact submersible pump for domestic and light commercial water supply.", flow="150 LPM", head="42 M", power="2 HP", seed="mp08-product"),
    dict(slug="mp-09", name="Magnetics MP-09", cat="agricultural", catlabel="Agricultural Pumps", tag="Agriculture", desc="High-volume agricultural pump built for large-scale irrigation networks.", flow="750 LPM", head="20 M", power="10 HP", seed="mp09-product"),
    dict(slug="mp-10", name="Magnetics MP-10", cat="monoblock", catlabel="Monoblock Pumps", tag="Compact", desc="Space-saving monoblock pump for booster and pressure-boosting applications.", flow="260 LPM", head="26 M", power="2 HP", seed="mp10-product"),
    dict(slug="mp-11", name="Magnetics MP-11", cat="high-pressure", catlabel="High Pressure Pumps", tag="High Pressure", desc="Industrial high pressure pump for descaling and heavy process-wash duty.", flow="180 LPM", head="120 M", power="15 HP", seed="mp11-product"),
    dict(slug="mp-12", name="Magnetics MP-12", cat="self-priming", catlabel="Self Priming Pumps", tag="Self Priming", desc="Rugged self priming pump for construction dewatering applications.", flow="420 LPM", head="22 M", power="5 HP", seed="mp12-product"),
]

def filter_btns():
    out = ""
    for i, (val, label) in enumerate(CATS):
        active = " active" if val == "all" else ""
        out += f'<button class="filter-btn{active}" data-filter="{val}">{label}</button>'
    return out

def product_card(p):
    return f'''<div class="product-card" data-category="{p['cat']}" data-name="{p['name']} {p['catlabel']}">
  <div class="product-media"><span class="product-tag">{p['tag']}</span><img src="{c.img(p['seed'],700,600)}" alt="{p['name']} - {p['catlabel']}" loading="lazy"></div>
  <div class="product-body">
    <span class="cat">{p['catlabel']}</span>
    <h3>{p['name']}</h3>
    <p>{p['desc']}</p>
    <div class="spec-mini">
      <div><strong>{p['flow']}</strong><span>Flow</span></div>
      <div><strong>{p['head']}</strong><span>Head</span></div>
      <div><strong>{p['power']}</strong><span>Power</span></div>
    </div>
    <div class="product-actions">
      <a href="product-details.html" class="btn btn-primary btn-sm">View Details</a>
      <a href="#" class="btn btn-dark-outline btn-sm">Enquire Now</a>
    </div>
  </div>
</div>'''

body = f'''
<section class="page-hero">
  <div class="hero-bg"><img src="{c.img('products-hero',1920,1000)}" alt="Magnetics Pump product range" loading="eager"></div>
  <div class="container page-hero-inner" data-reveal>
    <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>Products</span></div>
    <h1>Our Pumping Solutions</h1>
    <p class="lead">A complete catalog of centrifugal, submersible, monoblock, agricultural, self priming and high pressure pumps.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="product-toolbar" data-reveal>
      <div class="filter-group">{filter_btns()}</div>
      <div class="search-box">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>
        <input type="text" placeholder="Search products..." data-product-search aria-label="Search products">
      </div>
    </div>
    <div class="product-grid" data-product-grid data-reveal>
      {"".join(product_card(p) for p in PRODUCTS)}
    </div>
    <p data-product-empty style="display:none;text-align:center;padding:60px 0;font-weight:600;">No products match your search. Try a different keyword or filter.</p>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="cta-band" data-reveal="scale">
      <span class="eyebrow" style="justify-content:center;">Not Sure Which Pump You Need?</span>
      <h2>Talk to Our Engineering Team</h2>
      <p>We'll help you select the right pump for your flow, head and application requirements.</p>
      <div class="cta-actions">
        <a href="contact.html" class="btn btn-primary">Request a Quote</a>
        <a href="services.html" class="btn btn-outline">Pump Selection Support</a>
      </div>
    </div>
  </div>
</section>
'''

with open("products.html", "w", encoding="utf-8") as f:
    f.write(c.page("page-products", head_html, body))

print("products.html written")
