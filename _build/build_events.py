# -*- coding: utf-8 -*-
import build_common as c

head_html = c.head(
    "Events | Exhibitions, Trade Shows &amp; Demonstrations — Magnetics Pump",
    "Upcoming and past Magnetics Pump events including exhibitions, trade shows and product demonstrations.",
    "events.html"
)

EVENTS = [
    dict(seed="event-expo", date="14-16 Sep 2026", loc="[Exhibition Center], [City]", title="National Industrial Engineering Expo", desc="Magnetics Pump will showcase its latest pump range and engineering capability at this national exhibition."),
    dict(seed="event-tradeshow", date="02 Oct 2026", loc="[Convention Hall], [City]", title="Agri-Tech Trade Show", desc="Live demonstrations of our agricultural pump range for irrigation and field-level water management."),
    dict(seed="event-demo", date="21 Oct 2026", loc="Magnetics Pump Facility", title="Product Demonstration Day", desc="An on-site demonstration of our centrifugal and high pressure pump ranges for prospective customers."),
    dict(seed="event-company", date="[Date]", loc="[Location]", title="Company Anniversary Event", desc="Placeholder internal company event listing — replace with actual event details when scheduled."),
]

def event_card(e):
    return f'''<div class="event-card" data-reveal>
  <div class="event-media"><img src="{c.img(e['seed'],400,300)}" alt="{e['title']}" loading="lazy"></div>
  <div>
    <span class="event-date-badge">{e['date']}</span>
    <h3>{e['title']}</h3>
    <p>{e['desc']}</p>
    <div class="event-loc"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7-6.4-7-11a7 7 0 0 1 14 0c0 4.6-7 11-7 11Z"/><circle cx="12" cy="10" r="2.5"/></svg>{e['loc']}</div>
  </div>
  <a href="#" class="btn btn-dark-outline btn-sm">View Details</a>
</div>'''

body = f'''
<section class="page-hero">
  <div class="hero-bg"><img src="{c.img('events-hero',1920,1000)}" alt="Magnetics Pump events and exhibitions" loading="eager"></div>
  <div class="container page-hero-inner" data-reveal>
    <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>Events</span></div>
    <h1>Events</h1>
    <p class="lead">Exhibitions, trade shows and product demonstrations — placeholder dates and locations shown below.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Upcoming</span>
      <h2>Upcoming Events</h2>
    </div>
    {"".join(event_card(e) for e in EVENTS)}
  </div>
</section>
'''

with open("events.html", "w", encoding="utf-8") as f:
    f.write(c.page("page-events", head_html, body))

print("events.html written")
