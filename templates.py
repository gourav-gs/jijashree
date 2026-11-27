# templates.py
import json

def get_header(current_slug, title, category="home", breadcrumbs=None):
    bread_html = ""
    if breadcrumbs:
        bread_items = ['<li><a href="index.html">Home</a></li>']
        for name, url in breadcrumbs:
            if url:
                bread_items.append(f'<span class="breadcrumb-separator">›</span><li><a href="{url}">{name}</a></li>')
            else:
                bread_items.append(f'<span class="breadcrumb-separator">›</span><li class="breadcrumb-current">{name}</li>')
        bread_html = f"""
  <div class="breadcrumb-wrapper">
    <div class="container">
      <ul class="breadcrumb-list">
        {''.join(bread_items)}
      </ul>
    </div>
  </div>
"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  
  <!-- Favicon / Google Search & Browser Icons -->
  <link rel="icon" type="image/x-icon" href="favicon.ico">
  <link rel="icon" type="image/png" sizes="48x48" href="favicon-48x48.png">
  <link rel="icon" type="image/png" sizes="96x96" href="favicon-96x96.png">
  <link rel="icon" type="image/png" sizes="144x144" href="favicon-144x144.png">
  <link rel="icon" type="image/png" sizes="192x192" href="favicon-192x192.png">
  <link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">
  <link rel="manifest" href="site.webmanifest">
  <meta name="theme-color" content="#6B1A0A">

  <!-- Google Site Verification & Analytics -->
  <meta name="google-site-verification" content="8tVHhdxai47YyCwq0zmq6y_YgE933ibL46Ke-wsBgnI" />
  <script async src="https://www.googletagmanager.com/gtag/js?id=AW-18168884536"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'AW-18168884536');
  </script>

  <!-- Google Fonts: Playfair Display + Lato + Noto Serif Devanagari -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Lato:ital,wght@0,300;0,400;0,700;1,400&family=Noto+Serif+Devanagari:wght@400;600;700&family=Playfair+Display:ital,wght@0,500;0,700;0,800;1,400&display=swap" rel="stylesheet">

  <link rel="stylesheet" href="style.css">
  <script src="//translate.google.com/translate_a/element.js?cb=googleTranslateElementInit"></script>
</head>
<body>
  <div id="google_translate_element" style="display:none"></div>

  <!-- TOP BAR -->
  <header class="top-bar">
    <div class="container">
      <div class="top-bar-location">
        <span>📍 Mangalnath Mandir &amp; Ramghat, Ujjain (M.P.)</span>
      </div>
      <div class="top-bar-contact">
        <a href="tel:+919752041540">📞 +91-9752041540</a>
        <a href="mailto:rahulsharma78039@gmail.com">✉️ rahulsharma78039@gmail.com</a>
        <span>🕉️ 15+ Yrs Vedic Experience</span>
      </div>
    </div>
  </header>

  <!-- NAVIGATION -->
  <nav class="navbar" id="navbar">
    <div class="container">
      <a href="index.html" class="navbar-brand">
        <img src="images/logo/Logo.png" alt="Pandit Rahul Sharma Logo" class="navbar-logo" width="52" height="52">
        <div class="brand-text-wrap">
          <span class="brand-title">पंडित राहुल शर्मा</span>
          <span class="brand-subtitle">Vedic Puja Ujjain</span>
        </div>
      </a>

      <div class="nav-menu">
        <a href="index.html" class="nav-link {'active' if current_slug == 'index' else ''}">Home</a>
        <a href="kaal-sarp-dosh-puja-ujjain.html" class="nav-link {'active' if 'kaal-sarp' in current_slug else ''}">Kaal Sarp Puja</a>
        <a href="mangal-dosh-puja-ujjain.html" class="nav-link {'active' if 'mangal' in current_slug or 'bhat' in current_slug else ''}">Mangal Dosh</a>
        <a href="mahamrityunjay-jaap-ujjain.html" class="nav-link {'active' if 'mahamrityunjay' in current_slug or 'rudra' in current_slug else ''}">Mahamrityunjay</a>
        <a href="online-puja-booking-ujjain.html" class="nav-link {'active' if 'online' in current_slug else ''}">Online Puja</a>
        <a href="reviews.html" class="nav-link {'active' if current_slug == 'reviews' else ''}">Reviews</a>
        <a href="contact.html" class="nav-link {'active' if current_slug == 'contact' else ''}">Contact</a>
      </div>

      <div class="nav-actions">
        <button class="btn-translate" onclick="toggleLanguage()" id="translateBtn" aria-label="Change Language">
          🇮🇳 हिंदी
        </button>
        <a href="tel:+919752041540" class="nav-call-btn">
          📞 9752041540
        </a>
        <button class="mobile-menu-btn" id="mobileMenuBtn" aria-label="Open Navigation Menu">
          ☰
        </button>
      </div>
    </div>
  </nav>

  <!-- MOBILE DRAWER -->
  <div class="mobile-drawer-overlay" id="drawerOverlay"></div>
  <aside class="mobile-drawer" id="mobileDrawer">
    <div class="mobile-drawer-header">
      <div class="navbar-brand">
        <img src="images/logo/Logo.png" alt="Pandit Rahul Sharma" class="navbar-logo" width="44" height="44">
        <div class="brand-text-wrap">
          <span class="brand-title">पंडित राहुल शर्मा</span>
          <span class="brand-subtitle">उज्जैन तीर्थ पुरोहित</span>
        </div>
      </div>
      <button class="mobile-drawer-close" id="drawerCloseBtn" aria-label="Close Menu">✕</button>
    </div>
    <div class="mobile-nav-links">
      <a href="index.html">🏠 Home <span>›</span></a>
      <a href="kaal-sarp-dosh-puja-ujjain.html">🐍 Kaal Sarp Dosh Puja <span>›</span></a>
      <a href="mangal-dosh-puja-ujjain.html">🔴 Mangal Dosh / Bhat Puja <span>›</span></a>
      <a href="mahamrityunjay-jaap-ujjain.html">🔱 Mahamrityunjay Jaap <span>›</span></a>
      <a href="rudrabhishek-puja-ujjain.html">💧 Rudrabhishek Puja <span>›</span></a>
      <a href="narayan-nagbali-puja-ujjain.html">🪔 Narayan Nagbali Puja <span>›</span></a>
      <a href="pitra-dosh-puja-ujjain.html">🌾 Pitra Dosh Nivaran <span>›</span></a>
      <a href="navgrah-shanti-puja-ujjain.html">🪐 Navgrah Shanti Puja <span>›</span></a>
      <a href="kaal-sarp-puja-dates-muhurat.html">📅 Shubh Muhurat 2026 <span>›</span></a>
      <a href="kaal-sarp-puja-cost-ujjain.html">💰 Puja Cost &amp; Samagri <span>›</span></a>
      <a href="online-puja-booking-ujjain.html">📹 Online Puja Booking <span>›</span></a>
      <a href="about-pandit-ji.html">🙏 About Pandit Ji <span>›</span></a>
      <a href="gallery.html">🖼️ Puja Gallery <span>›</span></a>
      <a href="certificates.html">📜 Certificates <span>›</span></a>
      <a href="reviews.html">⭐ Devotee Reviews <span>›</span></a>
      <a href="contact.html">📞 Contact &amp; How to Reach <span>›</span></a>
    </div>
    <div style="margin-top: auto; padding-top: 20px;">
      <a href="tel:+919752041540" class="btn-primary" style="width: 100%; justify-content: center;">
        📞 Call: 9752041540
      </a>
    </div>
  </aside>

  {bread_html}
"""

def get_footer(current_slug):
    return """
  <!-- FOOTER -->
  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-col">
          <h4>पंडित राहुल शर्मा — उज्जैन</h4>
          <p style="color: #D2BFB1; font-size: 0.95rem; line-height: 1.7; margin-bottom: 16px;">
            Authentic Vedic scholar with 15+ years of ritual expertise at Mangalnath Mandir, Mahakaleshwar &amp; Ramghat, Ujjain. Thousands of devotees guided in overcoming planetary obstacles with genuine Vedic procedures.
          </p>
          <div style="display: flex; gap: 10px; flex-direction: column; font-size: 0.9rem; color: #FAF0D7;">
            <div>📍 Ujjain, Madhya Pradesh (Near Mangalnath Mandir)</div>
            <div>📞 Direct Call: <a href="tel:+919752041540" style="color:#FFF; font-weight:700;">+91-9752041540</a></div>
            <div>💬 WhatsApp: <a href="https://wa.me/919752041540" style="color:#25D366; font-weight:700;">+91-9752041540</a></div>
            <div>✉️ Email: rahulsharma78039@gmail.com</div>
          </div>
        </div>

        <div class="footer-col">
          <h4>Kaal Sarp Ecosystem</h4>
          <div class="footer-links">
            <a href="kaal-sarp-dosh-puja-ujjain.html">Kaal Sarp Dosh Puja Ujjain</a>
            <a href="anant-kaal-sarp-dosh.html">Anant Kaal Sarp Dosh</a>
            <a href="kulik-kaal-sarp-dosh.html">Kulik Kaal Sarp Dosh</a>
            <a href="vasuki-kaal-sarp-dosh.html">Vasuki Kaal Sarp Dosh</a>
            <a href="shankhpal-kaal-sarp-dosh.html">Shankhpal Kaal Sarp Dosh</a>
            <a href="takshak-kaal-sarp-dosh.html">Takshak Kaal Sarp Dosh</a>
            <a href="sheshnag-kaal-sarp-dosh.html">Sheshnag Kaal Sarp Dosh</a>
            <a href="kaal-sarp-puja-cost-ujjain.html">Puja Cost in Ujjain</a>
            <a href="kaal-sarp-puja-dates-muhurat.html">Shubh Muhurat Calendar</a>
          </div>
        </div>

        <div class="footer-col">
          <h4>Mangal Dosh &amp; Other Pujas</h4>
          <div class="footer-links">
            <a href="mangal-dosh-puja-ujjain.html">Mangal Dosh Puja Ujjain</a>
            <a href="bhat-puja-mangalnath-ujjain.html">Bhat Puja at Mangalnath</a>
            <a href="ark-vivah-ujjain.html">Ark Vivah Ritual</a>
            <a href="kumbh-vivah-ujjain.html">Kumbh Vivah Ritual</a>
            <a href="mahamrityunjay-jaap-ujjain.html">Mahamrityunjay Jaap</a>
            <a href="rudrabhishek-puja-ujjain.html">Rudrabhishek Puja</a>
            <a href="narayan-nagbali-puja-ujjain.html">Narayan Nagbali Puja</a>
            <a href="pitra-dosh-puja-ujjain.html">Pitra Dosh Nivaran</a>
            <a href="navgrah-shanti-puja-ujjain.html">Navgrah Shanti Puja</a>
          </div>
        </div>

        <div class="footer-col">
          <h4>Sacred Temples &amp; Info</h4>
          <div class="footer-links">
            <a href="mangalnath-mandir-ujjain.html">Mangalnath Mandir Guide</a>
            <a href="mahakaleshwar-temple-ujjain.html">Mahakaleshwar Jyotirlinga</a>
            <a href="ramghat-ujjain-puja.html">Ramghat Shipra River</a>
            <a href="online-puja-booking-ujjain.html">Online Puja Live Streaming</a>
            <a href="about-pandit-ji.html">About Pandit Rahul Sharma</a>
            <a href="gallery.html">Puja Photo Gallery</a>
            <a href="certificates.html">Pandit Credentials</a>
            <a href="privacy-policy.html">Privacy Policy</a>
            <a href="terms.html">Terms &amp; Conditions</a>
            <a href="refund-policy.html">Refund &amp; Cancellation</a>
          </div>
        </div>
      </div>

      <div class="footer-bottom">
        <p>© 2026 Pandit Rahul Sharma (पंडित राहुल शर्मा) — Vedic Puja Services Ujjain. All Rights Reserved.</p>
        <p style="margin-top: 6px;">Authentic Vedic ceremonies performed with Vedic samagri at Mangalnath, Mahakal &amp; Ramghat.</p>
      </div>
    </div>
  </footer>

  <!-- STICKY MOBILE BOTTOM BAR -->
  <aside class="mobile-bottom-bar" aria-label="Quick Contact">
    <a href="tel:+919752041540" class="bar-call">
      <span>📞 Call Pandit Ji</span>
    </a>
    <a href="https://wa.me/919752041540?text=Hello%20Pandit%20Rahul%20Sharma%20Ji,%20I%20want%20to%20book%20a%20puja%20service%20in%20Ujjain.%20Please%20guide%20me." class="bar-whatsapp" target="_blank" rel="noopener">
      <span>💬 WhatsApp Now</span>
    </a>
  </aside>

  <script src="script.js"></script>
</body>
</html>
"""

def generate_schema(page_data):
    """Generate Schema.org JSON-LD for LocalBusiness/ReligiousService, BreadcrumbList, and FAQPage."""
    slug = page_data.get('slug', 'index')
    url = f"https://vedicpujaujja.in/{slug}.html" if slug != 'index' else "https://vedicpujaujja.in/"
    title = page_data.get('title', 'Pandit Rahul Sharma - Vedic Puja Ujjain')
    description = page_data.get('description', '')

    schemas = []

    # 1. LocalBusiness / ReligiousService Schema
    religious_service = {
        "@context": "https://schema.org",
        "@type": "ReligiousService",
        "name": f"{title} - Pandit Rahul Sharma",
        "url": url,
        "description": description,
        "image": "https://vedicpujaujja.in/favicon-512x512.png",
        "telephone": "+91-9752041540",
        "priceRange": "₹₹",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Mangalnath Mandir Road",
            "addressLocality": "Ujjain",
            "addressRegion": "Madhya Pradesh",
            "postalCode": "456006",
            "addressCountry": "IN"
        },
        "geo": {
            "@type": "GeoCoordinates",
            "latitude": "23.2115",
            "longitude": "75.7672"
        },
        "openingHoursSpecification": [
            {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                "opens": "06:00",
                "closes": "21:00"
            }
        ],
        "provider": {
            "@type": "Person",
            "name": "Pandit Rahul Sharma",
            "jobTitle": "Vedic Scholar & Priest",
            "telephone": "+91-9752041540",
            "email": "rahulsharma78039@gmail.com"
        }
    }
    schemas.append(religious_service)

    # 2. BreadcrumbList Schema
    breadcrumbs = page_data.get('breadcrumbs', [])
    if breadcrumbs:
        items = [{
            "@type": "ListItem",
            "position": 1,
            "name": "Home",
            "item": "https://vedicpujaujja.in/"
        }]
        for idx, (b_name, b_url) in enumerate(breadcrumbs, start=2):
            item_data = {
                "@type": "ListItem",
                "position": idx,
                "name": b_name
            }
            if b_url:
                item_data["item"] = f"https://vedicpujaujja.in/{b_url}"
            items.append(item_data)
        schemas.append({
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": items
        })

    # 3. FAQPage Schema
    faqs = page_data.get('faqs', [])
    if faqs:
        main_entity = []
        for q, a in faqs:
            main_entity.append({
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": a
                }
            })
        schemas.append({
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": main_entity
        })

    return "\n".join([f'<script type="application/ld+json">\n{json.dumps(s, indent=2, ensure_ascii=False)}\n</script>' for s in schemas])
