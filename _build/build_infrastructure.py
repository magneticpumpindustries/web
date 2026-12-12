# -*- coding: utf-8 -*-
import build_common as c

head_html = c.head(
    "Infrastructure | Manufacturing Facility &amp; Quality Testing — Magnetics Pump",
    "Explore the Magnetics Pump manufacturing facility, quality testing process and production infrastructure.",
    "infrastructure.html"
)

PROCESS = ["Design", "Material Selection", "Machining", "Assembly", "Testing", "Quality Inspection", "Packaging", "Dispatch"]

def process_html():
    out = ""
    for i, step in enumerate(PROCESS, start=1):
        out += f'<div class="process-step"><div class="dot">{i:02d}</div><span>{step}</span></div>'
    return out

body = f'''
<section class="page-hero">
  <div class="hero-bg"><img src="{c.img('infra-hero',1920,1000)}" alt="Magnetics Pump manufacturing infrastructure" loading="eager"></div>
  <div class="container page-hero-inner" data-reveal>
    <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>Infrastructure</span></div>
    <h1>Infrastructure</h1>
    <p class="lead">Manufacturing, testing and quality infrastructure behind every Magnetics Pump product.</p>
  </div>
</section>

<section class="section" id="manufacturing">
  <div class="container">
    <div class="split">
      <div class="split-copy" data-reveal>
        <span class="eyebrow">Manufacturing Facility</span>
        <h2>Built for Precision Production</h2>
        <p>Our manufacturing facility covers design, machining, assembly and finishing under one roof, supported by quality checkpoints at each stage of production.</p>
        <ul class="check-list">
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Dedicated machining and assembly lines</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Organized warehousing and dispatch area</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>In-line quality inspection stages</li>
        </ul>
      </div>
      <div class="split-media" data-reveal="scale">
        <div class="shape top"></div>
        <img src="{c.img('infra-factory-main',900,1100)}" alt="Magnetics Pump factory production line" loading="lazy">
      </div>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="stats-bar" style="border-color:var(--gray-line);" data-reveal>
      <div class="stat-item" style="border-color:var(--gray-line);"><strong style="color:var(--navy-deep);background:none;-webkit-text-fill-color:var(--navy-deep);" data-count="15" data-suffix="+">0</strong><span style="color:var(--text-mute);">Years of Operation</span></div>
      <div class="stat-item" style="border-color:var(--gray-line);"><strong style="color:var(--navy-deep);background:none;-webkit-text-fill-color:var(--navy-deep);" data-count="50" data-suffix="+">0</strong><span style="color:var(--text-mute);">Product Models</span></div>
      <div class="stat-item" style="border-color:var(--gray-line);"><strong style="color:var(--navy-deep);background:none;-webkit-text-fill-color:var(--navy-deep);" data-count="1000" data-suffix="+">0</strong><span style="color:var(--text-mute);">Units Installed</span></div>
      <div class="stat-item" style="border-color:var(--gray-line);"><strong style="color:var(--navy-deep);background:none;-webkit-text-fill-color:var(--navy-deep);" data-count="25" data-suffix="+">0</strong><span style="color:var(--text-mute);">Industries Served</span></div>
      <div class="stat-item"><strong style="color:var(--navy-deep);background:none;-webkit-text-fill-color:var(--navy-deep);" data-count="30" data-suffix="+">0</strong><span style="color:var(--text-mute);">Markets Served</span></div>
    </div>
  </div>
</section>

<section class="section" id="quality">
  <div class="container">
    <div class="split">
      <div class="split-media" data-reveal="scale">
        <div class="shape top"></div>
        <img src="{c.img('infra-quality-lab',900,1100)}" alt="Quality testing and inspection at Magnetics Pump" loading="lazy">
      </div>
      <div class="split-copy" data-reveal>
        <span class="eyebrow" id="testing">Quality Testing</span>
        <h2>Tested Before It Ships</h2>
        <p>Every product passes through performance testing and inspection before dispatch, using dedicated testing equipment and documented quality control procedures.</p>
        <ul class="check-list">
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Performance and pressure testing</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Dimensional and visual inspection</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Documented quality control checkpoints</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="section-head center" data-reveal>
      <span class="eyebrow">Manufacturing Process</span>
      <h2>From Design to Dispatch</h2>
    </div>
    <div class="process-flow" data-reveal>{process_html()}</div>
  </div>
</section>

<section class="section" id="warehouse">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Facility Highlights</span>
      <h2>Production &amp; Warehousing</h2>
    </div>
    <div class="infra-gallery" data-reveal>
      <img class="tall" src="{c.img('infra-g1',600,900)}" alt="Manufacturing facility view" loading="lazy">
      <img class="wide" src="{c.img('infra-g2',900,450)}" alt="Assembly line" loading="lazy">
      <img src="{c.img('infra-g3',450,450)}" alt="Testing equipment" loading="lazy">
      <img src="{c.img('infra-g4',450,450)}" alt="Quality inspection" loading="lazy">
      <img class="wide" src="{c.img('infra-g5',900,450)}" alt="Warehousing area" loading="lazy">
      <img src="{c.img('infra-g6',450,450)}" alt="Machining floor" loading="lazy">
      <img src="{c.img('infra-g7',450,450)}" alt="Dispatch area" loading="lazy">
    </div>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="cta-band" data-reveal="scale">
      <span class="eyebrow" style="justify-content:center;">See It in Person</span>
      <h2>Visit Our Manufacturing Facility</h2>
      <p>Get in touch to schedule a visit or learn more about our production capability.</p>
      <div class="cta-actions">
        <a href="contact.html" class="btn btn-primary">Contact Us</a>
        <a href="gallery.html" class="btn btn-outline">View Full Gallery</a>
      </div>
    </div>
  </div>
</section>
'''

with open("infrastructure.html", "w", encoding="utf-8") as f:
    f.write(c.page("page-infrastructure", head_html, body))

print("infrastructure.html written")
