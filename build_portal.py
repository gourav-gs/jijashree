# build_portal.py
import os
import datetime
from data_kaalsarp import KAAL_SARP_PAGES
from data_mangaldosh import MANGAL_DOSH_PAGES
from data_shiva_other import SHIVA_AND_OTHER_PAGES
from data_temples_info import TEMPLES_AND_INFO_PAGES
from templates import get_header, get_footer, generate_schema

ALL_INNER_PAGES = KAAL_SARP_PAGES + MANGAL_DOSH_PAGES + SHIVA_AND_OTHER_PAGES + TEMPLES_AND_INFO_PAGES

def render_inner_page(p):
    slug = p['slug']
    title = p['title']
    desc = p['description']
    category = p.get('category', 'general')
    breadcrumbs = p.get('breadcrumbs', [])
    h1 = p.get('h1', title)
    hindi_title = p.get('hindi_title', '')
    mantra = p.get('mantra', '')
    mantra_name = p.get('mantra_name', 'वैदिक महामंत्र')
    mantra_meaning = p.get('mantra_meaning', '')
    image = p.get('image', 'images/kaal-sharp-dosh.jpg')
    hero_desc = p.get('hero_desc', '')
    what_is = p.get('what_is', '')
    symptoms = p.get('symptoms', [])
    vidhi_steps = p.get('vidhi_steps', [])
    samagri_list = p.get('samagri_list', [])
    faqs = p.get('faqs', [])

    header_html = get_header(slug, title, category, breadcrumbs)
    footer_html = get_footer(slug)
    schema_html = generate_schema(p)

    # Insert schema into header_html before </head>
    header_html = header_html.replace('</head>', f'{schema_html}\n</head>')

    # Mantra Box
    mantra_html = ""
    if mantra:
        mantra_html = f"""
        <div class="mantra-box">
          <div class="mantra-title">🕉️ {mantra_name}</div>
          <div class="mantra-text">{mantra}</div>
          <div class="mantra-meaning">"{mantra_meaning}"</div>
        </div>
        """

    # Symptoms list
    symptoms_html = ""
    if symptoms:
        symptoms_items = "".join([f'<div class="check-item"><span class="check-icon">✓</span><span>{s}</span></div>' for s in symptoms])
        symptoms_html = f"""
        <div class="content-section">
          <h2>Key Symptoms &amp; Astrological Indications</h2>
          <p>Devotees experiencing the following life hurdles are advised to seek remedial consultation:</p>
          <div class="check-list">
            {symptoms_items}
          </div>
        </div>
        """

    # Vidhi timeline
    vidhi_html = ""
    if vidhi_steps:
        steps_items = ""
        for idx, (stitle, sdesc) in enumerate(vidhi_steps, start=1):
            steps_items += f"""
            <div class="vidhi-step">
              <div class="step-num">{idx}</div>
              <div class="step-content">
                <h4>{stitle}</h4>
                <p>{sdesc}</p>
              </div>
            </div>
            """
        vidhi_html = f"""
        <div class="content-section">
          <h2>5-Step Authentic Vedic Vidhi in Ujjain</h2>
          <p>Conducted in strict accordance with Shukla Yajurveda traditions by Pandit Rahul Sharma:</p>
          <div class="vidhi-timeline">
            {steps_items}
          </div>
        </div>
        """

    # Samagri List
    samagri_html = ""
    if samagri_list:
        samagri_items = "".join([f'<li style="margin-bottom:8px; display:flex; gap:10px;"><span style="color:var(--saffron);">🪔</span><span>{s}</span></li>' for s in samagri_list])
        samagri_html = f"""
        <div class="content-section">
          <h2>Essential Puja Samagri &amp; Preparation</h2>
          <p>Pandit Ji arranges 100% pure and scripturally mandated materials for the ceremony:</p>
          <ul style="margin-top:14px;">
            {samagri_items}
          </ul>
        </div>
        """

    # FAQ Section
    faq_html = ""
    if faqs:
        faq_items = ""
        for q, a in faqs:
            faq_items += f"""
            <div class="faq-item">
              <div class="faq-question">
                <span>{q}</span>
                <span class="faq-icon">▼</span>
              </div>
              <div class="faq-answer">
                <p>{a}</p>
              </div>
            </div>
            """
        faq_html = f"""
        <div class="content-section">
          <h2>Frequently Asked Questions (FAQs)</h2>
          <p>Detailed guidance regarding timings, preparation, and booking in Ujjain:</p>
          <div class="faq-wrap">
            {faq_items}
          </div>
        </div>
        """

    # Custom WhatsApp text
    wa_text = f"Hello Pandit Rahul Sharma Ji, I want to book {h1} in Ujjain. Please share available muhurat & details."
    wa_url = f"https://wa.me/919752041540?text={wa_text.replace(' ', '%20')}"

    body_html = f"""
  <!-- HERO BANNER -->
  <section class="hero">
    <div class="container">
      <div class="hero-grid">
        <div>
          <span class="hero-badge">🕉️ Vedic Rituals at Ujjain Tirth</span>
          <h1 class="hero-title">{h1}</h1>
          <div class="hero-subtitle">{hindi_title}</div>
          <p class="hero-desc">{hero_desc}</p>

          <div class="hero-actions">
            <a href="{wa_url}" class="btn-whatsapp" target="_blank" rel="noopener">
              💬 Book via WhatsApp
            </a>
            <a href="tel:+919752041540" class="btn-secondary">
              📞 Call: 9752041540
            </a>
          </div>

          <div class="hero-trust-row">
            <div class="trust-item">
              <div class="trust-icon">✓</div>
              <span>15+ Yrs Vedic Experience</span>
            </div>
            <div class="trust-item">
              <div class="trust-icon">📍</div>
              <span>Mangalnath &amp; Ramghat</span>
            </div>
            <div class="trust-item">
              <div class="trust-icon">⭐</div>
              <span>10,000+ Devotees Served</span>
            </div>
          </div>
        </div>

        <div>
          <div class="hero-card">
            <div class="hero-card-img-wrap">
              <img src="{image}" alt="{h1}" width="400" height="300" loading="lazy">
              <div class="hero-card-badge">पंडित राहुल शर्मा</div>
            </div>
            <h3 class="hero-card-name">Pandit Rahul Sharma</h3>
            <p class="hero-card-desc">Specialist in Kaal Sarp Dosh, Mangal Dosh Bhat Puja &amp; Mahamrityunjay Anushthan in Ujjain.</p>
            <div class="hero-card-features">
              <div class="feature-pill">📍 Mangalnath Road</div>
              <div class="feature-pill">🕉️ Shukla Yajurveda</div>
              <div class="feature-pill">📹 Live Video Option</div>
              <div class="feature-pill">💰 ₹501 Token Advance</div>
            </div>
            <a href="tel:+919752041540" class="btn-primary" style="width: 100%; justify-content: center;">
              📞 Direct Call to Pandit Ji
            </a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- MAIN BODY CONTENT -->
  <main class="section">
    <div class="container container-narrow">
      {mantra_html}

      <div class="content-section">
        <h2>About {h1}</h2>
        <p class="lead">{what_is}</p>
      </div>

      {symptoms_html}
      {vidhi_html}
      {samagri_html}

      <!-- ADVANCE BOOKING CARD -->
      <div class="booking-box">
        <span class="booking-box-badge">100% Transparent Booking</span>
        <h3 class="booking-box-title">Confirm Your Puja Slot with Pandit Ji</h3>
        <p>To avoid rush and arrange pure fresh samagri, advance booking with a modest token amount is recommended.</p>
        
        <div class="booking-qr-wrap">
          <img src="images/payment.jpeg" alt="UPI QR Code for advance booking" width="200" height="200">
        </div>

        <div class="booking-upi-text">Advance Booking Token: ₹501</div>
        <p class="booking-step-guide">
          1. Scan and pay ₹501 via Google Pay / PhonePe / Paytm.<br>
          2. Send screenshot on WhatsApp (+91-9752041540) with your Name &amp; Gotra.<br>
          3. Pandit Ji confirms your auspicious Muhurat and timing immediately.
        </p>

        <a href="{wa_url}" class="btn-whatsapp" target="_blank" rel="noopener">
          💬 Send Payment Screenshot on WhatsApp
        </a>
      </div>

      {faq_html}
    </div>
  </main>
"""
    return header_html + body_html + footer_html


def render_homepage():
    slug = "index"
    title = "Pandit Rahul Sharma - Vedic Puja Ujjain | Kaal Sarp & Mangal Dosh Specialist"
    desc = "Official Vedic Puja portal of Pandit Rahul Sharma in Ujjain (15+ yrs exp). Specialist in Kaal Sarp Dosh Puja, Mangal Dosh Bhat Puja at Mangalnath & Rudrabhishek. Call +91-9752041540."

    home_data = {
        "slug": "index",
        "title": title,
        "description": desc,
        "breadcrumbs": [],
        "faqs": [
            ("Who is Pandit Rahul Sharma and what is his experience in Ujjain?", "Pandit Rahul Sharma is a senior Vedic scholar and priest based in Ujjain with over 15 years of uninterrupted experience performing rituals at Mangalnath Mandir, Mahakaleshwar, and Ramghat. Trained in Shukla Yajurveda, he has assisted thousands of devotees with authentic dosh nivaran."),
            ("What are the primary specialized pujas performed in Ujjain?", "The top three specialist rituals in Ujjain are: 1. Kaal Sarp Dosh Nivaran (all 12 types), 2. Mangal Dosh Shanti & Bhat Puja at Mangalnath Temple, and 3. Mahamrityunjay Jaap & Rudrabhishek at Mahakal kshetra."),
            ("How can I book a puja with Pandit Rahul Sharma?", "You can directly call +91-9752041540 or message on WhatsApp with your birth details. After selecting an auspicious date, a small ₹501 token confirms your slot."),
            ("Can I participate in puja online if I cannot travel to Ujjain?", "Yes. Full HD live video streaming via WhatsApp or Zoom is conducted with live Sankalp, and sanctified Mahakal Bhasma, silver yantra, and prasad are safely couriered to your address."),
            ("Where is Pandit Ji's office located in Ujjain?", "Near Mangalnath Mandir Road, Ujjain, Madhya Pradesh 456006. Devotees receive complete guidance on travel, hotels, and temple timings upon booking.")
        ]
    }

    header_html = get_header(slug, title, "home")
    footer_html = get_footer(slug)
    schema_html = generate_schema(home_data)
    header_html = header_html.replace('</head>', f'{schema_html}\n</head>')

    body_html = """
  <!-- HERO BANNER -->
  <section class="hero">
    <div class="container">
      <div class="hero-grid">
        <div>
          <span class="hero-badge">🕉️ उज्जैन तीर्थ पुरोहित • प्रामाणिक वैदिक पूजा</span>
          <h1 class="hero-title">Authentic Vedic Puja Services in Ujjain</h1>
          <div class="hero-subtitle">पंडित राहुल शर्मा — 15+ वर्षों का अनुभव (मंगलनाथ एवं महाकालेश्वर)</div>
          <p class="hero-desc">
            Expert in complete <strong>Kaal Sarp Dosh Puja</strong>, <strong>Mangal Dosh Nivaran &amp; Bhat Puja</strong> at Mangalnath Temple, and <strong>Mahamrityunjay Jaap</strong>. Guaranteed authentic Vedic procedures, certified silver samagri, and personalized Sankalp.
          </p>

          <div class="hero-actions">
            <a href="https://wa.me/919752041540?text=Hello%20Pandit%20Rahul%20Sharma%20Ji,%20I%20want%20to%20consult%20and%20book%20a%20puja%20in%20Ujjain." class="btn-whatsapp" target="_blank" rel="noopener">
              💬 Book Puja on WhatsApp
            </a>
            <a href="tel:+919752041540" class="btn-secondary">
              📞 Call: 9752041540
            </a>
          </div>

          <div class="hero-trust-row">
            <div class="trust-item">
              <div class="trust-icon">✓</div>
              <span>15+ Years Experience</span>
            </div>
            <div class="trust-item">
              <div class="trust-icon">📍</div>
              <span>Mangalnath &amp; Ramghat</span>
            </div>
            <div class="trust-item">
              <div class="trust-icon">⭐</div>
              <span>10,000+ Satisfied Devotees</span>
            </div>
          </div>
        </div>

        <div>
          <div class="hero-card">
            <div class="hero-card-img-wrap">
              <img src="images/pandit-hero.jpg" alt="Pandit Rahul Sharma Ujjain" width="400" height="400">
              <div class="hero-card-badge">पंडित राहुल शर्मा</div>
            </div>
            <h3 class="hero-card-name">Pandit Rahul Sharma</h3>
            <p class="hero-card-desc">Vedic scholar providing authentic planetary dosh nivaran with 100% transparent vidhi and dakshina.</p>
            <div class="hero-card-features">
              <div class="feature-pill">📍 Mangalnath Road</div>
              <div class="feature-pill">🕉️ Shukla Yajurveda</div>
              <div class="feature-pill">📹 Live Video Option</div>
              <div class="feature-pill">💰 ₹501 Token Advance</div>
            </div>
            <a href="tel:+919752041540" class="btn-primary" style="width: 100%; justify-content: center;">
              📞 Call Pandit Ji Directly
            </a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- SPECIALIST DOMAIN 1: KAAL SARP DOSH ECOSYSTEM -->
  <section class="section" id="kaalsarp">
    <div class="container">
      <div class="section-header">
        <span class="section-kicker">Specialist Domain #1</span>
        <h2 class="section-title">Kaal Sarp Dosh Puja in Ujjain</h2>
        <div class="section-divider"></div>
        <p class="section-subtitle">
          Complete pacification of all 12 types of Kaal Sarp Dosh at the holy banks of Shipra River and Mangalnath Temple.
        </p>
      </div>

      <div class="cards-grid">
        <div class="puja-card">
          <a href="kaal-sarp-dosh-puja-ujjain.html" class="puja-card-img-wrap" aria-label="Kaal Sarp Dosh Puja">
            <img src="images/kaal-sharp-dosh.jpg" alt="Kaal Sarp Dosh Puja" loading="lazy">
            <span class="puja-card-tag">Master Ritual</span>
          </a>
          <div class="puja-card-body">
            <h3 class="puja-card-title"><a href="kaal-sarp-dosh-puja-ujjain.html">Kaal Sarp Dosh Puja (Complete Guide)</a></h3>
            <p class="puja-card-desc">The master Vedic ritual with certified silver Nag-Nagin pair, Rudrabhishek, and holy Shipra River visarjan.</p>
            <div class="puja-card-meta">
              <span>⏱️ 2.5 - 3 Hours</span>
              <a href="kaal-sarp-dosh-puja-ujjain.html" class="puja-card-btn">Learn More →</a>
            </div>
          </div>
        </div>

        <div class="puja-card">
          <a href="anant-kaal-sarp-dosh.html" class="puja-card-img-wrap" aria-label="Anant Kaal Sarp Dosh">
            <img src="images/kaal-sharp-dosh.jpg" alt="Anant Kaal Sarp Dosh" loading="lazy">
            <span class="puja-card-tag">1st House Rahu</span>
          </a>
          <div class="puja-card-body">
            <h3 class="puja-card-title"><a href="anant-kaal-sarp-dosh.html">Anant Kaal Sarp Dosh</a></h3>
            <p class="puja-card-desc">Relief from chronic marital delays, severe mental anxiety, and constant personality crises.</p>
            <div class="puja-card-meta">
              <span>⏱️ 2.5 Hours</span>
              <a href="anant-kaal-sarp-dosh.html" class="puja-card-btn">View Vidhi →</a>
            </div>
          </div>
        </div>

        <div class="puja-card">
          <a href="kulik-kaal-sarp-dosh.html" class="puja-card-img-wrap" aria-label="Kulik Kaal Sarp Dosh">
            <img src="images/kaal-sharp-dosh.jpg" alt="Kulik Kaal Sarp Dosh" loading="lazy">
            <span class="puja-card-tag">2nd House Rahu</span>
          </a>
          <div class="puja-card-body">
            <h3 class="puja-card-title"><a href="kulik-kaal-sarp-dosh.html">Kulik Kaal Sarp Dosh</a></h3>
            <p class="puja-card-desc">Remedy for financial debts, loss of family ancestral wealth, and acute speech/communication friction.</p>
            <div class="puja-card-meta">
              <span>⏱️ 2.5 Hours</span>
              <a href="kulik-kaal-sarp-dosh.html" class="puja-card-btn">View Vidhi →</a>
            </div>
          </div>
        </div>
      </div>

      <!-- 12 DOSH QUICK DIRECTORY -->
      <div style="margin-top: 36px; background: var(--bg-warm); border-radius: var(--radius-md); padding: 24px; border: 1px solid var(--border-gold);">
        <h4 style="margin-bottom: 14px; color: var(--primary-maroon);">Explore All 12 Types of Kaal Sarp Dosh Pages:</h4>
        <div style="display: flex; flex-wrap: wrap; gap: 10px;">
          <a href="anant-kaal-sarp-dosh.html" class="feature-pill">🐍 Anant</a>
          <a href="kulik-kaal-sarp-dosh.html" class="feature-pill">🐍 Kulik</a>
          <a href="vasuki-kaal-sarp-dosh.html" class="feature-pill">🐍 Vasuki</a>
          <a href="shankhpal-kaal-sarp-dosh.html" class="feature-pill">🐍 Shankhpal</a>
          <a href="padma-kaal-sarp-dosh.html" class="feature-pill">🐍 Padma</a>
          <a href="mahapadma-kaal-sarp-dosh.html" class="feature-pill">🐍 Mahapadma</a>
          <a href="takshak-kaal-sarp-dosh.html" class="feature-pill">🐍 Takshak</a>
          <a href="karkotak-kaal-sarp-dosh.html" class="feature-pill">🐍 Karkotak</a>
          <a href="shankhachur-kaal-sarp-dosh.html" class="feature-pill">🐍 Shankhachur</a>
          <a href="ghatak-kaal-sarp-dosh.html" class="feature-pill">🐍 Ghatak</a>
          <a href="vishdhar-kaal-sarp-dosh.html" class="feature-pill">🐍 Vishdhar</a>
          <a href="sheshnag-kaal-sarp-dosh.html" class="feature-pill">🐍 Sheshnag</a>
          <a href="kaal-sarp-puja-cost-ujjain.html" class="feature-pill" style="background:var(--saffron-light);">💰 Cost &amp; Samagri Guide</a>
          <a href="kaal-sarp-puja-dates-muhurat.html" class="feature-pill" style="background:var(--gold-light);">📅 Shubh Muhurat 2026</a>
          <a href="kaal-sarp-puja-vidhi-niyam.html" class="feature-pill" style="background:var(--bg-card);">📜 Rules &amp; Do's/Don'ts</a>
        </div>
      </div>
    </div>
  </section>

  <!-- SPECIALIST DOMAIN 2: MANGAL DOSH & BHAT PUJA -->
  <section class="section section-alt" id="mangaldosh">
    <div class="container">
      <div class="section-header">
        <span class="section-kicker">Specialist Domain #2</span>
        <h2 class="section-title">Mangal Dosh Nivaran &amp; Bhat Puja</h2>
        <div class="section-divider"></div>
        <p class="section-subtitle">
          Ujjain is the scriptural birthplace of Mars. Performing Bhat Puja directly at Mangalnath Temple brings lasting marital harmony.
        </p>
      </div>

      <div class="cards-grid">
        <div class="puja-card">
          <a href="mangal-dosh-puja-ujjain.html" class="puja-card-img-wrap" aria-label="Mangal Dosh Puja">
            <img src="images/mangal-dosh.jpg" alt="Mangal Dosh Puja Ujjain" loading="lazy">
            <span class="puja-card-tag">Mangalnath Mandir</span>
          </a>
          <div class="puja-card-body">
            <h3 class="puja-card-title"><a href="mangal-dosh-puja-ujjain.html">Mangal Dosh Puja (Master Guide)</a></h3>
            <p class="puja-card-desc">Complete Mars pacification for timely marriage, anger control, and mutual understanding between partners.</p>
            <div class="puja-card-meta">
              <span>⏱️ 2 - 2.5 Hours</span>
              <a href="mangal-dosh-puja-ujjain.html" class="puja-card-btn">Read Details →</a>
            </div>
          </div>
        </div>

        <div class="puja-card">
          <a href="bhat-puja-mangalnath-ujjain.html" class="puja-card-img-wrap" aria-label="Bhat Puja at Mangalnath">
            <img src="images/mangal-dosh.jpg" alt="Bhat Puja at Mangalnath" loading="lazy">
            <span class="puja-card-tag">Famous Rice Ritual</span>
          </a>
          <div class="puja-card-body">
            <h3 class="puja-card-title"><a href="bhat-puja-mangalnath-ujjain.html">Bhat Puja at Mangalnath Temple</a></h3>
            <p class="puja-card-desc">World-famous boiled rice covering ritual that cools the fiery aggression of Mars and dissolves matrimonial delays.</p>
            <div class="puja-card-meta">
              <span>⏱️ 2 Hours</span>
              <a href="bhat-puja-mangalnath-ujjain.html" class="puja-card-btn">Read Details →</a>
            </div>
          </div>
        </div>

        <div class="puja-card">
          <a href="ark-vivah-ujjain.html" class="puja-card-img-wrap" aria-label="Ark and Kumbh Vivah">
            <img src="images/ark.png" alt="Ark & Kumbh Vivah" loading="lazy">
            <span class="puja-card-tag">Marriage Remedies</span>
          </a>
          <div class="puja-card-body">
            <h3 class="puja-card-title"><a href="ark-vivah-ujjain.html">Ark Vivah &amp; Kumbh Vivah</a></h3>
            <p class="puja-card-desc">Specialized Vedic marriages with sacred Ark tree (for grooms) or Kumbh pot (for brides) to cancel widowhood yog.</p>
            <div class="puja-card-meta">
              <span>⏱️ 2 Hours</span>
              <a href="ark-vivah-ujjain.html" class="puja-card-btn">Read Details →</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- SPECIALIST DOMAIN 3: SHIVA RITUALS & MAHAMRITYUNJAY -->
  <section class="section" id="shiva">
    <div class="container">
      <div class="section-header">
        <span class="section-kicker">Specialist Domain #3</span>
        <h2 class="section-title">Mahamrityunjay Jaap &amp; Rudrabhishek</h2>
        <div class="section-divider"></div>
        <p class="section-subtitle">
          Harness the life-saving grace of Lord Mahakal in Ujjain to overcome critical illnesses, accidents, and life obstacles.
        </p>
      </div>

      <div class="cards-grid">
        <div class="puja-card">
          <a href="mahamrityunjay-jaap-ujjain.html" class="puja-card-img-wrap" aria-label="Mahamrityunjay Jaap">
            <img src="images/mahamrityunjay.png" alt="Mahamrityunjay Jaap" loading="lazy">
            <span class="puja-card-tag">1.25 Lakh Jaap</span>
          </a>
          <div class="puja-card-body">
            <h3 class="puja-card-title"><a href="mahamrityunjay-jaap-ujjain.html">Mahamrityunjay Jaap &amp; Anushthan</a></h3>
            <p class="puja-card-desc">Supreme life-preserving Sanjeevani anushthan performed by learned Brahmins for critical health recovery and longevity.</p>
            <div class="puja-card-meta">
              <span>⏱️ 3 - 7 Days</span>
              <a href="mahamrityunjay-jaap-ujjain.html" class="puja-card-btn">Learn More →</a>
            </div>
          </div>
        </div>

        <div class="puja-card">
          <a href="rudrabhishek-puja-ujjain.html" class="puja-card-img-wrap" aria-label="Rudrabhishek Puja Ujjain">
            <img src="images/rudrabhishek.jpg" alt="Rudrabhishek Puja" loading="lazy">
            <span class="puja-card-tag">Panchamrit Abhishek</span>
          </a>
          <div class="puja-card-body">
            <h3 class="puja-card-title"><a href="rudrabhishek-puja-ujjain.html">Rudrabhishek Puja Ujjain</a></h3>
            <p class="puja-card-desc">Continuous sacred bathing of Shivling with Shukla Yajurveda Rudrashtadhyayi recitations for peace and prosperity.</p>
            <div class="puja-card-meta">
              <span>⏱️ 1.5 - 2 Hours</span>
              <a href="rudrabhishek-puja-ujjain.html" class="puja-card-btn">Learn More →</a>
            </div>
          </div>
        </div>

        <div class="puja-card">
          <a href="narayan-nagbali-puja-ujjain.html" class="puja-card-img-wrap" aria-label="Narayan Nagbali Puja">
            <img src="images/NAGBALI.jpg" alt="Narayan Nagbali Puja" loading="lazy">
            <span class="puja-card-tag">Pitra &amp; Serpent Curse</span>
          </a>
          <div class="puja-card-body">
            <h3 class="puja-card-title"><a href="narayan-nagbali-puja-ujjain.html">Narayan Nagbali Puja</a></h3>
            <p class="puja-card-desc">The ultimate 3-day ancestral liberation ritual at Siddhwat and Ramghat for unnatural deaths and child progeny hurdles.</p>
            <div class="puja-card-meta">
              <span>⏱️ 2 - 3 Days</span>
              <a href="narayan-nagbali-puja-ujjain.html" class="puja-card-btn">Learn More →</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
    </div>
  </section>

  <!-- ALL OTHER PUJAS SECTION -->
  <section class="section section-alt">
    <div class="container">
      <div class="section-header">
        <span class="section-kicker">Complete Vedic Spectrum</span>
        <h2 class="section-title">All Vedic Pujas &amp; Planetary Remedies</h2>
        <div class="section-divider"></div>
        <p class="section-subtitle">
          Scriptural remedies for every planetary dosh, ancestral debt, and family prosperity requirement.
        </p>
      </div>

      <div class="cards-grid">
        <div class="puja-card">
          <a href="navgrah-shanti-puja-ujjain.html" class="puja-card-img-wrap" aria-label="Navgrah Shanti Puja">
            <img src="images/navgraha.jpg" alt="Navgrah Shanti Puja" loading="lazy">
            <span class="puja-card-tag">9 Planets Peace</span>
          </a>
          <div class="puja-card-body">
            <h3 class="puja-card-title"><a href="navgrah-shanti-puja-ujjain.html">🪐 Navgrah Shanti Puja</a></h3>
            <p class="puja-card-desc">Balancing all 9 planets to end multiple simultaneous crises in business and health.</p>
            <div class="puja-card-meta">
              <span>⏱️ 2 - 2.5 Hours</span>
              <a href="navgrah-shanti-puja-ujjain.html" class="puja-card-btn">Explore Ritual →</a>
            </div>
          </div>
        </div>

        <div class="puja-card">
          <a href="shani-dosh-puja-ujjain.html" class="puja-card-img-wrap" aria-label="Shani Dosh Puja">
            <img src="images/shani.png" alt="Shani Dosh Puja" loading="lazy">
            <span class="puja-card-tag">Sade Sati &amp; Dhaiya</span>
          </a>
          <div class="puja-card-body">
            <h3 class="puja-card-title"><a href="shani-dosh-puja-ujjain.html">⚖️ Shani Sade Sati Shanti</a></h3>
            <p class="puja-card-desc">Tailabhishek and Shami havan to soothe Saturn's heavy gaze during Sade Sati and Dhaiya.</p>
            <div class="puja-card-meta">
              <span>⏱️ 2 Hours</span>
              <a href="shani-dosh-puja-ujjain.html" class="puja-card-btn">Explore Ritual →</a>
            </div>
          </div>
        </div>

        <div class="puja-card">
          <a href="rahu-ketu-puja-ujjain.html" class="puja-card-img-wrap" aria-label="Rahu Ketu Puja">
            <img src="images/Rahu-and-Ketu.jpg" alt="Rahu Ketu Puja" loading="lazy">
            <span class="puja-card-tag">Shadow Planets</span>
          </a>
          <div class="puja-card-body">
            <h3 class="puja-card-title"><a href="rahu-ketu-puja-ujjain.html">🌑 Rahu Ketu Shanti Puja</a></h3>
            <p class="puja-card-desc">Eliminating phantom fears, toxic addictions, hallucinations, and sudden career crashes.</p>
            <div class="puja-card-meta">
              <span>⏱️ 2 Hours</span>
              <a href="rahu-ketu-puja-ujjain.html" class="puja-card-btn">Explore Ritual →</a>
            </div>
          </div>
        </div>

        <div class="puja-card">
          <a href="guru-chandal-dosh-puja-ujjain.html" class="puja-card-img-wrap" aria-label="Guru Chandal Dosh">
            <img src="images/guru.png" alt="Guru Chandal Dosh" loading="lazy">
            <span class="puja-card-tag">Jupiter + Rahu</span>
          </a>
          <div class="puja-card-body">
            <h3 class="puja-card-title"><a href="guru-chandal-dosh-puja-ujjain.html">📚 Guru Chandal Dosh Puja</a></h3>
            <p class="puja-card-desc">Restoring wisdom, academic breakthroughs, and wealth by separating Jupiter from Rahu.</p>
            <div class="puja-card-meta">
              <span>⏱️ 2 Hours</span>
              <a href="guru-chandal-dosh-puja-ujjain.html" class="puja-card-btn">Explore Ritual →</a>
            </div>
          </div>
        </div>

        <div class="puja-card">
          <a href="rin-mukti-puja-ujjain.html" class="puja-card-img-wrap" aria-label="Rin Mukti Puja">
            <img src="images/rin.png" alt="Rin Mukti Puja" loading="lazy">
            <span class="puja-card-tag">Debt Liberation</span>
          </a>
          <div class="puja-card-body">
            <h3 class="puja-card-title"><a href="rin-mukti-puja-ujjain.html">💰 Rin Mukti Puja (Debt Relief)</a></h3>
            <p class="puja-card-desc">Ancient Rinmochan Mangal Stotra ceremony at Mangalnath to dissolve loan and interest traps.</p>
            <div class="puja-card-meta">
              <span>⏱️ 2 Hours</span>
              <a href="rin-mukti-puja-ujjain.html" class="puja-card-btn">Explore Ritual →</a>
            </div>
          </div>
        </div>

        <div class="puja-card">
          <a href="vish-dosh-puja-ujjain.html" class="puja-card-img-wrap" aria-label="Vish Dosh Puja">
            <img src="images/vish-dosh.png" alt="Vish Dosh Puja" loading="lazy">
            <span class="puja-card-tag">Saturn + Moon</span>
          </a>
          <div class="puja-card-body">
            <h3 class="puja-card-title"><a href="vish-dosh-puja-ujjain.html">🌙 Vish Dosh Shanti Puja</a></h3>
            <p class="puja-card-desc">Overcoming deep clinical depression, chronic anxiety, and mood swings from Saturn-Moon conjunction.</p>
            <div class="puja-card-meta">
              <span>⏱️ 2 Hours</span>
              <a href="vish-dosh-puja-ujjain.html" class="puja-card-btn">Explore Ritual →</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ADVANCE BOOKING TOKEN CARD -->
  <section class="section">
    <div class="container container-narrow">
      <div class="booking-box">
        <span class="booking-box-badge">100% Transparent Booking</span>
        <h3 class="booking-box-title">Confirm Your Puja Slot with Pandit Rahul Sharma</h3>
        <p>To avoid rush and arrange pure fresh samagri, advance booking with a modest token amount is recommended.</p>
        
        <div class="booking-qr-wrap">
          <img src="images/payment.jpeg" alt="UPI QR Code for advance booking" width="200" height="200">
        </div>

        <div class="booking-upi-text">Advance Booking Token: ₹501</div>
        <p class="booking-step-guide">
          1. Scan and pay ₹501 via Google Pay / PhonePe / Paytm.<br>
          2. Send screenshot on WhatsApp (+91-9752041540) with your Name &amp; Gotra.<br>
          3. Pandit Ji confirms your auspicious Muhurat and timing immediately.
        </p>

        <a href="https://wa.me/919752041540?text=Hello%20Pandit%20Ji,%20I%20have%20paid%20the%20Rs.501%20advance%20token.%20Please%20confirm%20my%20puja%20booking." class="btn-whatsapp" target="_blank" rel="noopener">
          💬 Send Payment Screenshot on WhatsApp
        </a>
      </div>
    </div>
  </section>

  <!-- CERTIFICATES & RECOGNITION -->
  <section class="section section-alt">
    <div class="container">
      <div class="section-header">
        <span class="section-kicker">Authenticity &amp; Lineage</span>
        <h2 class="section-title">Certifications &amp; Recognition</h2>
        <div class="section-divider"></div>
        <p class="section-subtitle">Formal recognition of Pandit Rahul Sharma's dedicated Vedic service in Ujjain.</p>
      </div>

      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 20px;">
        <div style="background:#FFF; padding:12px; border-radius:var(--radius-md); border:1px solid var(--border-gold); box-shadow:var(--shadow-sm);">
          <img src="images/certificates/certificate-1.jpg" alt="Vedic Certificate 1" style="border-radius:6px;" loading="lazy">
        </div>
        <div style="background:#FFF; padding:12px; border-radius:var(--radius-md); border:1px solid var(--border-gold); box-shadow:var(--shadow-sm);">
          <img src="images/certificates/certificate-2.jpg" alt="Vedic Certificate 2" style="border-radius:6px;" loading="lazy">
        </div>
        <div style="background:#FFF; padding:12px; border-radius:var(--radius-md); border:1px solid var(--border-gold); box-shadow:var(--shadow-sm);">
          <img src="images/certificates/certificate-3.jpg" alt="Vedic Certificate 3" style="border-radius:6px;" loading="lazy">
        </div>
      </div>
      <div style="text-align: center; margin-top: 24px;">
        <a href="certificates.html" class="btn-secondary">View All Certificates &amp; Credentials →</a>
      </div>
    </div>
  </section>

  <!-- REVIEWS SECTION -->
  <section class="section">
    <div class="container">
      <div class="section-header">
        <span class="section-kicker">Devotee Feedback</span>
        <h2 class="section-title">Devotee Experiences &amp; Reviews</h2>
        <div class="section-divider"></div>
        <p class="section-subtitle">Real feedback from families who performed rituals in Ujjain with Pandit Rahul Sharma.</p>
      </div>

      <div class="reviews-grid">
        <div class="review-card">
          <div class="review-stars">★★★★★</div>
          <p class="review-text">"My sister's marriage was delayed by 4 years due to severe Mangal Dosh. We performed Bhat Puja at Mangalnath with Pandit Rahul Sharma Ji. Within 5 months, she got married happily in an established family. Truly grateful!"</p>
          <div class="review-author">Rajesh Singhania</div>
          <div class="review-city">Indore, M.P.</div>
        </div>

        <div class="review-card">
          <div class="review-stars">★★★★★</div>
          <p class="review-text">"I was suffering from Takshak Kaal Sarp Dosh causing sudden career breakdowns and divorce threats. Pandit Ji performed the 3-hour individual puja at Ramghat with complete purity. My life turned around completely."</p>
          <div class="review-author">Vikas Mehra</div>
          <div class="review-city">New Delhi</div>
        </div>

        <div class="review-card">
          <div class="review-stars">★★★★★</div>
          <p class="review-text">"We live in California and booked an online Mahamrityunjay Jaap for my father who was in ICU. Pandit Ji connected on video call daily for live Sankalp. My father recovered miraculously. Very transparent and divine experience."</p>
          <div class="review-author">Sunita Patel</div>
          <div class="review-city">San Jose, California (USA)</div>
        </div>
      </div>

      <div style="text-align: center; margin-top: 28px;">
        <a href="reviews.html" class="btn-secondary">Read All Devotee Reviews →</a>
      </div>
    </div>
  </section>

  <!-- FAQ SECTION -->
  <section class="section section-alt">
    <div class="container container-narrow">
      <div class="section-header">
        <span class="section-kicker">Frequently Asked Questions</span>
        <h2 class="section-title">Common Questions from Visiting Devotees</h2>
        <div class="section-divider"></div>
      </div>

      <div class="faq-wrap">
        <div class="faq-item active">
          <div class="faq-question">
            <span>Who is Pandit Rahul Sharma and what is his experience in Ujjain?</span>
            <span class="faq-icon">▼</span>
          </div>
          <div class="faq-answer">
            <p>Pandit Rahul Sharma is a senior Vedic scholar and priest based in Ujjain with over 15 years of uninterrupted experience performing rituals at Mangalnath Mandir, Mahakaleshwar, and Ramghat. Trained in Shukla Yajurveda, he has assisted thousands of devotees with authentic dosh nivaran.</p>
          </div>
        </div>

        <div class="faq-item">
          <div class="faq-question">
            <span>What are the primary specialized pujas performed in Ujjain?</span>
            <span class="faq-icon">▼</span>
          </div>
          <div class="faq-answer">
            <p>The top three specialist rituals in Ujjain are: 1. Kaal Sarp Dosh Nivaran (all 12 types), 2. Mangal Dosh Shanti &amp; Bhat Puja at Mangalnath Temple, and 3. Mahamrityunjay Jaap &amp; Rudrabhishek at Mahakal kshetra.</p>
          </div>
        </div>

        <div class="faq-item">
          <div class="faq-question">
            <span>How can I book a puja with Pandit Rahul Sharma?</span>
            <span class="faq-icon">▼</span>
          </div>
          <div class="faq-answer">
            <p>You can directly call +91-9752041540 or message on WhatsApp with your birth details. After selecting an auspicious date, a small ₹501 token confirms your slot.</p>
          </div>
        </div>

        <div class="faq-item">
          <div class="faq-question">
            <span>Can I participate in puja online if I cannot travel to Ujjain?</span>
            <span class="faq-icon">▼</span>
          </div>
          <div class="faq-answer">
            <p>Yes. Full HD live video streaming via WhatsApp or Zoom is conducted with live Sankalp, and sanctified Mahakal Bhasma, silver yantra, and prasad are safely couriered to your address.</p>
          </div>
        </div>

        <div class="faq-item">
          <div class="faq-question">
            <span>Where is Pandit Ji's office located in Ujjain?</span>
            <span class="faq-icon">▼</span>
          </div>
          <div class="faq-answer">
            <p>Near Mangalnath Mandir Road, Ujjain, Madhya Pradesh 456006. Devotees receive complete guidance on travel, hotels, and temple timings upon booking.</p>
          </div>
        </div>
      </div>
    </div>
  </section>
"""
    return header_html + body_html + footer_html


def build_all():
    print(f"Total inner pages to generate: {len(ALL_INNER_PAGES)}")
    generated_count = 0

    # 1. Generate Home
    home_html = render_homepage()
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(home_html)
    print("Generated index.html")
    generated_count += 1

    # 2. Generate all inner pages
    for p in ALL_INNER_PAGES:
        slug = p['slug']
        page_html = render_inner_page(p)
        filename = f"{slug}.html"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(page_html)
        print(f"Generated {filename}")
        generated_count += 1

    # 3. Generate Sitemap XML
    today_str = datetime.date.today().isoformat()
    sitemap_entries = [f"""  <url>
    <loc>https://vedicpujaujja.in/</loc>
    <lastmod>{today_str}</lastmod>
    <changefreq>daily</changefreq>
    <priority>1.0</priority>
  </url>"""]

    for p in ALL_INNER_PAGES:
        slug = p['slug']
        cat = p.get('category', '')
        if cat in ['kaal-sarp', 'mangal-dosh', 'shiva']:
            priority = "0.9"
        elif cat in ['temples', 'online-puja']:
            priority = "0.8"
        else:
            priority = "0.7"

        sitemap_entries.append(f"""  <url>
    <loc>https://vedicpujaujja.in/{slug}.html</loc>
    <lastmod>{today_str}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>{priority}</priority>
  </url>""")

    sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{chr(10).join(sitemap_entries)}
</urlset>"""

    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sitemap_xml)
    print(f"Generated sitemap.xml with {len(sitemap_entries)} URLs")

    # 4. Generate Robots.txt
    robots_txt = """User-agent: *
Allow: /

Sitemap: https://vedicpujaujja.in/sitemap.xml
"""
    with open("robots.txt", "w", encoding="utf-8") as f:
        f.write(robots_txt)
    print("Generated robots.txt")

    # 5. Copy Google Verification file
    with open("google9c0199c8014f6032.html", "w", encoding="utf-8") as f:
        f.write("google-site-verification: google9c0199c8014f6032.html")
    print("Generated google9c0199c8014f6032.html")

    print(f"\nSUCCESS: Generated grand portal with {generated_count} pages + sitemap + robots + verification!")

if __name__ == "__main__":
    build_all()
