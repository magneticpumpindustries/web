# -*- coding: utf-8 -*-
import build_common as c

head_html = c.head(
    "Services | Pump Selection, Installation, Maintenance &amp; Repair — Magnetics Pump",
    "Magnetics Pump services include pump selection consultation, installation support, maintenance, repair and overhauling, customized solutions and technical support.",
    "services.html"
)

SERVICES = [
    dict(num="01", title="Pump Selection &amp; Consultation", desc="Our engineering team helps you evaluate flow, head, application and site conditions to select the pumping solution that fits your requirement.", seed="service-consult",
         points=["Application &amp; site assessment", "Flow and head calculation support", "Model comparison and recommendation"]),
    dict(num="02", title="Installation Support", desc="Professional guidance on correct pump installation, alignment and commissioning to ensure the system performs as designed from day one.", seed="service-install",
         points=["Installation planning guidance", "Commissioning support", "Site safety and alignment checks"]),
    dict(num="03", title="Maintenance &amp; Service", desc="Scheduled maintenance and troubleshooting support to keep your pumping systems running reliably and reduce unplanned downtime.", seed="service-maintenance",
         points=["Preventive maintenance guidance", "Troubleshooting support", "Performance monitoring advice"]),
    dict(num="04", title="Repair &amp; Overhauling", desc="Repair and refurbishment services to restore pump performance and extend the working life of existing equipment.", seed="service-repair",
         points=["Component-level repair", "Full pump overhauling", "Genuine spare parts support"]),
    dict(num="05", title="Customized Pumping Solutions", desc="Engineering support for specialized flow, head, material or configuration requirements outside our standard product range.", seed="service-custom",
         points=["Custom hydraulic configuration", "Material &amp; construction options", "Application-specific engineering"]),
    dict(num="06", title="Technical Support", desc="Ongoing technical assistance for application questions, system troubleshooting and product-related queries.", seed="service-support",
         points=["Phone &amp; on-site technical assistance", "Application troubleshooting", "Documentation &amp; specification support"]),
]

def service_row(s, i):
    reverse = " reverse" if i % 2 else ""
    pts = "".join(f'<li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>{p}</li>' for p in s["points"])
    return f'''<div class="service-row{reverse}" data-reveal>
  <div class="service-media"><img src="{c.img(s['seed'],800,600)}" alt="{s['title']}" loading="lazy"></div>
  <div class="service-copy">
    <span class="service-num">{s['num']} /06</span>
    <h3>{s['title']}</h3>
    <p>{s['desc']}</p>
    <ul>{pts}</ul>
  </div>
</div>'''

body = f'''
<section class="page-hero">
  <div class="hero-bg"><img src="{c.img('services-hero',1920,1000)}" alt="Magnetics Pump technical service and support" loading="eager"></div>
  <div class="container page-hero-inner" data-reveal>
    <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>Services</span></div>
    <h1>Services</h1>
    <p class="lead">From pump selection to installation, maintenance and repair — end-to-end support for your pumping systems.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    {"".join(service_row(s, i) for i, s in enumerate(SERVICES))}
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="section-head center" data-reveal>
      <span class="eyebrow">Industries We Serve</span>
      <h2>Applications Across Sectors</h2>
    </div>
    <div class="industry-strip" data-reveal>
      <div class="industry-cell"><svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v8"/><path d="M8 6l4 4 4-4"/><path d="M4 22c0-5 3.6-9 8-9s8 4 8 9"/></svg><span>Agriculture</span></div>
      <div class="industry-cell"><svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11Z"/></svg><span>Water Supply</span></div>
      <div class="industry-cell"><svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="m3 21 9-9 9 9"/><path d="M12 12V3l6 4"/></svg><span>Construction</span></div>
      <div class="industry-cell"><svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21V9l6-4 6 4v12"/><path d="M9 21v-6h4v6M15 9h6v12h-6"/></svg><span>Manufacturing</span></div>
      <div class="industry-cell"><svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/></svg><span>Chemical</span></div>
      <div class="industry-cell"><svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M8 12h8M12 8v8"/></svg><span>Pharmaceutical</span></div>
      <div class="industry-cell"><svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7h18M3 12h18M3 17h18"/></svg><span>Food Processing</span></div>
      <div class="industry-cell"><svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="16" height="16" rx="2"/><path d="M9 21v-6h6v6"/></svg><span>HVAC</span></div>
      <div class="industry-cell"><svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M2 20h20M4 20V10l8-6 8 6v10"/></svg><span>Infrastructure</span></div>
      <div class="industry-cell"><svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v4M12 18v4M4.9 4.9l2.8 2.8M16.3 16.3l2.8 2.8M2 12h4M18 12h4M4.9 19.1l2.8-2.8M16.3 7.7l2.8-2.8"/></svg><span>Irrigation</span></div>
      <div class="industry-cell"><svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M6 20h12M8 20V10l4-6 4 6v10"/></svg><span>Mining</span></div>
      <div class="industry-cell"><svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.9l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.9-.3 1.7 1.7 0 0 0-1 1.6V21a2 2 0 1 1-4 0v-.2a1.7 1.7 0 0 0-1.1-1.6 1.7 1.7 0 0 0-1.9.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.9 1.7 1.7 0 0 0-1.6-1H3a2 2 0 1 1 0-4h.2a1.7 1.7 0 0 0 1.6-1 1.7 1.7 0 0 0-.3-1.9l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.9.3H9a1.7 1.7 0 0 0 1-1.6V3a2 2 0 1 1 4 0v.2a1.7 1.7 0 0 0 1 1.6 1.7 1.7 0 0 0 1.9-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.9V9a1.7 1.7 0 0 0 1.6 1H21a2 2 0 1 1 0 4h-.2a1.7 1.7 0 0 0-1.6 1z"/></svg><span>Industrial Utilities</span></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cta-band" data-reveal="scale">
      <span class="eyebrow" style="justify-content:center;">Need Technical Support?</span>
      <h2>Talk to Our Service Team</h2>
      <p>Whether it's pump selection, installation or repair — our team is ready to help.</p>
      <div class="cta-actions">
        <a href="contact.html" class="btn btn-primary">Request a Quote</a>
        <a href="contact.html" class="btn btn-outline">Contact Us</a>
      </div>
    </div>
  </div>
</section>
'''

with open("services.html", "w", encoding="utf-8") as f:
    f.write(c.page("page-services", head_html, body))

print("services.html written")
