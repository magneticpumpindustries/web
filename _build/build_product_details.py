# -*- coding: utf-8 -*-
import build_common as c

head_html = c.head(
    "Magnetics MP-01 Industrial Centrifugal Pump | Magnetics Pump",
    "Technical specifications, features and applications for the Magnetics MP-01 industrial centrifugal pump.",
    "product-details.html"
)

body = f'''
<section style="padding-top:var(--header-h);background:var(--gray-light);">
  <div class="container" style="padding-top:32px;">
    <div class="breadcrumb" style="color:var(--text-mute);">
      <a href="index.html" style="color:var(--text-mute);">Home</a><span>/</span>
      <a href="products.html" style="color:var(--text-mute);">Products</a><span>/</span>
      <a href="centrifugal-pumps.html" style="color:var(--text-mute);">Centrifugal Pumps</a><span>/</span>
      <span style="color:var(--blue-primary);">Magnetics MP-01</span>
    </div>
  </div>
</section>

<section class="section" style="padding-top:44px;">
  <div class="container">
    <div class="pd-layout">
      <div data-reveal>
        <div class="pd-gallery-main"><img src="{c.img('mp01-detail-main',900,700)}" alt="Magnetics MP-01 industrial centrifugal pump" data-pd-main></div>
        <div class="pd-thumbs">
          <img src="{c.img('mp01-detail-main',200,150)}" alt="MP-01 view 1" data-pd-thumb data-full="{c.img('mp01-detail-main',900,700)}" class="active">
          <img src="{c.img('mp01-detail-side',200,150)}" alt="MP-01 view 2" data-pd-thumb data-full="{c.img('mp01-detail-side',900,700)}">
          <img src="{c.img('mp01-detail-closeup',200,150)}" alt="MP-01 close-up" data-pd-thumb data-full="{c.img('mp01-detail-closeup',900,700)}">
          <img src="{c.img('mp01-detail-install',200,150)}" alt="MP-01 installation" data-pd-thumb data-full="{c.img('mp01-detail-install',900,700)}">
        </div>
      </div>
      <div class="pd-info" data-reveal>
        <span class="cat">Centrifugal Pumps</span>
        <h1>Magnetics MP-01</h1>
        <p class="lead">Industrial centrifugal pump engineered for continuous high-flow duty in process applications, combining efficient hydraulics with a rugged build for demanding operating environments.</p>
        <div class="spec-mini" style="border:none;padding:0 0 24px;">
          <div><strong>450 LPM</strong><span>Flow Rate</span></div>
          <div><strong>38 M</strong><span>Head</span></div>
          <div><strong>5 HP</strong><span>Motor Power</span></div>
          <div><strong>2900</strong><span>RPM</span></div>
        </div>
        <a href="#" class="btn btn-primary">Download Brochure
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3v12m0 0-4-4m4 4 4-4M4 21h16"/></svg>
        </a>
        <a href="contact.html" class="btn btn-dark-outline">Request Quotation</a>
      </div>
    </div>

    <div class="pd-tabs" data-tabs>
      <button class="pd-tab-btn active" data-tab-btn="overview">Overview</button>
      <button class="pd-tab-btn" data-tab-btn="specs">Technical Specifications</button>
      <button class="pd-tab-btn" data-tab-btn="features">Features</button>
      <button class="pd-tab-btn" data-tab-btn="applications">Applications</button>
    </div>

    <div data-tabs>
      <div class="pd-tab-pane active" data-tab-pane="overview">
        <p style="max-width:760px;font-size:1.02rem;">The Magnetics MP-01 is an industrial centrifugal pump designed for continuous-duty process applications where consistent flow and head performance are essential. Its hydraulic profile is optimized for efficiency across its rated operating range, and its construction is built to withstand sustained industrial use. Placeholder overview text — replace with verified product copy.</p>
      </div>
      <div class="pd-tab-pane" data-tab-pane="specs">
        <table class="spec-table">
          <tr><td>Model</td><td>MP-01</td></tr>
          <tr><td>Motor Power</td><td>5 HP</td></tr>
          <tr><td>Flow Rate</td><td>450 LPM</td></tr>
          <tr><td>Head</td><td>38 M</td></tr>
          <tr><td>Speed</td><td>2900 RPM</td></tr>
          <tr><td>Phase</td><td>3 Phase</td></tr>
          <tr><td>Inlet / Outlet</td><td>50mm / 40mm</td></tr>
          <tr><td>Material</td><td>Cast Iron Body, SS Impeller</td></tr>
          <tr><td>Application</td><td>Industrial Process</td></tr>
        </table>
        <p style="margin-top:16px;font-size:.85rem;">Specifications shown are representative placeholders. Replace with verified factory-tested performance data before publishing.</p>
      </div>
      <div class="pd-tab-pane" data-tab-pane="features">
        <ul class="feature-list-grid">
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Precision-balanced impeller for stable flow</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Heavy-duty cast iron body construction</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Mechanical seal for leak-resistant operation</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Factory tested before dispatch</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Designed for continuous duty cycles</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Compatible with standard piping fittings</li>
        </ul>
      </div>
      <div class="pd-tab-pane" data-tab-pane="applications">
        <ul class="feature-list-grid">
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Industrial process water circulation</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Manufacturing plant utilities</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Water treatment facilities</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Commercial building services</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Related</span>
      <h2>You May Also Consider</h2>
    </div>
    <div class="product-grid" data-reveal>
'''

from build_products import PRODUCTS, product_card
related = [p for p in PRODUCTS if p["slug"] in ("mp-07", "mp-02", "mp-11")]
body += "".join(product_card(p) for p in related)
body += '''
    </div>
  </div>
</section>
'''

with open("product-details.html", "w", encoding="utf-8") as f:
    f.write(c.page("page-product-details", head_html, body))

print("product-details.html written")
