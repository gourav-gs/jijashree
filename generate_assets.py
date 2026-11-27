# generate_assets.py
import os

def create_css(out_path):
    css_content = """/* ==========================================================================
   PANDIT JI UJJAIN — VEDIC PUJA PORTAL STYLESHEET
   Mobile-First, Calm, Divine, Sacred Luxury Vedic Theme
   ========================================================================== */

/* --- ROOT VARIABLES & DESIGN TOKENS --- */
:root {
  --primary-maroon: #6B1A0A;
  --maroon-dark: #4A0E04;
  --maroon-light: #8E2B18;
  --saffron: #E8750A;
  --saffron-light: #FFF2E5;
  --saffron-glow: rgba(232, 117, 10, 0.15);
  --gold: #C8960A;
  --gold-light: #FAF0D7;
  --gold-border: #E8C87A;
  --bg-primary: #FDFBF7;
  --bg-card: #FFFFFF;
  --bg-warm: #FAF4EC;
  --text-dark: #2A170E;
  --text-muted: #6B554B;
  --text-light: #947E74;
  --border-subtle: #EFE6DC;
  --border-gold: #DFCA9B;
  --shadow-sm: 0 2px 8px rgba(107, 26, 10, 0.06);
  --shadow-md: 0 6px 20px rgba(107, 26, 10, 0.08);
  --shadow-lg: 0 12px 36px rgba(107, 26, 10, 0.12);
  --radius-sm: 8px;
  --radius-md: 14px;
  --radius-lg: 20px;
  --font-serif: 'Playfair Display', Georgia, serif;
  --font-sans: 'Lato', -apple-system, BlinkMacSystemFont, sans-serif;
  --font-devanagari: 'Noto Serif Devanagari', 'Playfair Display', serif;
  --transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}

/* --- RESET & GLOBAL SETTINGS --- */
*, *::before, *::after {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

html {
  scroll-behavior: smooth;
  font-size: 16px;
  -webkit-text-size-adjust: 100%;
}

body {
  font-family: var(--font-sans);
  background-color: var(--bg-primary);
  color: var(--text-dark);
  line-height: 1.68;
  overflow-x: hidden;
  padding-bottom: 84px; /* Comfortable clearance for floating bottom bar */
  top: 0 !important;
}

@media (min-width: 992px) {
  body {
    padding-bottom: 0;
  }
}

/* Hide Google Translate Top Banner Bar */
.goog-te-banner-frame.skiptranslate,
iframe.goog-te-banner-frame,
.VIpgJd-ZVi9od-ORHb-OEVmcd,
.VIpgJd-ZVi9od-aZ2wEe-wOHMyf,
#goog-gt-tt {
  display: none !important;
}

img {
  max-width: 100%;
  height: auto;
  display: block;
}

a {
  color: inherit;
  text-decoration: none;
  transition: var(--transition);
}

ul, ol {
  list-style: none;
}

/* --- TYPOGRAPHY --- */
h1, h2, h3, h4, .font-serif {
  font-family: var(--font-serif);
  color: var(--primary-maroon);
  line-height: 1.28;
  font-weight: 700;
}

.devanagari-font, .hindi-text {
  font-family: var(--font-devanagari);
}

p {
  margin-bottom: 1rem;
  color: var(--text-muted);
}

.lead {
  font-size: 1.08rem;
  line-height: 1.78;
  color: var(--text-dark);
}

/* --- CONTAINER --- */
.container {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 16px;
}

@media (min-width: 768px) {
  .container {
    padding: 0 24px;
  }
}

.container-narrow {
  max-width: 900px;
}

/* --- TOP BAR (DESKTOP ONLY — REMOVED ON MOBILE INTERFACE) --- */
.top-bar {
  display: none;
  background: linear-gradient(90deg, var(--maroon-dark), var(--primary-maroon));
  color: #FFF2E5;
  font-size: 0.85rem;
  padding: 8px 0;
  border-bottom: 1px solid rgba(200, 150, 10, 0.3);
}

@media (min-width: 992px) {
  .top-bar {
    display: block;
  }
}

.top-bar .container {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
}

.top-bar-location {
  display: flex;
  align-items: center;
  gap: 6px;
}

.top-bar-contact {
  display: flex;
  align-items: center;
  gap: 16px;
}

.top-bar-contact a {
  color: #FFF2E5;
  display: inline-flex;
  align-items: center;
  gap: 4px;
}

.top-bar-contact a:hover {
  color: var(--gold-border);
}

/* --- MAIN NAVBAR (MOBILE-FIRST COMPACT) --- */
.navbar {
  position: sticky;
  top: 0;
  background: rgba(253, 251, 247, 0.96);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  z-index: 1000;
  border-bottom: 1px solid var(--border-subtle);
  transition: var(--transition);
  box-shadow: 0 2px 12px rgba(107, 26, 10, 0.05);
}

.navbar .container {
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 62px;
  gap: 8px;
}

@media (min-width: 992px) {
  .navbar .container {
    height: 76px;
  }
}

.navbar-brand {
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 0;
}

.navbar-logo {
  height: 42px;
  width: 42px;
  border-radius: 50%;
  object-fit: cover;
  box-shadow: var(--shadow-sm);
  background: #FFF;
  flex-shrink: 0;
}

@media (min-width: 992px) {
  .navbar-logo {
    height: 52px;
    width: 52px;
  }
}

.brand-text-wrap {
  display: flex;
  flex-direction: column;
  min-width: 0;
}

.brand-title {
  font-size: 1rem;
  font-weight: 700;
  color: var(--primary-maroon);
  line-height: 1.15;
  font-family: var(--font-serif);
  white-space: nowrap;
}

@media (min-width: 992px) {
  .brand-title {
    font-size: 1.15rem;
  }
}

.brand-subtitle {
  font-size: 0.68rem;
  color: var(--saffron);
  font-weight: 700;
  letter-spacing: 0.4px;
  text-transform: uppercase;
  white-space: nowrap;
}

@media (min-width: 992px) {
  .brand-subtitle {
    font-size: 0.75rem;
  }
}

.nav-menu {
  display: none;
  align-items: center;
  gap: 20px;
}

@media (min-width: 992px) {
  .nav-menu {
    display: flex;
  }
}

.nav-link {
  font-size: 0.92rem;
  font-weight: 600;
  color: var(--text-dark);
  padding: 8px 4px;
  position: relative;
  white-space: nowrap;
}

.nav-link:hover, .nav-link.active {
  color: var(--primary-maroon);
}

.nav-link::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 0;
  height: 2px;
  background: var(--saffron);
  transition: var(--transition);
}

.nav-link:hover::after, .nav-link.active::after {
  width: 100%;
}

.nav-actions {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
}

.btn-translate {
  background: var(--saffron-light);
  color: var(--maroon-dark);
  border: 1px solid var(--border-gold);
  border-radius: 30px;
  padding: 6px 12px;
  font-size: 0.8rem;
  font-weight: 700;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 5px;
  transition: var(--transition);
  white-space: nowrap;
}

.btn-translate:hover {
  background: var(--saffron);
  color: #FFF;
}

.nav-call-btn {
  background: linear-gradient(135deg, var(--saffron), var(--primary-maroon));
  color: #FFF;
  padding: 8px 18px;
  border-radius: 30px;
  font-size: 0.9rem;
  font-weight: 700;
  display: none;
  align-items: center;
  gap: 6px;
  box-shadow: 0 4px 12px rgba(232, 117, 10, 0.25);
}

@media (min-width: 768px) {
  .nav-call-btn {
    display: inline-flex;
  }
}

.mobile-menu-btn {
  background: var(--bg-warm);
  border: 1px solid var(--border-gold);
  border-radius: 8px;
  font-size: 1.3rem;
  color: var(--primary-maroon);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 38px;
  height: 38px;
}

@media (min-width: 992px) {
  .mobile-menu-btn {
    display: none;
  }
}

/* --- MOBILE SWIPEABLE QUICK PUJA STRIP --- */
.mobile-quick-strip {
  display: flex;
  align-items: center;
  gap: 8px;
  overflow-x: auto;
  padding: 10px 16px;
  background: #FFF8EE;
  border-bottom: 1px solid var(--border-subtle);
  -webkit-overflow-scrolling: touch;
  scrollbar-width: none;
}

.mobile-quick-strip::-webkit-scrollbar {
  display: none;
}

@media (min-width: 992px) {
  .mobile-quick-strip {
    display: none;
  }
}

.quick-chip {
  flex: 0 0 auto;
  background: #FFF;
  border: 1px solid var(--border-gold);
  color: var(--primary-maroon);
  padding: 6px 13px;
  border-radius: 24px;
  font-size: 0.8rem;
  font-weight: 700;
  box-shadow: 0 1px 4px rgba(107, 26, 10, 0.06);
  white-space: nowrap;
}

.quick-chip.highlight {
  background: linear-gradient(135deg, #FFF0DC, #FFE3BF);
  border-color: var(--saffron);
}

/* --- MOBILE DRAWER --- */
.mobile-drawer {
  position: fixed;
  top: 0;
  right: -100%;
  width: 84%;
  max-width: 340px;
  height: 100vh;
  background: #FFFDF9;
  z-index: 2000;
  box-shadow: -4px 0 24px rgba(107, 26, 10, 0.2);
  transition: right 0.35s cubic-bezier(0.16, 1, 0.3, 1);
  padding: 20px;
  display: flex;
  flex-direction: column;
  overflow-y: auto;
}

.mobile-drawer.open {
  right: 0;
}

.mobile-drawer-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 18px;
  padding-bottom: 14px;
  border-bottom: 1px solid var(--border-subtle);
}

.mobile-drawer-close {
  background: var(--bg-warm);
  border: 1px solid var(--border-gold);
  border-radius: 8px;
  width: 36px;
  height: 36px;
  font-size: 1.25rem;
  color: var(--primary-maroon);
  cursor: pointer;
}

.mobile-nav-links {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.mobile-nav-links a {
  font-size: 0.98rem;
  font-weight: 600;
  color: var(--text-dark);
  padding: 8px 0;
  border-bottom: 1px solid rgba(239, 230, 220, 0.6);
  display: flex;
  justify-content: space-between;
}

.mobile-drawer-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100vh;
  background: rgba(0, 0, 0, 0.5);
  z-index: 1999;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.3s ease;
}

.mobile-drawer-overlay.open {
  opacity: 1;
  pointer-events: auto;
}

/* --- BREADCRUMBS --- */
.breadcrumb-wrapper {
  background: var(--bg-warm);
  padding: 10px 0;
  border-bottom: 1px solid var(--border-subtle);
  font-size: 0.82rem;
}

.breadcrumb-list {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
  color: var(--text-muted);
}

.breadcrumb-list a:hover {
  color: var(--saffron);
}

.breadcrumb-separator {
  color: var(--gold);
}

.breadcrumb-current {
  color: var(--primary-maroon);
  font-weight: 700;
}

/* --- HERO SECTION (MOBILE-FIRST LAYOUT) --- */
.hero {
  position: relative;
  background: linear-gradient(180deg, #FFF6EB 0%, #FDFBF7 100%);
  padding: 24px 0 36px;
  overflow: hidden;
  border-bottom: 1px solid var(--border-subtle);
}

@media (min-width: 992px) {
  .hero {
    padding: 44px 0 54px;
  }
}

.hero::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: linear-gradient(90deg, var(--maroon-dark), var(--saffron), var(--gold), var(--primary-maroon));
}

.hero-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 24px;
  align-items: center;
}

@media (min-width: 992px) {
  .hero-grid {
    grid-template-columns: 1.25fr 0.95fr;
    gap: 36px;
  }
}

/* Mobile-only compact Pandit avatar banner right inside Hero */
.mobile-pandit-mini {
  display: flex;
  align-items: center;
  gap: 12px;
  background: #FFF;
  border: 1px solid var(--border-gold);
  border-radius: 50px;
  padding: 6px 14px 6px 6px;
  margin-bottom: 14px;
  box-shadow: var(--shadow-sm);
  width: fit-content;
  max-width: 100%;
}

.mobile-pandit-mini img {
  width: 44px;
  height: 44px;
  border-radius: 50%;
  object-fit: cover;
  object-position: top center;
  border: 2px solid var(--saffron);
  flex-shrink: 0;
}

.mobile-pandit-mini-info {
  display: flex;
  flex-direction: column;
  line-height: 1.25;
}

.mobile-pandit-mini-name {
  font-size: 0.85rem;
  font-weight: 700;
  color: var(--primary-maroon);
}

.mobile-pandit-mini-sub {
  font-size: 0.72rem;
  color: var(--saffron);
  font-weight: 700;
}

@media (min-width: 992px) {
  .mobile-pandit-mini {
    display: none;
  }
}

.hero-badge {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: #FFF;
  color: var(--primary-maroon);
  border: 1px solid var(--border-gold);
  border-radius: 30px;
  padding: 5px 14px;
  font-size: 0.8rem;
  font-weight: 700;
  margin-bottom: 12px;
  box-shadow: var(--shadow-sm);
}

@media (min-width: 768px) {
  .hero-badge {
    font-size: 0.85rem;
    padding: 6px 16px;
    margin-bottom: 18px;
  }
}

.hero-title {
  font-size: clamp(1.7rem, 5vw, 2.75rem);
  color: var(--primary-maroon);
  margin-bottom: 10px;
  line-height: 1.22;
}

.hero-subtitle {
  font-size: clamp(0.98rem, 3vw, 1.15rem);
  color: var(--saffron);
  font-weight: 700;
  margin-bottom: 12px;
  font-family: var(--font-devanagari);
}

.hero-desc {
  font-size: 0.98rem;
  color: var(--text-muted);
  line-height: 1.72;
  margin-bottom: 20px;
}

@media (min-width: 768px) {
  .hero-desc {
    font-size: 1.05rem;
    margin-bottom: 28px;
  }
}

.hero-actions {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 20px;
}

@media (min-width: 520px) {
  .hero-actions {
    flex-direction: row;
    flex-wrap: wrap;
    gap: 14px;
  }
}

.btn-primary {
  background: linear-gradient(135deg, var(--saffron), var(--primary-maroon));
  color: #FFF;
  padding: 13px 24px;
  border-radius: 40px;
  font-weight: 700;
  font-size: 0.96rem;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  box-shadow: 0 6px 18px rgba(232, 117, 10, 0.3);
  border: none;
  cursor: pointer;
  transition: var(--transition);
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(232, 117, 10, 0.4);
  color: #FFF;
}

.btn-secondary {
  background: #FFF;
  color: var(--primary-maroon);
  border: 1px solid var(--border-gold);
  padding: 13px 24px;
  border-radius: 40px;
  font-weight: 700;
  font-size: 0.96rem;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  box-shadow: var(--shadow-sm);
  transition: var(--transition);
}

.btn-secondary:hover {
  background: var(--saffron-light);
  border-color: var(--saffron);
}

.btn-whatsapp {
  background: linear-gradient(135deg, #25D366, #128C7E);
  color: #FFF;
  padding: 13px 24px;
  border-radius: 40px;
  font-weight: 700;
  font-size: 0.96rem;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  border: none;
  cursor: pointer;
  box-shadow: 0 6px 18px rgba(37, 211, 102, 0.3);
  transition: var(--transition);
}

.btn-whatsapp:hover {
  background: linear-gradient(135deg, #22C35E, #0F766A);
  color: #FFF;
  transform: translateY(-2px);
}

/* --- STATS & TRUST BADGES --- */
.hero-trust-row {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(145px, 1fr));
  gap: 10px;
  border-top: 1px solid var(--border-subtle);
  padding-top: 16px;
}

.trust-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.84rem;
  font-weight: 700;
  color: var(--text-dark);
}

.trust-icon {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: var(--gold-light);
  color: var(--primary-maroon);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.85rem;
  flex-shrink: 0;
}

/* --- HERO CARD (PANDIT CARD) --- */
.hero-card {
  background: #FFF;
  border-radius: var(--radius-lg);
  padding: 18px;
  border: 1px solid var(--border-gold);
  box-shadow: var(--shadow-md);
  position: relative;
}

@media (min-width: 768px) {
  .hero-card {
    padding: 24px;
  }
}

.hero-card-img-wrap {
  position: relative;
  border-radius: var(--radius-md);
  overflow: hidden;
  margin-bottom: 16px;
  aspect-ratio: 1 / 1;
  background: var(--bg-warm);
}

.hero-card-img-wrap img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: top center;
}

.hero-card-badge {
  position: absolute;
  bottom: 12px;
  left: 12px;
  background: rgba(107, 26, 10, 0.9);
  color: #FFF;
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 700;
  backdrop-filter: blur(4px);
}

.hero-card-name {
  font-size: 1.25rem;
  margin-bottom: 6px;
}

.hero-card-desc {
  font-size: 0.9rem;
  color: var(--text-muted);
  margin-bottom: 14px;
}

.hero-card-features {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  margin-bottom: 16px;
}

.feature-pill {
  background: var(--bg-warm);
  padding: 8px 12px;
  border-radius: var(--radius-sm);
  font-size: 0.82rem;
  font-weight: 600;
  color: var(--primary-maroon);
  display: inline-flex;
  align-items: center;
  gap: 6px;
  border: 1px solid rgba(223, 202, 155, 0.5);
}

.feature-pill:hover {
  background: var(--saffron-light);
  border-color: var(--saffron);
}

/* --- SECTION SYSTEM --- */
.section {
  padding: 42px 0;
}

@media (min-width: 768px) {
  .section {
    padding: 60px 0;
  }
}

.section-alt {
  background-color: var(--bg-warm);
}

.section-header {
  text-align: center;
  max-width: 800px;
  margin: 0 auto 32px;
}

@media (min-width: 768px) {
  .section-header {
    margin-bottom: 44px;
  }
}

.section-kicker {
  color: var(--saffron);
  font-weight: 700;
  font-size: 0.82rem;
  text-transform: uppercase;
  letter-spacing: 1px;
  margin-bottom: 6px;
  display: block;
}

.section-title {
  font-size: clamp(1.55rem, 4vw, 2.3rem);
  margin-bottom: 12px;
}

.section-divider {
  width: 68px;
  height: 3px;
  background: linear-gradient(90deg, var(--saffron), var(--gold));
  margin: 0 auto 14px;
  border-radius: 2px;
}

.section-subtitle {
  font-size: 0.98rem;
  color: var(--text-muted);
}

/* --- GRID CARDS (PUJA / DOSH / TEMPLE) --- */
.cards-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 20px;
}

@media (min-width: 600px) {
  .cards-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 24px;
  }
}

@media (min-width: 992px) {
  .cards-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}

.puja-card {
  background: var(--bg-card);
  border-radius: var(--radius-md);
  border: 1px solid var(--border-subtle);
  overflow: hidden;
  box-shadow: var(--shadow-sm);
  transition: var(--transition);
  display: flex;
  flex-direction: column;
}

.puja-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-md);
  border-color: var(--border-gold);
}

.puja-card-img-wrap {
  position: relative;
  aspect-ratio: 16 / 10;
  overflow: hidden;
  background: var(--bg-warm);
  display: block;
  cursor: pointer;
}

.puja-card-img-wrap img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s ease;
}

.puja-card:hover .puja-card-img-wrap img,
.puja-card-img-wrap:hover img {
  transform: scale(1.05);
}

.puja-card-tag {
  position: absolute;
  top: 10px;
  right: 10px;
  background: rgba(107, 26, 10, 0.92);
  color: #FFF;
  font-size: 0.72rem;
  font-weight: 700;
  padding: 4px 10px;
  border-radius: 20px;
  backdrop-filter: blur(4px);
}

.puja-card-body {
  padding: 18px;
  display: flex;
  flex-direction: column;
  flex-grow: 1;
}

@media (min-width: 768px) {
  .puja-card-body {
    padding: 22px;
  }
}

.puja-card-title {
  font-size: 1.18rem;
  margin-bottom: 8px;
  line-height: 1.35;
}

.puja-card-title a:hover {
  color: var(--saffron);
}

.puja-card-desc {
  font-size: 0.9rem;
  color: var(--text-muted);
  line-height: 1.6;
  margin-bottom: 16px;
  flex-grow: 1;
}

.puja-card-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-top: 1px solid var(--border-subtle);
  padding-top: 12px;
  font-size: 0.85rem;
  color: var(--text-muted);
}

.puja-card-btn {
  color: var(--primary-maroon);
  font-weight: 700;
  font-size: 0.9rem;
  display: inline-flex;
  align-items: center;
  gap: 4px;
}

.puja-card-btn:hover {
  color: var(--saffron);
  transform: translateX(3px);
}

/* --- PUJA PACKAGES & COST COMPARISON --- */
.packages-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 18px;
  margin: 22px 0;
}

@media (min-width: 768px) {
  .packages-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}

.package-card {
  background: #FFF;
  border: 1px solid var(--border-gold);
  border-radius: var(--radius-md);
  padding: 22px;
  box-shadow: var(--shadow-sm);
  display: flex;
  flex-direction: column;
  position: relative;
}

.package-card.popular {
  border: 2px solid var(--saffron);
  box-shadow: var(--shadow-md);
  background: linear-gradient(180deg, #FFF8EE 0%, #FFFFFF 35%);
}

.package-badge {
  display: inline-block;
  background: var(--saffron);
  color: #FFF;
  font-size: 0.72rem;
  font-weight: 700;
  padding: 3px 10px;
  border-radius: 20px;
  margin-bottom: 10px;
  width: fit-content;
}

.package-price {
  font-size: 1.6rem;
  font-weight: 800;
  color: var(--primary-maroon);
  font-family: var(--font-serif);
  margin: 6px 0 12px;
}

.package-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
  font-size: 0.88rem;
  color: var(--text-dark);
  margin-bottom: 18px;
  flex-grow: 1;
}

/* --- MUHURAT TABLE (MOBILE RESPONSIVE) --- */
.table-scroll {
  overflow-x: auto;
  margin: 18px 0;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-gold);
}

.muhurat-table {
  width: 100%;
  border-collapse: collapse;
  min-width: 480px;
  font-size: 0.9rem;
}

.muhurat-table th {
  background: var(--primary-maroon);
  color: #FFF;
  text-align: left;
  padding: 12px 14px;
  font-weight: 700;
}

.muhurat-table td {
  padding: 11px 14px;
  border-bottom: 1px solid var(--border-subtle);
  color: var(--text-dark);
}

.muhurat-table tr:nth-child(even) td {
  background: var(--bg-warm);
}

/* --- MANTRAS & SHLOKA BOX --- */
.mantra-box {
  background: linear-gradient(135deg, #FFF6EB 0%, #FFFDF9 100%);
  border: 2px dashed var(--gold-border);
  border-radius: var(--radius-md);
  padding: 20px;
  margin: 24px 0;
  text-align: center;
  box-shadow: inset 0 2px 8px rgba(200, 150, 10, 0.05);
}

.mantra-title {
  font-size: 0.9rem;
  font-weight: 700;
  color: var(--saffron);
  text-transform: uppercase;
  letter-spacing: 1px;
  margin-bottom: 8px;
}

.mantra-text {
  font-family: var(--font-devanagari);
  font-size: clamp(1.1rem, 3vw, 1.35rem);
  color: var(--primary-maroon);
  line-height: 1.6;
  font-weight: 600;
  margin-bottom: 8px;
}

.mantra-meaning {
  font-size: 0.88rem;
  color: var(--text-muted);
  font-style: italic;
}

/* --- CONTENT BLOCKS & DETAILS --- */
.content-section {
  background: #FFF;
  border-radius: var(--radius-md);
  border: 1px solid var(--border-subtle);
  padding: 22px 18px;
  margin-bottom: 24px;
  box-shadow: var(--shadow-sm);
}

@media (min-width: 768px) {
  .content-section {
    padding: 32px;
    margin-bottom: 32px;
  }
}

.content-section h2 {
  font-size: clamp(1.3rem, 3.5vw, 1.6rem);
  margin-bottom: 14px;
  padding-bottom: 8px;
  border-bottom: 2px solid var(--saffron-light);
}

.content-section h3 {
  font-size: 1.2rem;
  margin: 20px 0 10px;
}

.check-list {
  display: grid;
  grid-template-columns: 1fr;
  gap: 10px;
  margin: 16px 0;
}

@media (min-width: 768px) {
  .check-list {
    grid-template-columns: 1fr 1fr;
  }
}

.check-item {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  font-size: 0.94rem;
}

.check-icon {
  color: var(--saffron);
  font-weight: 900;
  margin-top: 2px;
}

/* --- STEPS / VIDHI TIMELINE --- */
.vidhi-timeline {
  display: flex;
  flex-direction: column;
  gap: 14px;
  margin: 20px 0;
}

.vidhi-step {
  display: flex;
  gap: 14px;
  background: var(--bg-warm);
  border-radius: var(--radius-sm);
  padding: 16px;
  border-left: 4px solid var(--saffron);
}

.step-num {
  width: 34px;
  height: 34px;
  border-radius: 50%;
  background: var(--primary-maroon);
  color: #FFF;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 0.9rem;
  flex-shrink: 0;
}

.step-content h4 {
  font-size: 1.05rem;
  margin-bottom: 4px;
}

.step-content p {
  margin: 0;
  font-size: 0.92rem;
}

/* --- FAQ ACCORDION --- */
.faq-wrap {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.faq-item {
  background: #FFF;
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-sm);
  overflow: hidden;
  transition: var(--transition);
}

.faq-item.active {
  border-color: var(--border-gold);
  box-shadow: var(--shadow-sm);
}

.faq-question {
  padding: 16px 18px;
  font-size: 1rem;
  font-weight: 700;
  color: var(--primary-maroon);
  cursor: pointer;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  user-select: none;
}

.faq-icon {
  font-size: 1rem;
  transition: transform 0.3s ease;
  color: var(--saffron);
  flex-shrink: 0;
}

.faq-item.active .faq-icon {
  transform: rotate(180deg);
}

.faq-answer {
  max-height: 0;
  overflow: hidden;
  transition: max-height 0.35s ease, padding 0.35s ease;
  padding: 0 18px;
  background: var(--bg-warm);
  color: var(--text-dark);
  font-size: 0.94rem;
  line-height: 1.7;
}

.faq-item.active .faq-answer {
  max-height: 600px;
  padding: 16px 18px;
}

/* --- PAYMENT & ADVANCE BOOKING BOX --- */
.booking-box {
  background: linear-gradient(135deg, #FFF9F2 0%, #FFFDF9 100%);
  border: 2px solid var(--border-gold);
  border-radius: var(--radius-lg);
  padding: 24px 18px;
  text-align: center;
  box-shadow: var(--shadow-md);
  margin: 28px 0;
}

@media (min-width: 768px) {
  .booking-box {
    padding: 32px;
  }
}

.booking-box-badge {
  display: inline-block;
  background: var(--primary-maroon);
  color: #FFF;
  padding: 6px 18px;
  border-radius: 30px;
  font-size: 0.82rem;
  font-weight: 700;
  margin-bottom: 14px;
}

.booking-box-title {
  font-size: clamp(1.35rem, 3.5vw, 1.8rem);
  margin-bottom: 10px;
}

.booking-qr-wrap {
  width: 200px;
  height: 200px;
  margin: 18px auto;
  padding: 10px;
  background: #FFF;
  border: 1px solid var(--border-gold);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-sm);
}

.booking-qr-wrap img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}

.booking-upi-text {
  font-size: 1.08rem;
  font-weight: 700;
  color: var(--primary-maroon);
  margin: 10px 0 8px;
}

.booking-step-guide {
  font-size: 0.9rem;
  color: var(--text-muted);
  max-width: 500px;
  margin: 0 auto 18px;
}

/* --- FOOTER --- */
.footer {
  background: #230803;
  color: #E2D2C6;
  padding: 48px 0 24px;
  border-top: 4px solid var(--saffron);
}

.footer-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 32px;
  margin-bottom: 36px;
}

@media (min-width: 768px) {
  .footer-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (min-width: 992px) {
  .footer-grid {
    grid-template-columns: 1.4fr 1fr 1fr 1fr;
  }
}

.footer-col h4 {
  color: #FFF;
  font-size: 1.12rem;
  margin-bottom: 16px;
  position: relative;
  padding-bottom: 8px;
}

.footer-col h4::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 36px;
  height: 2px;
  background: var(--saffron);
}

.footer-links {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.footer-links a {
  color: #D2BFB1;
  font-size: 0.9rem;
}

.footer-links a:hover {
  color: var(--gold-border);
  padding-left: 4px;
}

.footer-bottom {
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  padding-top: 20px;
  text-align: center;
  font-size: 0.84rem;
  color: #A99385;
}

.footer-bottom a {
  color: var(--gold-border);
}

/* --- ATTRACTIVE STICKY MOBILE BOTTOM PILL DOCK --- */
.mobile-bottom-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 10px 12px calc(10px + env(safe-area-inset-bottom, 0px));
  background: rgba(253, 251, 247, 0.94);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border-top: 1px solid rgba(200, 150, 10, 0.35);
  box-shadow: 0 -6px 24px rgba(74, 14, 4, 0.14);
  display: flex;
  gap: 10px;
  z-index: 1500;
}

@media (min-width: 992px) {
  .mobile-bottom-bar {
    display: none;
  }
}

.mobile-bottom-bar a {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 11px 12px;
  border-radius: 50px;
  font-size: 0.9rem;
  font-weight: 700;
  letter-spacing: 0.2px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.14);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.mobile-bottom-bar a:active {
  transform: scale(0.97);
}

.bar-call {
  background: linear-gradient(135deg, #8B220E 0%, #521105 100%);
  color: #FFFDF9;
  border: 1px solid rgba(232, 200, 122, 0.45);
}

.bar-whatsapp {
  background: linear-gradient(135deg, #25D366 0%, #128C7E 100%);
  color: #FFFFFF;
  box-shadow: 0 4px 14px rgba(37, 211, 102, 0.38);
}

.bar-icon-svg {
  width: 18px;
  height: 18px;
  fill: currentColor;
  flex-shrink: 0;
}

/* --- REVIEWS / TESTIMONIALS --- */
.reviews-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 18px;
}

@media (min-width: 768px) {
  .reviews-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (min-width: 992px) {
  .reviews-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}

.review-card {
  background: #FFF;
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 20px;
  box-shadow: var(--shadow-sm);
}

.review-stars {
  color: #F4B400;
  font-size: 1.05rem;
  margin-bottom: 8px;
}

.review-text {
  font-size: 0.94rem;
  font-style: italic;
  margin-bottom: 12px;
}

.review-author {
  font-weight: 700;
  color: var(--primary-maroon);
  font-size: 0.9rem;
}

.review-city {
  font-size: 0.8rem;
  color: var(--text-muted);
}

/* --- GALLERY & CERTIFICATE MEDIA GRIDS --- */
.media-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 16px;
  margin-top: 18px;
}

.media-card {
  display: block;
  background: #FFF;
  padding: 10px;
  border-radius: var(--radius-md);
  border: 1px solid var(--border-gold);
  box-shadow: var(--shadow-sm);
  transition: var(--transition);
  overflow: hidden;
}

.media-card:hover {
  transform: translateY(-3px);
  box-shadow: var(--shadow-md);
}

.media-card img {
  width: 100%;
  aspect-ratio: 4 / 3;
  object-fit: cover;
  border-radius: var(--radius-sm);
}

/* --- QUICK BOOKING FORM --- */
.booking-form-card {
  background: #FFF;
  border: 1px solid var(--border-gold);
  border-radius: var(--radius-lg);
  padding: 22px 18px;
  box-shadow: var(--shadow-md);
  margin: 24px 0;
}

@media (min-width: 768px) {
  .booking-form-card {
    padding: 28px;
  }
}

.form-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 14px;
  margin-top: 16px;
}

@media (min-width: 768px) {
  .form-grid {
    grid-template-columns: 1fr 1fr;
  }
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 6px;
  text-align: left;
}

.form-group.full-width {
  grid-column: 1 / -1;
}

.form-group label {
  font-size: 0.9rem;
  font-weight: 700;
  color: var(--primary-maroon);
}

.form-input {
  width: 100%;
  padding: 12px 14px;
  border: 1px solid var(--border-gold);
  border-radius: var(--radius-sm);
  font-family: var(--font-sans);
  font-size: 0.95rem;
  color: var(--text-dark);
  background: var(--bg-primary);
  outline: none;
  transition: var(--transition);
}

.form-input:focus {
  border-color: var(--saffron);
  box-shadow: 0 0 0 3px var(--saffron-glow);
  background: #FFF;
}
"""
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(css_content)
    print(f"Created {out_path}")

def create_js(out_path):
    js_content = """// ==========================================================================
// PANDIT JI UJJAIN — CLIENT SCRIPT
// Mobile Navigation, Reliable Hindi/English Toggle, WhatsApp Routing & FAQs
// ==========================================================================

// Define Google Translate initializer globally BEFORE loading element.js
window.googleTranslateElementInit = function () {
  if (window.google && window.google.translate && window.google.translate.TranslateElement) {
    new window.google.translate.TranslateElement({
      pageLanguage: 'en',
      includedLanguages: 'en,hi',
      autoDisplay: false
    }, 'google_translate_element');
  }
};

function getCurrentLanguage() {
  const match = document.cookie.match(/(?:^|;\\s*)googtrans=([^;]+)/);
  if (match && match[1].includes('/hi')) return 'hi';
  try {
    if (localStorage.getItem('pandit_lang') === 'hi') return 'hi';
  } catch (e) {}
  return 'en';
}

function updateTranslateBtnUI(lang) {
  const btn = document.getElementById('translateBtn');
  if (!btn) return;
  if (lang === 'hi') {
    btn.innerHTML = '🇬🇧 English';
    btn.setAttribute('aria-pressed', 'true');
  } else {
    btn.innerHTML = '🇮🇳 हिंदी';
    btn.setAttribute('aria-pressed', 'false');
  }
}

function setTranslateCookies(val) {
  document.cookie = 'googtrans=' + val + '; path=/';
  if (location.hostname) {
    document.cookie = 'googtrans=' + val + '; path=/; domain=' + location.hostname;
    document.cookie = 'googtrans=' + val + '; path=/; domain=.' + location.hostname;
  }
}

function clearTranslateCookies() {
  const past = 'Thu, 01 Jan 1970 00:00:00 UTC';
  document.cookie = 'googtrans=; expires=' + past + '; path=/';
  if (location.hostname) {
    document.cookie = 'googtrans=; expires=' + past + '; path=/; domain=' + location.hostname;
    document.cookie = 'googtrans=; expires=' + past + '; path=/; domain=.' + location.hostname;
  }
}

function triggerGoogleCombo(targetLang) {
  const combo = document.querySelector('.goog-te-combo');
  if (combo) {
    combo.value = targetLang;
    combo.dispatchEvent(new Event('change'));
    return true;
  }
  return false;
}

function toggleLanguage() {
  const current = getCurrentLanguage();
  const targetLang = current === 'hi' ? 'en' : 'hi';

  try {
    localStorage.setItem('pandit_lang', targetLang);
  } catch (e) {}

  if (targetLang === 'hi') {
    setTranslateCookies('/en/hi');
    updateTranslateBtnUI('hi');
    if (!triggerGoogleCombo('hi')) {
      location.reload();
    }
  } else {
    clearTranslateCookies();
    setTranslateCookies('/en/en');
    updateTranslateBtnUI('en');
    if (!triggerGoogleCombo('en')) {
      location.reload();
    } else {
      setTimeout(function () {
        if (document.documentElement.classList.contains('translated-ltr')) {
          location.reload();
        }
      }, 300);
    }
  }
}

document.addEventListener('DOMContentLoaded', function () {
  // --- SYNC TRANSLATE UI & LOAD GOOGLE TRANSLATE SCRIPT SAFELY ---
  const savedLang = getCurrentLanguage();
  if (savedLang === 'hi' && !document.cookie.includes('googtrans=/en/hi')) {
    setTranslateCookies('/en/hi');
  }
  updateTranslateBtnUI(savedLang);

  // Dynamically load Google Translate after googleTranslateElementInit is guaranteed defined
  if (!document.getElementById('google-translate-sdk')) {
    const gtScript = document.createElement('script');
    gtScript.id = 'google-translate-sdk';
    gtScript.src = 'https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit';
    gtScript.async = true;
    document.body.appendChild(gtScript);
  }

  // --- MOBILE DRAWER TOGGLE ---
  const mobileMenuBtn = document.getElementById('mobileMenuBtn');
  const mobileDrawer = document.getElementById('mobileDrawer');
  const drawerCloseBtn = document.getElementById('drawerCloseBtn');
  const drawerOverlay = document.getElementById('drawerOverlay');

  function openDrawer() {
    if (mobileDrawer) mobileDrawer.classList.add('open');
    if (drawerOverlay) drawerOverlay.classList.add('open');
    document.body.style.overflow = 'hidden';
  }

  function closeDrawer() {
    if (mobileDrawer) mobileDrawer.classList.remove('open');
    if (drawerOverlay) drawerOverlay.classList.remove('open');
    document.body.style.overflow = '';
  }

  if (mobileMenuBtn) mobileMenuBtn.addEventListener('click', openDrawer);
  if (drawerCloseBtn) drawerCloseBtn.addEventListener('click', closeDrawer);
  if (drawerOverlay) drawerOverlay.addEventListener('click', closeDrawer);

  // --- FAQ ACCORDION ---
  const faqItems = document.querySelectorAll('.faq-item');
  faqItems.forEach(function (item) {
    const question = item.querySelector('.faq-question');
    if (question) {
      question.addEventListener('click', function () {
        const isActive = item.classList.contains('active');
        faqItems.forEach(function (other) { other.classList.remove('active'); });
        if (!isActive) {
          item.classList.add('active');
        }
      });
    }
  });

  if (faqItems.length > 0) {
    faqItems[0].classList.add('active');
  }
});

// --- WHATSAPP FAST BOOKING FORM HANDLER ---
function submitPujaBooking(defaultPujaName) {
  const nameInput = document.getElementById('bookingName');
  const phoneInput = document.getElementById('bookingPhone');
  const dateInput = document.getElementById('bookingDate');
  const pujaSelect = document.getElementById('bookingPuja');
  const notesInput = document.getElementById('bookingNotes');

  const name = nameInput ? nameInput.value.trim() : '';
  const phone = phoneInput ? phoneInput.value.trim() : '';
  const date = dateInput ? dateInput.value.trim() : '';
  const puja = pujaSelect ? pujaSelect.value : (defaultPujaName || 'Vedic Puja');
  const notes = notesInput ? notesInput.value.trim() : '';

  if (!name) {
    alert('कृपया अपना नाम दर्ज करें / Please enter your name.');
    if (nameInput) nameInput.focus();
    return;
  }

  if (!phone) {
    alert('कृपया अपना फ़ोन नंबर दर्ज करें / Please enter your phone number.');
    if (phoneInput) phoneInput.focus();
    return;
  }

  const message = `🕉️ *New Vedic Puja Booking Request*\\n\\n` +
    `👤 *Name:* ${name}\\n` +
    `📞 *Phone:* ${phone}\\n` +
    `🪔 *Puja Service:* ${puja}\\n` +
    `📅 *Preferred Date:* ${date || 'Earliest Auspicious Muhurat'}\\n` +
    `📝 *Kundali / Notes:* ${notes || 'None'}\\n\\n` +
    `_Sent from Pandit Ji Ujjain (Pandit Rahul Sharma) Portal_`;

  const url = `https://wa.me/919752041540?text=${encodeURIComponent(message)}`;
  window.open(url, '_blank');
}
"""
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(js_content)
    print(f"Created {out_path}")

if __name__ == '__main__':
    create_css('style.css')
    create_js('script.js')
