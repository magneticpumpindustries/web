# -*- coding: utf-8 -*-
import build_common as c
from build_products import PRODUCTS, product_card

CATEGORY_INFO = {
    "centrifugal": dict(file="centrifugal-pumps.html", name="Centrifugal Pumps", desc="High-efficiency centrifugal pumps engineered for continuous industrial and municipal duty, offering dependable flow and head performance."),
    "submersible": dict(file="submersible-pumps.html", name="Submersible Pumps", desc="Submersible pumps built for borewell, deep-set and dewatering applications where the pump operates fully immersed in the fluid."),
    "self-priming": dict(file="self-priming-pumps.html", name="Self Priming Pumps", desc="Self priming pumps designed for applications with intermittent suction lift, ideal for construction and transfer duties."),
    "monoblock": dict(file="monoblock-pumps.html", name="Monoblock Pumps", desc="Compact monoblock pumps combining motor and pump body for space-saving installation and reliable output."),
    "industrial": dict(file="industrial-pumps.html", name="Industrial Pumps", desc="Heavy duty industrial pumps engineered for process, utility and manufacturing applications requiring consistent performance."),
    "agricultural": dict(file="agricultural-pumps.html", name="Agricultural Pumps", desc="Agricultural pumps built for irrigation and field-level water management, from small plots to large networks."),
    "high-pressure": dict(file="high-pressure-pumps.html", name="High Pressure Pumps", desc="High pressure pumps for fire-fighting, descaling and demanding process-transfer applications."),
    "special": dict(file="special-purpose-pumps.html", name="Special Purpose Pumps", desc="Engineered pumps configured for specialized flow, head and application requirements outside standard ranges."),
}

def build_category_page(cat_key, info, seed_hero):
    matching = [p for p in PRODUCTS if p["cat"] == cat_key]
    if not matching:
        matching = PRODUCTS[:6]
    head_html = c.head(
        f"{info['name']} | Magnetics Pump",
        f"{info['desc']}",
        info["file"]
    )
    body = f'''
<section class="page-hero">
  <div class="hero-bg"><img src="{c.img(seed_hero,1920,1000)}" alt="{info['name']} range by Magnetics Pump" loading="eager"></div>
  <div class="container page-hero-inner" data-reveal>
    <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><a href="products.html">Products</a><span>/</span><span>{info['name']}</span></div>
    <h1>{info['name']}</h1>
    <p class="lead">{info['desc']}</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Range</span>
      <h2>{info['name']} Models</h2>
    </div>
    <div class="product-grid" data-reveal>
      {"".join(product_card(p) for p in matching)}
    </div>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="cta-band" data-reveal="scale">
      <span class="eyebrow" style="justify-content:center;">Need Help Choosing?</span>
      <h2>Talk to Our Engineering Team About {info['name']}</h2>
      <p>We'll help you specify the right model for your flow, head and application requirements.</p>
      <div class="cta-actions">
        <a href="contact.html" class="btn btn-primary">Request a Quote</a>
        <a href="products.html" class="btn btn-outline">View All Products</a>
      </div>
    </div>
  </div>
</section>
'''
    with open(info["file"], "w", encoding="utf-8") as f:
        f.write(c.page("page-category", head_html, body))
    print(info["file"], "written")

if __name__ == "__main__":
    seeds = {
        "centrifugal": "cat-hero-centrifugal", "submersible": "cat-hero-submersible",
        "self-priming": "cat-hero-selfpriming", "monoblock": "cat-hero-monoblock",
        "industrial": "cat-hero-industrial", "agricultural": "cat-hero-agri",
        "high-pressure": "cat-hero-highpressure", "special": "cat-hero-special",
    }
    for key, info in CATEGORY_INFO.items():
        build_category_page(key, info, seeds[key])
    # generic reusable template file referenced in project structure
    import shutil
    shutil.copy("centrifugal-pumps.html", "product-category.html")
    print("product-category.html (generic template) written")
