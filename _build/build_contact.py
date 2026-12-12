# -*- coding: utf-8 -*-
import build_common as c

head_html = c.head(
    "Contact Us | Magnetics Pump — Request a Quote",
    "Get in touch with Magnetics Pump for product enquiries, quotations and technical support.",
    "contact.html"
)

body = f'''
<section class="page-hero" style="min-height:44vh;">
  <div class="hero-bg"><img src="{c.img('contact-hero',1920,900)}" alt="Contact Magnetics Pump" loading="eager"></div>
  <div class="container page-hero-inner" data-reveal>
    <div class="breadcrumb"><a href="index.html">Home</a><span>/</span><span>Contact</span></div>
    <h1>Contact Us</h1>
    <p class="lead">Talk to our team about your pumping requirements — we usually respond within one business day.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="contact-layout">
      <div class="contact-info-card" data-reveal>
        <h3>Get In Touch</h3>
        <div class="contact-info-row">
          <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7-6.4-7-11a7 7 0 0 1 14 0c0 4.6-7 11-7 11Z"/><circle cx="12" cy="10" r="2.5"/></svg></div>
          <div><strong>Address</strong><span>[Company Address], [City], [State] - [PIN Code]</span></div>
        </div>
        <div class="contact-info-row">
          <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6 19.8 19.8 0 0 1-3.1-8.6A2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .3 2 .6 3a2 2 0 0 1-.5 2L8 10a16 16 0 0 0 6 6l1.3-1.2a2 2 0 0 1 2-.5c1 .3 2 .5 3 .6a2 2 0 0 1 1.7 2Z"/></svg></div>
          <div><strong>Phone</strong><span>[Phone Number]</span></div>
        </div>
        <div class="contact-info-row">
          <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg></div>
          <div><strong>Email</strong><span>[Email Address]</span></div>
        </div>
        <div class="contact-info-row">
          <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2Z"/></svg></div>
          <div><strong>WhatsApp</strong><span>[WhatsApp Number]</span></div>
        </div>
        <div class="contact-info-row">
          <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/></svg></div>
          <div><strong>Business Hours</strong><span>[Mon–Sat, 9:00 AM – 6:00 PM]</span></div>
        </div>
        <div class="contact-social">
          <a href="#" aria-label="LinkedIn"><svg viewBox="0 0 24 24" fill="none" stroke-width="1.8"><path d="M6.5 9v9M6.5 6.2v.1M11 18v-5.2c0-1.8 1-3 2.7-3 1.6 0 2.3 1.1 2.3 3V18M11 18v-9"/></svg></a>
          <a href="#" aria-label="Twitter/X"><svg viewBox="0 0 24 24" fill="none" stroke-width="1.8"><path d="M4 4l16 16M20 4 4 20"/></svg></a>
          <a href="#" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke-width="1.8"><rect x="4" y="4" width="16" height="16" rx="4"/><circle cx="12" cy="12" r="3.4"/></svg></a>
        </div>
      </div>

      <div data-reveal>
        <h3 style="margin-bottom:10px;">Submit an Enquiry</h3>
        <p style="margin-bottom:26px;">Fill in the form and our team will get back to you with the right pumping solution.</p>
        <form data-enquiry-form novalidate>
          <div data-form-msg class="form-msg"></div>
          <div class="form-grid">
            <div class="form-field"><label for="f-name">Name *</label><input type="text" id="f-name" name="name" required><span class="field-error"></span></div>
            <div class="form-field"><label for="f-company">Company</label><input type="text" id="f-company" name="company"><span class="field-error"></span></div>
            <div class="form-field"><label for="f-email">Email *</label><input type="email" id="f-email" name="email" required><span class="field-error"></span></div>
            <div class="form-field"><label for="f-phone">Phone *</label><input type="tel" id="f-phone" name="phone" required><span class="field-error"></span></div>
            <div class="form-field full"><label for="f-product">Product / Service *</label>
              <select id="f-product" name="product" required>
                <option value="">Select a product or service</option>
                <option>Centrifugal Pumps</option>
                <option>Submersible Pumps</option>
                <option>Self Priming Pumps</option>
                <option>Monoblock Pumps</option>
                <option>Agricultural Pumps</option>
                <option>Industrial Pumps</option>
                <option>High Pressure Pumps</option>
                <option>Special Purpose Pumps</option>
                <option>Services / Technical Support</option>
              </select>
              <span class="field-error"></span>
            </div>
            <div class="form-field full"><label for="f-req">Requirement</label><input type="text" id="f-req" name="requirement" placeholder="e.g. Flow rate, head, application"><span class="field-error"></span></div>
            <div class="form-field full"><label for="f-msg">Message *</label><textarea id="f-msg" name="message" rows="5" required></textarea><span class="field-error"></span></div>
          </div>
          <button type="submit" class="btn btn-primary btn-block">Submit Enquiry</button>
        </form>
      </div>
    </div>

    <div class="map-block" data-reveal>
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7-6.4-7-11a7 7 0 0 1 14 0c0 4.6-7 11-7 11Z"/><circle cx="12" cy="10" r="2.5"/></svg>
      <strong>Map Placeholder</strong>
      <span>Insert the Google Maps embed for [Company Address] here once the exact location is confirmed.</span>
    </div>
  </div>
</section>
'''

with open("contact.html", "w", encoding="utf-8") as f:
    f.write(c.page("page-contact", head_html, body))

print("contact.html written")
