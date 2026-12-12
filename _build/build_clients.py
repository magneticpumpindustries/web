# -*- coding: utf-8 -*-
import build_common as c

head_html = c.head(
    "Clients | Trusted By Industry — Magnetics Pump",
    "See the industries and clients Magnetics Pump proudly serves, along with customer testimonials.",
    "clients.html"
)

CLIENT_NAMES = ["Vertex Industries", "Novara Agritech", "Bluecrest Infra", "Kestrel Chemicals", "Ridgeline Water", "Ferro Manufacturing", "Aravalli Construction", "Sunridge Foods", "Meridian Pharma", "Orbit Utilities"]

def client_logos():
    return "".join(f'<div class="client-logo">{n}</div>' for n in CLIENT_NAMES)

TESTIMONIALS = [
    dict(name="R. Sharma", company="Vertex Industries", industry="Manufacturing", quote="The pump has run continuously in our plant with minimal maintenance since installation. Placeholder testimonial — replace with real customer feedback.", init="RS"),
    dict(name="A. Verma", company="Novara Agritech", industry="Agriculture", quote="Reliable performance across our irrigation network, and the technical team was responsive during installation. Placeholder testimonial.", init="AV"),
    dict(name="S. Iyer", company="Bluecrest Infra", industry="Infrastructure", quote="Straightforward pump selection process and good after-sales support when we had questions. Placeholder testimonial.", init="SI"),
    dict(name="P. Nair", company="Kestrel Chemicals", industry="Chemical", quote="The high pressure pump has handled our process requirements well within its rated specifications. Placeholder testimonial.", init="PN"),
]

def testimonial_slide(t):
    stars = "".join('<svg viewBox="0 0 24 24"><path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/></svg>' for _ in range(5))
    return f'''<div class="slider-slide" style="padding:0 12px;">
  <div class="testimonial-card">
    <div class="stars">{stars}</div>
    <blockquote>&ldquo;{t['quote']}&rdquo;</blockquote>
    <div class="testi-person">
      <div class="avatar">{t['init']}</div>
      <div><strong>{t['name']}</strong><span>{t['company']} &middot; {t['industry']}</span></div>
    </div>
  </div>
</div>'''

body = f'''
<section class="page-hero">
  <div class="hero-bg"><img src="{c.img('clients-hero',1920,1000)}" alt="Magnetics Pump clients and industry partners" loading="eager"></div>
  <div class="container page-hero-inner" data-reveal>
    <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>Clients</span></div>
    <h1>Trusted By Industry</h1>
    <p class="lead">Placeholder client logos shown below — structured so real client logos can be substituted directly.</p>
  </div>
</section>

<section class="section-sm">
  <div class="container">
    <div class="marquee" data-reveal>
      <div class="marquee-track">{client_logos()}{client_logos()}</div>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Project Highlights</span>
      <h2>Where Our Pumps Work</h2>
      <p>Placeholder project highlights — replace with real project case studies and client names once available.</p>
    </div>
    <div class="icon-card-grid" data-reveal>
      <div class="icon-card"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 21V9l6-4 6 4v12"/></svg></div><h3>[Project Name]</h3><p>[Industry] &middot; [Location]. Short placeholder description of the project scope and pump application.</p></div>
      <div class="icon-card"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2v8"/><path d="M8 6l4 4 4-4"/></svg></div><h3>[Project Name]</h3><p>[Industry] &middot; [Location]. Short placeholder description of the project scope and pump application.</p></div>
      <div class="icon-card"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11Z"/></svg></div><h3>[Project Name]</h3><p>[Industry] &middot; [Location]. Short placeholder description of the project scope and pump application.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center" data-reveal>
      <span class="eyebrow">Testimonials</span>
      <h2>What Our Customers Say</h2>
      <p>Sample placeholder testimonials — replace with verified customer feedback.</p>
    </div>
    <div class="slider-track-wrap" data-slider data-per-view="1" data-autoplay="true" data-interval="5500" style="max-width:760px;margin:0 auto;" data-reveal>
      <div class="slider-track">
        {"".join(testimonial_slide(t) for t in TESTIMONIALS)}
      </div>
    </div>
    <div class="slider-dots" data-dots></div>
  </div>
</section>
'''

with open("clients.html", "w", encoding="utf-8") as f:
    f.write(c.page("page-clients", head_html, body))

print("clients.html written")
