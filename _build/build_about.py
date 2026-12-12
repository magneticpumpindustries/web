# -*- coding: utf-8 -*-
import build_common as c

head_html = c.head(
    "About Us | Magnetics Pump — Engineering Flow, Powering Progress",
    "Learn about Magnetics Pump's engineering approach, mission, vision and values as an industrial pump manufacturer.",
    "about.html"
)

body = f'''
<section class="page-hero">
  <div class="hero-bg"><img src="{c.img('about-hero-factory',1920,1000)}" alt="Magnetics Pump engineering team at the manufacturing facility" loading="eager"></div>
  <div class="container page-hero-inner" data-reveal>
    <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>About</span></div>
    <h1>Who We Are</h1>
    <p class="lead">An industrial pump manufacturer built on engineering discipline, quality control and long-term customer relationships.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split">
      <div class="split-media" data-reveal="scale">
        <div class="shape top"></div>
        <img src="{c.img('about-factory-floor',900,1100)}" alt="Magnetics Pump manufacturing floor" loading="lazy">
      </div>
      <div class="split-copy" data-reveal>
        <span class="eyebrow">Our Story</span>
        <h2>Engineering Pumps. Building Trust.</h2>
        <p>Magnetics Pump was established to design and manufacture industrial pumps that combine engineering precision with dependable, real-world performance. [Company history placeholder — replace with founding story, milestones and background.]</p>
        <p>Today, our team works across product design, manufacturing, quality testing and after-sales support to deliver pumping solutions for agriculture, infrastructure, water systems and industrial process applications.</p>
      </div>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="value-grid" data-reveal>
      <div class="value-cell">
        <span class="eyebrow">Our Mission</span>
        <p style="color:var(--text-dark);font-weight:500;">To engineer reliable, efficient pumping solutions that help our customers run their operations with confidence, backed by responsive technical support.</p>
      </div>
      <div class="value-cell">
        <span class="eyebrow">Our Vision</span>
        <p style="color:var(--text-dark);font-weight:500;">To be recognized as a dependable industrial pump manufacturer known for engineering quality, product durability and long-term customer partnership.</p>
      </div>
      <div class="value-cell">
        <span class="eyebrow">Our Values</span>
        <p style="color:var(--text-dark);font-weight:500;">Engineering integrity, quality without compromise, transparent communication and continuous improvement across every product we build.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Our Journey</span>
      <h2>Company Timeline</h2>
      <p>[Timeline milestones are placeholders — replace with actual company history and dates.]</p>
    </div>
    <div class="timeline" data-reveal>
      <div class="timeline-item"><span class="yr">[Year] — Beginning</span><h3>Company Founded</h3><p>Magnetics Pump began operations with a focus on engineering-led pump manufacturing. [Placeholder — replace with real founding details.]</p></div>
      <div class="timeline-item"><span class="yr">[Year] — Growth</span><h3>Facility &amp; Team Expansion</h3><p>Expanded manufacturing capacity and engineering team to serve a growing customer base. [Placeholder content.]</p></div>
      <div class="timeline-item"><span class="yr">[Year] — Product Expansion</span><h3>Broader Product Range</h3><p>Extended the product line to cover additional pump categories and industrial applications. [Placeholder content.]</p></div>
      <div class="timeline-item"><span class="yr">[Year] — Technology</span><h3>Technology Development</h3><p>Invested in updated manufacturing and testing technology to improve product consistency. [Placeholder content.]</p></div>
      <div class="timeline-item"><span class="yr">Today — Current Operations</span><h3>Serving Industry Nationwide</h3><p>Magnetics Pump continues to manufacture and support pumping solutions across multiple industries. [Placeholder content.]</p></div>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="section-head center" data-reveal>
      <span class="eyebrow">Why Choose Us</span>
      <h2>Six Reasons Customers Choose Magnetics Pump</h2>
    </div>
    <div class="icon-card-grid" data-reveal>
      <div class="icon-card"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m12 2 8 4v6c0 5-3.4 8.6-8 10-4.6-1.4-8-5-8-10V6z"/></svg></div><h3>Quality Engineering</h3><p>Every product is engineered to documented specifications and inspected before dispatch.</p></div>
      <div class="icon-card"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M13 2 4 14h6l-1 8 9-12h-6z"/></svg></div><h3>Reliable Performance</h3><p>Built for continuous duty cycles across demanding operating environments.</p></div>
      <div class="icon-card"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/></svg></div><h3>Advanced Manufacturing</h3><p>Modern production processes with in-line quality checkpoints at every stage.</p></div>
      <div class="icon-card"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21v-7a8 8 0 0 1 16 0v7"/><path d="M4 21h16"/></svg></div><h3>Technical Expertise</h3><p>An engineering team that supports correct pump selection for your application.</p></div>
      <div class="icon-card"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg></div><h3>Customer Support</h3><p>Responsive after-sales service and field troubleshooting support.</p></div>
      <div class="icon-card"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2v20M2 12h20"/><circle cx="12" cy="12" r="9"/></svg></div><h3>Customized Solutions</h3><p>Engineered configurations for specialized flow, head and application requirements.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cta-band" data-reveal="scale">
      <span class="eyebrow" style="justify-content:center;">Work With Us</span>
      <h2>Let's Build the Right Pumping Solution for Your Application.</h2>
      <p>Talk to our team about your pumping requirements — we'll help you specify the right solution.</p>
      <div class="cta-actions">
        <a href="contact.html" class="btn btn-primary">Request a Quote</a>
        <a href="products.html" class="btn btn-outline">View Products</a>
      </div>
    </div>
  </div>
</section>
'''

with open("about.html", "w", encoding="utf-8") as f:
    f.write(c.page("page-about", head_html, body))

print("about.html written")
