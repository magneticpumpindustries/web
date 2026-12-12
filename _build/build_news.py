# -*- coding: utf-8 -*-
import build_common as c

head_html = c.head(
    "News | Latest Updates from Magnetics Pump",
    "Company news, product launches, exhibitions and milestones from Magnetics Pump.",
    "news.html"
)

NEWS = [
    dict(seed="news-launch", date="12", mon="Jul", cat="Product Launch", title="Magnetics Pump Launches New High-Pressure Series", desc="A new range engineered for demanding fire-fighting and process transfer applications, expanding our high pressure lineup."),
    dict(seed="news-expansion", date="28", mon="Jun", cat="Expansion", title="Manufacturing Capacity Expansion Underway", desc="Additional machining and assembly lines are being added to support growing product demand across regions."),
    dict(seed="news-exhibition", date="05", mon="May", cat="Exhibition", title="Magnetics Pump at Industrial Engineering Expo", desc="Our team showcased the latest pumping technology and engineering capability to visitors at this year's expo."),
    dict(seed="news-tech", date="19", mon="Apr", cat="Technology", title="New Testing Equipment Added to Quality Lab", desc="Upgraded performance testing equipment now supports more precise validation before products are dispatched."),
    dict(seed="news-project", date="02", mon="Apr", cat="Customer Project", title="Supporting a Large-Scale Irrigation Rollout", desc="Magnetics Pump agricultural pumps were specified for a multi-site irrigation project. Placeholder case summary."),
    dict(seed="news-milestone", date="14", mon="Mar", cat="Milestone", title="Marking Another Year of Operations", desc="A brief look back at recent milestones as our team continues to grow its manufacturing and engineering capability."),
]

def news_card(n):
    return f'''<article class="news-card" data-reveal>
  <div class="news-media"><img src="{c.img(n['seed'],700,470)}" alt="{n['title']}" loading="lazy"><div class="news-date"><strong>{n['date']}</strong><span>{n['mon']}</span></div></div>
  <div class="news-body">
    <span class="cat">{n['cat']}</span>
    <h3>{n['title']}</h3>
    <p>{n['desc']}</p>
    <a href="#" class="read-more">Read More <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
  </div>
</article>'''

body = f'''
<section class="page-hero">
  <div class="hero-bg"><img src="{c.img('news-hero',1920,1000)}" alt="Magnetics Pump news and updates" loading="eager"></div>
  <div class="container page-hero-inner" data-reveal>
    <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>News</span></div>
    <h1>Latest From Magnetics Pump</h1>
    <p class="lead">Product launches, manufacturing updates, exhibitions and company milestones.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="news-grid">
      {"".join(news_card(n) for n in NEWS)}
    </div>
  </div>
</section>
'''

with open("news.html", "w", encoding="utf-8") as f:
    f.write(c.page("page-news", head_html, body))

print("news.html written")
