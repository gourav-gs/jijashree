# templates.py
import json
import html

BASE_URL = "https://pandit-ji-ujjain.onrender.com"

DEFAULT_KEYWORDS = (
    "pandit ji ujjain, best pandit ji in ujjain, ujjain pandit ji, pandit ji ujjain contact number, "
    "kaal sarp puja ujjain, kaal sarp dosh puja ujjain, mangal dosh puja ujjain, bhat puja mangalnath, "
    "mahamrityunjay jaap ujjain, rudrabhishek ujjain, pandit rahul sharma ujjain"
)

def get_header(
    current_slug,
    title,
    category="home",
    breadcrumbs=None,
    description="",
    keywords="",
    og_image="images/pandit-hero.jpg",
    base_url=BASE_URL,
):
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

    page_url = f"{base_url}/" if current_slug == "index" else f"{base_url}/{current_slug}.html"
    img_abs = f"{base_url}/{og_image.lstrip('/')}"
    esc_title = html.escape(title, quote=True)
    esc_desc = html.escape(
        description or "Pandit Ji Ujjain — Book authentic Kaal Sarp Dosh Puja, Mangal Dosh Bhat Puja at Mangalnath & Rudrabhishek with Pandit Rahul Sharma (+91-9752041540).",
        quote=True,
    )
    esc_kw = html.escape(keywords or DEFAULT_KEYWORDS, quote=True)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc_title}</title>
  <meta name="description" content="{esc_desc}">
  <meta name="keywords" content="{esc_kw}">
  <meta name="author" content="Pandit Rahul Sharma — Pandit Ji Ujjain">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">

  <!-- Open Graph / WhatsApp / Social Preview -->
  <meta property="og:site_name" content="Pandit Ji Ujjain — Pandit Rahul Sharma">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="en_IN">
  <meta property="og:url" content="{page_url}">
  <meta property="og:title" content="{esc_title}">
  <meta property="og:description" content="{esc_desc}">
  <meta property="og:image" content="{img_abs}">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc_title}">
  <meta name="twitter:description" content="{esc_desc}">
  <meta name="twitter:image" content="{img_abs}">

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
</head>
<body>
  <div id="google_translate_element" style="display:none"></div>

  <!-- TOP BAR -->
  <header class="top-bar">
    <div class="container">
      <div class="top-bar-location">
        <span>📍 Pandit Ji Ujjain • Mangalnath Mandir &amp; Ramghat (M.P.)</span>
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
        <img src="images/logo/Logo.png" alt="Pandit Ji Ujjain - Pandit Rahul Sharma Logo" class="navbar-logo" width="52" height="52">
        <div class="brand-text-wrap">
          <span class="brand-title">पंडित राहुल शर्मा</span>
          <span class="brand-subtitle">Pandit Ji Ujjain • Vedic Puja</span>
        </div>
      </a>

      <div class="nav-menu">
        <a href="index.html" class="nav-link {'active' if current_slug == 'index' else ''}">Home</a>
        <a href="pandit-ji-ujjain.html" class="nav-link {'active' if 'pandit' in current_slug else ''}">Pandit Ji</a>
        <a href="kaal-sarp-dosh-puja-ujjain.html" class="nav-link {'active' if 'kaal-sarp' in current_slug else ''}">Kaal Sarp</a>
        <a href="mangal-dosh-puja-ujjain.html" class="nav-link {'active' if 'mangal' in current_slug or 'bhat' in current_slug else ''}">Mangal Dosh</a>
        <a href="mahamrityunjay-jaap-ujjain.html" class="nav-link {'active' if 'mahamrityunjay' in current_slug or 'rudra' in current_slug else ''}">Mahamrityunjay</a>
        <a href="online-puja-booking-ujjain.html" class="nav-link {'active' if 'online' in current_slug else ''}">Online Puja</a>
        <a href="contact.html" class="nav-link {'active' if current_slug == 'contact' else ''}">Contact</a>
      </div>

      <div class="nav-actions">
        <button class="btn-translate notranslate" onclick="toggleLanguage()" id="translateBtn" aria-label="Change Language">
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

  <!-- MOBILE SWIPEABLE QUICK PUJA STRIP -->
  <div class="mobile-quick-strip" aria-label="Quick Puja Links">
    <a href="pandit-ji-ujjain.html" class="quick-chip highlight">🙏 Pandit Ji Ujjain</a>
    <a href="kaal-sarp-dosh-puja-ujjain.html" class="quick-chip">🐍 Kaal Sarp Puja</a>
    <a href="bhat-puja-mangalnath-ujjain.html" class="quick-chip">🔴 Bhat Puja</a>
    <a href="mangal-dosh-puja-ujjain.html" class="quick-chip">💍 Mangal Dosh</a>
    <a href="mahamrityunjay-jaap-ujjain.html" class="quick-chip">🔱 Mahamrityunjay</a>
    <a href="rudrabhishek-puja-ujjain.html" class="quick-chip">💧 Rudrabhishek</a>
    <a href="kaal-sarp-puja-cost-ujjain.html" class="quick-chip">💰 Puja Cost</a>
    <a href="kaal-sarp-puja-dates-muhurat.html" class="quick-chip">📅 Muhurat</a>
    <a href="online-puja-booking-ujjain.html" class="quick-chip">📹 Online Puja</a>
  </div>

  <!-- MOBILE DRAWER -->
  <div class="mobile-drawer-overlay" id="drawerOverlay"></div>
  <aside class="mobile-drawer" id="mobileDrawer">
    <div class="mobile-drawer-header">
      <div class="navbar-brand">
        <img src="images/logo/Logo.png" alt="Pandit Ji Ujjain - Pandit Rahul Sharma" class="navbar-logo" width="44" height="44">
        <div class="brand-text-wrap">
          <span class="brand-title">पंडित राहुल शर्मा</span>
          <span class="brand-subtitle">पंडित जी उज्जैन • तीर्थ पुरोहित</span>
        </div>
      </div>
      <button class="mobile-drawer-close" id="drawerCloseBtn" aria-label="Close Menu">✕</button>
    </div>
    <div class="mobile-nav-links">
      <a href="index.html">🏠 Home <span>›</span></a>
      <a href="pandit-ji-ujjain.html">🙏 Pandit Ji Ujjain (Guide) <span>›</span></a>
      <a href="ujjain-pandit-ji-contact-number.html">📞 Ujjain Pandit Contact Number <span>›</span></a>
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
      <a href="about-pandit-ji.html">📖 About Pandit Rahul Sharma <span>›</span></a>
      <a href="gallery.html">🖼️ Puja Gallery <span>›</span></a>
      <a href="certificates.html">📜 Certificates <span>›</span></a>
      <a href="reviews.html">⭐ Devotee Reviews <span>›</span></a>
      <a href="contact.html">📍 Contact &amp; How to Reach <span>›</span></a>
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
          <h4>पंडित जी उज्जैन — पंडित राहुल शर्मा</h4>
          <p style="color: #D2BFB1; font-size: 0.95rem; line-height: 1.7; margin-bottom: 16px;">
            Trusted <strong>Pandit Ji Ujjain</strong> with 15+ years of authentic Vedic ritual expertise at Mangalnath Mandir, Mahakaleshwar &amp; Ramghat, Ujjain. Dedicated guidance for Kaal Sarp Dosh, Mangal Dosh Bhat Puja, and Mahamrityunjay Jaap.
          </p>
          <div style="display: flex; gap: 10px; flex-direction: column; font-size: 0.9rem; color: #FAF0D7;">
            <div>📍 Mangalnath Mandir Road, Ujjain, M.P. 456006</div>
            <div>📞 Direct Call: <a href="tel:+919752041540" style="color:#FFF; font-weight:700;">+91-9752041540</a></div>
            <div>💬 WhatsApp: <a href="https://wa.me/919752041540" style="color:#25D366; font-weight:700;">+91-9752041540</a></div>
            <div>✉️ Email: rahulsharma78039@gmail.com</div>
          </div>
        </div>

        <div class="footer-col">
          <h4>Kaal Sarp Ecosystem</h4>
          <div class="footer-links">
            <a href="kaal-sarp-dosh-puja-ujjain.html">Kaal Sarp Dosh Puja Ujjain</a>
            <a href="best-pandit-for-kaal-sarp-puja-ujjain.html">Best Kaal Sarp Pandit Ujjain</a>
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
          <h4>Pandit Ji Ujjain &amp; Temples</h4>
          <div class="footer-links">
            <a href="pandit-ji-ujjain.html">Pandit Ji Ujjain (Main Guide)</a>
            <a href="ujjain-pandit-ji-contact-number.html">Pandit Ji Contact Number</a>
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
        <p>© 2026 Pandit Ji Ujjain — Pandit Rahul Sharma (पंडित राहुल शर्मा). All Rights Reserved.</p>
        <p style="margin-top: 6px;">Authentic Vedic ceremonies performed with Vedic samagri at Mangalnath, Mahakaleshwar &amp; Ramghat, Ujjain.</p>
      </div>
    </div>
  </footer>

  <!-- STICKY MOBILE BOTTOM BAR -->
  <aside class="mobile-bottom-bar" aria-label="Quick Contact">
    <a href="tel:+919752041540" class="bar-call">
      <svg class="bar-icon-svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M6.62 10.79a15.05 15.05 0 006.59 6.59l2.2-2.2a1 1 0 011.01-.24c1.12.37 2.33.57 3.58.57a1 1 0 011 1V20a1 1 0 01-1 1C10.61 21 3 13.39 3 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.46.57 3.58a1 1 0 01-.25 1.01l-2.2 2.2z"/></svg>
      <span>Call Now</span>
    </a>
    <a href="https://wa.me/919752041540?text=Hello%20Pandit%20Ji%20Ujjain%20(Rahul%20Sharma%20Ji),%20I%20want%20to%20book%20a%20puja%20service%20in%20Ujjain.%20Please%20guide%20me." class="bar-whatsapp" target="_blank" rel="noopener">
      <svg class="bar-icon-svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2zm5.79 14.07c-.24.68-1.42 1.3-1.97 1.38-.52.08-1.18.11-1.9-.12-.44-.14-1-.33-1.71-.64-3-1.3-4.96-4.35-5.11-4.55-.15-.2-1.22-1.62-1.22-3.09 0-1.47.77-2.2 1.04-2.5.27-.3.6-.37.8-.37.2 0 .4 0 .57.01.18.01.43-.07.67.51.25.6.85 2.08.92 2.23.08.15.13.33.03.53-.1.2-.15.33-.3.5-.15.17-.32.38-.45.51-.15.15-.31.31-.13.61.18.3.78 1.29 1.68 2.09 1.15 1.03 2.13 1.35 2.43 1.5.3.15.48.13.66-.08.18-.2.76-.89.96-1.19.2-.3.4-.25.67-.15.27.1 1.74.82 2.04.97.3.15.5.22.57.35.08.12.08.73-.16 1.41z"/></svg>
      <span>WhatsApp Puja</span>
    </a>
  </aside>

  <script src="script.js"></script>
</body>
</html>
"""

def generate_schema(page_data, base_url=BASE_URL):
    """Generate Schema.org JSON-LD for WebSite, ReligiousService, BreadcrumbList, and FAQPage."""
    slug = page_data.get('slug', 'index')
    url = f"{base_url}/{slug}.html" if slug != 'index' else f"{base_url}/"
    title = page_data.get('title', 'Pandit Ji Ujjain — Pandit Rahul Sharma')
    description = page_data.get('description', '')

    schemas = []

    if slug == 'index':
        schemas.append({
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "Pandit Ji Ujjain",
            "alternateName": ["Pandit Rahul Sharma Ujjain", "Ujjain Pandit Ji", "Vedic Puja Ujjain"],
            "url": f"{base_url}/"
        })

    # LocalBusiness / ReligiousService Schema
    religious_service = {
        "@context": "https://schema.org",
        "@type": "ReligiousService",
        "name": "Pandit Ji Ujjain — Pandit Rahul Sharma" if slug == "index" else f"{title}",
        "alternateName": ["Pandit Ji Ujjain", "Ujjain Pandit Ji", "Pandit Rahul Sharma Ujjain", "Vedic Puja Ujjain"],
        "url": url,
        "description": description,
        "image": f"{base_url}/favicon-512x512.png",
        "telephone": "+91-9752041540",
        "priceRange": "₹₹",
        "areaServed": ["Ujjain", "Indore", "Madhya Pradesh", "India", "Worldwide"],
        "knowsAbout": [
            "Kaal Sarp Dosh Puja Ujjain",
            "Mangal Dosh Puja Ujjain",
            "Bhat Puja Mangalnath Mandir",
            "Mahamrityunjay Jaap Ujjain",
            "Rudrabhishek Puja",
            "Narayan Nagbali Puja",
            "Pitra Dosh Nivaran"
        ],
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
            "alternateName": "Pandit Ji Ujjain",
            "jobTitle": "Vedic Scholar & Priest in Ujjain",
            "telephone": "+91-9752041540",
            "email": "rahulsharma78039@gmail.com"
        }
    }
    schemas.append(religious_service)

    # BreadcrumbList Schema
    breadcrumbs = page_data.get('breadcrumbs', [])
    if breadcrumbs:
        items = [{
            "@type": "ListItem",
            "position": 1,
            "name": "Home",
            "item": f"{base_url}/"
        }]
        for idx, (b_name, b_url) in enumerate(breadcrumbs, start=2):
            item_data = {
                "@type": "ListItem",
                "position": idx,
                "name": b_name
            }
            if b_url:
                item_data["item"] = f"{base_url}/{b_url}"
            items.append(item_data)
        schemas.append({
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": items
        })

    # FAQPage Schema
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
