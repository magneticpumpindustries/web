# -*- coding: utf-8 -*-
import build_common as c

HEAD_EXTRA = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Magnetics Pump",
  "description": "Industrial pump manufacturer offering centrifugal, submersible, monoblock, agricultural and high pressure pumping solutions.",
  "url": "https://www.magneticspump.example/",
  "logo": "https://www.magneticspump.example/images/logo/logo.svg"
}
</script>'''

head_html = c.head(
    "Magnetics Pump | Industrial Pump Manufacturer &amp; Pumping Solutions",
    "Magnetics Pump engineers and manufactures centrifugal, submersible, monoblock, agricultural and high-pressure pumps for industrial, agricultural and infrastructure applications.",
    "index.html",
    HEAD_EXTRA
)

FLOW_SVG = '''<svg class="flow-line-svg" viewBox="0 0 1440 900" preserveAspectRatio="none" aria-hidden="true">
  <defs>
    <linearGradient id="flowGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#19A7FF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#19A7FF" stop-opacity="1"/>
      <stop offset="100%" stop-color="#19A7FF" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <path class="dash" d="M-100 180 C 300 180, 300 340, 650 340 S 1000 500, 1500 500"/>
  <path class="dash" d="M-100 620 C 250 620, 350 460, 700 460 S 1100 260, 1500 260" style="animation-delay:-1.5s"/>
  <path class="dash" d="M-100 760 C 400 760, 500 700, 900 700 S 1200 800, 1500 800" style="animation-delay:-2.6s"/>
</svg>'''

PRODUCT_CARD_TEMPLATE = '''<div class="product-card">
  <div class="product-media"><span class="product-tag">{tag}</span><img src="{img}" alt="{name} - {cat}" loading="lazy"></div>
  <div class="product-body">
    <span class="cat">{cat}</span>
    <h3>{name}</h3>
    <p>{desc}</p>
    <div class="spec-mini">
      <div><strong>{flow}</strong><span>Flow</span></div>
      <div><strong>{head}</strong><span>Head</span></div>
      <div><strong>{power}</strong><span>Power</span></div>
    </div>
    <div class="product-actions">
      <a href="{slug}" class="btn btn-primary btn-sm">View Details</a>
      <a href="#" class="btn btn-dark-outline btn-sm">Enquire Now</a>
    </div>
  </div>
</div>'''

INDUSTRY_CELL = '<div class="industry-cell"><svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round">{path}</svg><span>{label}</span></div>'

NEWS_CARD = '''<article class="news-card">
  <div class="news-media"><img src="{img}" alt="{title}" loading="lazy"><div class="news-date"><strong>{date}</strong><span>{mon}</span></div></div>
  <div class="news-body">
    <span class="cat">{cat}</span>
    <h3>{title}</h3>
    <p>{desc}</p>
    <a href="news.html" class="read-more">Read More <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
  </div>
</article>'''

body = f'''
<section class="hero page-home">
  <div class="hero-bg"><img src="{c.img('pump-hero-facility',1920,1080)}" alt="Magnetics Pump industrial manufacturing facility with pump systems" loading="eager"></div>
  <div class="hero-grid"></div>
  {FLOW_SVG}
  <div class="container hero-inner" data-reveal>
    <span class="eyebrow">Industrial Pump Manufacturer</span>
    <h1>Engineering Flow. <em>Powering Progress.</em></h1>
    <p class="lead">Advanced pumping solutions engineered for performance, reliability and long-term efficiency — built for industry, agriculture and infrastructure.</p>
    <div class="hero-actions">
      <a href="products.html" class="btn btn-primary">Explore Products
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
      </a>
      <a href="contact.html" class="btn btn-outline">Request a Quote</a>
    </div>
    <div class="hero-meta">
      <div><strong>15+</strong><span>Years Engineering</span></div>
      <div><strong>50+</strong><span>Pump Solutions</span></div>
      <div><strong>1000+</strong><span>Installations</span></div>
      <div><strong>25+</strong><span>Industries Served</span></div>
    </div>
  </div>
  <div class="scroll-cue"><span>Scroll</span><span class="line"></span></div>
</section>

<section class="section-sm section-dark">
  <div class="container">
    <div class="stats-bar" data-reveal>
      <div class="stat-item"><strong data-count="15" data-suffix="+">0</strong><span>Years of Engineering Excellence</span></div>
      <div class="stat-item"><strong data-count="50" data-suffix="+">0</strong><span>Pump Solutions</span></div>
      <div class="stat-item"><strong data-count="1000" data-suffix="+">0</strong><span>Successful Installations</span></div>
      <div class="stat-item"><strong data-count="25" data-suffix="+">0</strong><span>Industries Served</span></div>
      <div class="stat-item"><strong data-count="30" data-suffix="+">0</strong><span>Cities / Markets Served</span></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split">
      <div class="split-media" data-reveal="scale">
        <div class="shape top"></div>
        <img src="{c.img('factory-engineer-inspect',900,1100)}" alt="Engineer inspecting industrial pump on the Magnetics Pump production floor" loading="lazy">
        <div class="badge-float"><strong>15+</strong><span>Years of<br>Experience</span></div>
      </div>
      <div class="split-copy" data-reveal>
        <span class="eyebrow">Who We Are</span>
        <h2>Engineering Pumps. Building Trust.</h2>
        <p>Magnetics Pump designs and manufactures a comprehensive range of industrial pumps and pumping systems, combining precision engineering with rigorous quality control at every stage of production.</p>
        <p>From agricultural water management to heavy industrial process applications, our team works closely with customers to specify, install and support pumping solutions that perform reliably over the long term.</p>
        <ul class="check-list">
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>In-house engineering and manufacturing</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Rigorous testing and quality inspection</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>Dedicated after-sales technical support</li>
        </ul>
        <a href="about.html" class="btn btn-dark-outline">Discover Magnetics Pump
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
        </a>
      </div>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="eyebrow">What We Build</span>
      <h2>Our Pumping Solutions</h2>
      <p>A complete range of pumps engineered for industrial, agricultural and infrastructure applications — built to be selected, specified and trusted.</p>
    </div>
    <div class="category-grid" data-reveal>
      <a href="centrifugal-pumps.html" class="cat-card big">
        <img src="{c.img('centrifugal-pump-cat',900,900)}" alt="Centrifugal pump range" loading="lazy">
        <div class="cat-content"><span class="num">01</span><h3>Centrifugal Pumps</h3><p>High-efficiency centrifugal pumps for continuous industrial and municipal duty.</p><a>Explore <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></div>
      </a>
      <a href="submersible-pumps.html" class="cat-card">
        <img src="{c.img('submersible-pump-cat',600,600)}" alt="Submersible pump range" loading="lazy">
        <div class="cat-content"><span class="num">02</span><h3>Submersible Pumps</h3><a>Explore <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></div>
      </a>
      <a href="self-priming-pumps.html" class="cat-card">
        <img src="{c.img('self-priming-pump-cat',600,600)}" alt="Self priming pump range" loading="lazy">
        <div class="cat-content"><span class="num">03</span><h3>Self Priming Pumps</h3><a>Explore <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></div>
      </a>
      <a href="monoblock-pumps.html" class="cat-card">
        <img src="{c.img('monoblock-pump-cat',600,600)}" alt="Monoblock pump range" loading="lazy">
        <div class="cat-content"><span class="num">04</span><h3>Monoblock Pumps</h3><a>Explore <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></div>
      </a>
      <a href="agricultural-pumps.html" class="cat-card">
        <img src="{c.img('agricultural-pump-cat',600,600)}" alt="Agricultural pump range" loading="lazy">
        <div class="cat-content"><span class="num">05</span><h3>Agricultural Pumps</h3><a>Explore <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></div>
      </a>
      <a href="high-pressure-pumps.html" class="cat-card">
        <img src="{c.img('high-pressure-pump-cat',600,600)}" alt="High pressure pump range" loading="lazy">
        <div class="cat-content"><span class="num">06</span><h3>High Pressure Pumps</h3><a>Explore <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></div>
      </a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Featured Products</span>
      <h2>Built for Performance</h2>
      <p>A closer look at some of our core models — specified for real industrial, agricultural and commercial duty.</p>
    </div>
    <div class="product-grid" data-reveal>
      {"".join(PRODUCT_CARD_TEMPLATE.format(**p) for p in [
          dict(img=c.img('mp01-product',700,600), tag='Industrial', cat='Centrifugal Pumps', name='Magnetics MP-01', desc='Industrial centrifugal pump built for continuous high-flow duty in process applications.', flow='450 LPM', head='38 M', power='5 HP', slug='product-details.html'),
          dict(img=c.img('mp02-product',700,600), tag='Heavy Duty', cat='Monoblock Pumps', name='Magnetics MP-02', desc='Heavy duty monoblock pump engineered for compact installation and reliable output.', flow='320 LPM', head='30 M', power='3 HP', slug='product-details.html'),
          dict(img=c.img('mp03-product',700,600), tag='High Pressure', cat='High Pressure Pumps', name='Magnetics MP-03', desc='High pressure pump designed for demanding fire-fighting and process transfer duty.', flow='500 LPM', head='80 M', power='10 HP', slug='product-details.html'),
          dict(img=c.img('mp04-product',700,600), tag='Agriculture', cat='Agricultural Pumps', name='Magnetics MP-04', desc='Agricultural water pump built for irrigation systems and field-level reliability.', flow='600 LPM', head='24 M', power='7.5 HP', slug='product-details.html'),
          dict(img=c.img('mp05-product',700,600), tag='Submersible', cat='Submersible Pumps', name='Magnetics MP-05', desc='Submersible pump engineered for borewell and deep-set water extraction applications.', flow='210 LPM', head='60 M', power='5 HP', slug='product-details.html'),
          dict(img=c.img('mp06-product',700,600), tag='Self Priming', cat='Self Priming Pumps', name='Magnetics MP-06', desc='Self priming pump suited to applications with intermittent suction lift requirements.', flow='380 LPM', head='28 M', power='5 HP', slug='product-details.html'),
      ])}
    </div>
  </div>
</section>

<section class="section-sm">
  <div class="container">
    <div class="icon-card-grid" data-reveal>
      <div class="icon-card">
        <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m12 2 8 4v6c0 5-3.4 8.6-8 10-4.6-1.4-8-5-8-10V6z"/></svg></div>
        <h3>Quality Engineering</h3><p>Every pump is designed to documented technical specifications and tested before dispatch.</p>
      </div>
      <div class="icon-card">
        <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M13 2 4 14h6l-1 8 9-12h-6z"/></svg></div>
        <h3>Reliable Performance</h3><p>Built for continuous duty cycles across industrial, agricultural and commercial environments.</p>
      </div>
      <div class="icon-card">
        <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/></svg></div>
        <h3>Advanced Manufacturing</h3><p>Modern production, machining and assembly processes with in-line quality checkpoints.</p>
      </div>
      <div class="icon-card">
        <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21v-7a8 8 0 0 1 16 0v7"/><path d="M4 21h16"/></svg></div>
        <h3>Technical Expertise</h3><p>An engineering team that supports correct pump selection for the application at hand.</p>
      </div>
      <div class="icon-card">
        <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg></div>
        <h3>Customer Support</h3><p>Responsive after-sales service, spares availability and field troubleshooting support.</p>
      </div>
      <div class="icon-card">
        <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2v20M2 12h20"/><circle cx="12" cy="12" r="9"/></svg></div>
        <h3>Customized Solutions</h3><p>Engineered configurations for specialized flow, head and application requirements.</p>
      </div>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="section-head center" data-reveal>
      <span class="eyebrow">Industries Served</span>
      <h2>Trusted Across Sectors</h2>
    </div>
    <div class="industry-strip" data-reveal>
      {"".join(INDUSTRY_CELL.format(label=l, path=p) for l, p in [
        ("Agriculture",'<path d="M12 2v8"/><path d="M8 6l4 4 4-4"/><path d="M4 22c0-5 3.6-9 8-9s8 4 8 9"/>'),
        ("Water Supply",'<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11Z"/>'),
        ("Construction",'<path d="m3 21 9-9 9 9"/><path d="M12 12V3l6 4"/>'),
        ("Manufacturing",'<path d="M3 21V9l6-4 6 4v12"/><path d="M9 21v-6h4v6M15 9h6v12h-6"/>'),
        ("Chemical",'<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/>'),
        ("Pharmaceutical",'<circle cx="12" cy="12" r="9"/><path d="M8 12h8M12 8v8"/>'),
      ])}
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Gallery</span>
      <h2>Inside Magnetics Pump</h2>
    </div>
    <div class="slider-track-wrap" data-slider data-per-view="4" data-autoplay="true" data-interval="3800" data-reveal>
      <div class="slider-track">
        {"".join('<div class="slider-slide" style="padding:0 8px;"><img src="' + c.img('home-gallery-'+str(i),500,380) + '" alt="Magnetics Pump facility gallery image ' + str(i) + '" style="width:100%;height:260px;object-fit:cover;border-radius:12px;" loading="lazy"></div>' for i in range(1,9))}
      </div>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="eyebrow">News</span>
      <h2>Latest From Magnetics Pump</h2>
    </div>
    <div class="news-grid" data-reveal>
      {"".join(NEWS_CARD.format(**n) for n in [
        dict(img=c.img('news-launch',700,470), date='12', mon='Jul', cat='Product Launch', title='Magnetics Pump Launches New High-Pressure Series', desc='A new range engineered for demanding fire-fighting and process transfer applications.'),
        dict(img=c.img('news-expansion',700,470), date='28', mon='Jun', cat='Expansion', title='Manufacturing Capacity Expansion Underway', desc='Additional machining and assembly lines to support growing product demand.'),
        dict(img=c.img('news-exhibition',700,470), date='05', mon='May', cat='Exhibition', title='Magnetics Pump at Industrial Engineering Expo', desc='Showcasing our latest pumping technology and engineering capability to visitors.'),
      ])}
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cta-band" data-reveal="scale">
      <span class="eyebrow" style="justify-content:center;">Talk To Our Team</span>
      <h2>Let's Build the Right Pumping Solution for Your Application.</h2>
      <p>Talk to our team about your pumping requirements — we'll help you specify the right solution.</p>
      <div class="cta-actions">
        <a href="contact.html" class="btn btn-primary">Request a Quote</a>
        <a href="contact.html" class="btn btn-outline">Contact Us</a>
      </div>
    </div>
  </div>
</section>
'''

with open("index.html", "w", encoding="utf-8") as f:
    f.write(c.page("page-home", head_html, body))

print("index.html written")
