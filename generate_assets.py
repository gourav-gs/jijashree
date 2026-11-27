# generate_assets.py
import os

def create_css(out_path):
    css_content = """/* ==========================================================================
   VEDIC PUJA UJJAIN - MASTER PORTAL STYLESHEET
   Calm, Divine, Sacred Luxury Vedic Theme (Mobile-First Architecture)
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
  line-height: 1.7;
  overflow-x: hidden;
  padding-bottom: 72px; /* For mobile sticky bottom bar */
}

@media (min-width: 992px) {
  body {
    padding-bottom: 0;
  }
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
  line-height: 1.3;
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
  font-size: 1.15rem;
  line-height: 1.8;
  color: var(--text-dark);
}

/* --- CONTAINER & GRID --- */
.container {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.container-narrow {
  max-width: 900px;
}

/* --- TOP ANNOUNCEMENT / HEADER --- */
.top-bar {
  background: linear-gradient(90deg, var(--maroon-dark), var(--primary-maroon));
  color: #FFF2E5;
  font-size: 0.85rem;
  padding: 8px 0;
  border-bottom: 1px solid rgba(200, 150, 10, 0.3);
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

/* --- MAIN NAVBAR --- */
.navbar {
  position: sticky;
  top: 0;
  background: rgba(253, 251, 247, 0.95);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  z-index: 1000;
  border-bottom: 1px solid var(--border-subtle);
  transition: var(--transition);
  box-shadow: 0 2px 12px rgba(107, 26, 10, 0.04);
}

.navbar .container {
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 76px;
}

.navbar-brand {
  display: flex;
  align-items: center;
  gap: 12px;
}

.navbar-logo {
  height: 52px;
  width: auto;
  border-radius: 50%;
  box-shadow: var(--shadow-sm);
  background: #FFF;
}

.brand-text-wrap {
  display: flex;
  flex-direction: column;
}

.brand-title {
  font-size: 1.15rem;
  font-weight: 700;
  color: var(--primary-maroon);
  line-height: 1.1;
  font-family: var(--font-serif);
}

.brand-subtitle {
  font-size: 0.75rem;
  color: var(--saffron);
  font-weight: 600;
  letter-spacing: 0.5px;
  text-transform: uppercase;
}

.nav-menu {
  display: none;
  align-items: center;
  gap: 24px;
}

@media (min-width: 992px) {
  .nav-menu {
    display: flex;
  }
}

.nav-link {
  font-size: 0.95rem;
  font-weight: 600;
  color: var(--text-dark);
  padding: 8px 4px;
  position: relative;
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
  gap: 12px;
}

.btn-translate {
  background: var(--saffron-light);
  color: var(--maroon-dark);
  border: 1px solid var(--border-gold);
  border-radius: 30px;
  padding: 6px 14px;
  font-size: 0.85rem;
  font-weight: 700;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  transition: var(--transition);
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
  background: none;
  border: none;
  font-size: 1.6rem;
  color: var(--primary-maroon);
  cursor: pointer;
  display: flex;
  align-items: center;
  padding: 6px;
}

@media (min-width: 992px) {
  .mobile-menu-btn {
    display: none;
  }
}

/* --- MOBILE DRAWER --- */
.mobile-drawer {
  position: fixed;
  top: 0;
  right: -100%;
  width: 82%;
  max-width: 340px;
  height: 100vh;
  background: #FFFDF9;
  z-index: 2000;
  box-shadow: -4px 0 24px rgba(107, 26, 10, 0.2);
  transition: right 0.35s cubic-bezier(0.16, 1, 0.3, 1);
  padding: 24px;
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
  margin-bottom: 24px;
  padding-bottom: 16px;
  border-bottom: 1px solid var(--border-subtle);
}

.mobile-drawer-close {
  background: none;
  border: none;
  font-size: 1.8rem;
  color: var(--primary-maroon);
  cursor: pointer;
}

.mobile-nav-links {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.mobile-nav-links a {
  font-size: 1.05rem;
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
  padding: 12px 0;
  border-bottom: 1px solid var(--border-subtle);
  font-size: 0.85rem;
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

/* --- HERO SECTION --- */
.hero {
  position: relative;
  background: linear-gradient(180deg, #FFF6EB 0%, #FDFBF7 100%);
  padding: 44px 0 54px;
  overflow: hidden;
  border-bottom: 1px solid var(--border-subtle);
}

.hero::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 6px;
  background: linear-gradient(90deg, var(--maroon-dark), var(--saffron), var(--gold), var(--primary-maroon));
}

.hero-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 36px;
  align-items: center;
}

@media (min-width: 992px) {
  .hero-grid {
    grid-template-columns: 1.25fr 0.95fr;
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
  padding: 6px 16px;
  font-size: 0.85rem;
  font-weight: 700;
  margin-bottom: 18px;
  box-shadow: var(--shadow-sm);
}

.hero-title {
  font-size: clamp(1.85rem, 4vw, 2.75rem);
  color: var(--primary-maroon);
  margin-bottom: 16px;
  line-height: 1.25;
}

.hero-subtitle {
  font-size: 1.15rem;
  color: var(--saffron);
  font-weight: 700;
  margin-bottom: 16px;
  font-family: var(--font-devanagari);
}

.hero-desc {
  font-size: 1.05rem;
  color: var(--text-muted);
  line-height: 1.8;
  margin-bottom: 28px;
}

.hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
  margin-bottom: 24px;
}

.btn-primary {
  background: linear-gradient(135deg, var(--saffron), var(--primary-maroon));
  color: #FFF;
  padding: 14px 28px;
  border-radius: 40px;
  font-weight: 700;
  font-size: 1rem;
  display: inline-flex;
  align-items: center;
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
  padding: 14px 26px;
  border-radius: 40px;
  font-weight: 700;
  font-size: 1rem;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  box-shadow: var(--shadow-sm);
  transition: var(--transition);
}

.btn-secondary:hover {
  background: var(--saffron-light);
  border-color: var(--saffron);
}

.btn-whatsapp {
  background: #25D366;
  color: #FFF;
  padding: 14px 28px;
  border-radius: 40px;
  font-weight: 700;
  font-size: 1rem;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  box-shadow: 0 6px 18px rgba(37, 211, 102, 0.3);
}

.btn-whatsapp:hover {
  background: #1EBE5D;
  color: #FFF;
  transform: translateY(-2px);
}

/* --- STATS & TRUST BADGES --- */
.hero-trust-row {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  border-top: 1px solid var(--border-subtle);
  padding-top: 20px;
}

.trust-item {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 0.9rem;
  font-weight: 600;
  color: var(--text-dark);
}

.trust-icon {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: var(--gold-light);
  color: var(--primary-maroon);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1rem;
}

/* --- HERO CARD (PANDIT CARD) --- */
.hero-card {
  background: #FFF;
  border-radius: var(--radius-lg);
  padding: 24px;
  border: 1px solid var(--border-gold);
  box-shadow: var(--shadow-md);
  position: relative;
}

.hero-card-img-wrap {
  position: relative;
  border-radius: var(--radius-md);
  overflow: hidden;
  margin-bottom: 20px;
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
  font-size: 1.35rem;
  margin-bottom: 6px;
}

.hero-card-desc {
  font-size: 0.9rem;
  color: var(--text-muted);
  margin-bottom: 16px;
}

.hero-card-features {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
  margin-bottom: 18px;
}

.feature-pill {
  background: var(--bg-warm);
  padding: 8px 12px;
  border-radius: var(--radius-sm);
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--primary-maroon);
  display: flex;
  align-items: center;
  gap: 6px;
}

/* --- SECTION SYSTEM --- */
.section {
  padding: 60px 0;
}

.section-alt {
  background-color: var(--bg-warm);
}

.section-header {
  text-align: center;
  max-width: 800px;
  margin: 0 auto 48px;
}

.section-kicker {
  color: var(--saffron);
  font-weight: 700;
  font-size: 0.9rem;
  text-transform: uppercase;
  letter-spacing: 1px;
  margin-bottom: 8px;
  display: block;
}

.section-title {
  font-size: clamp(1.8rem, 3.5vw, 2.4rem);
  margin-bottom: 14px;
}

.section-divider {
  width: 72px;
  height: 3px;
  background: linear-gradient(90deg, var(--saffron), var(--gold));
  margin: 0 auto 16px;
  border-radius: 2px;
}

.section-subtitle {
  font-size: 1.05rem;
  color: var(--text-muted);
}

/* --- GRID CARDS (PUJA / DOSH / TEMPLE) --- */
.cards-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 24px;
}

@media (min-width: 600px) {
  .cards-grid {
    grid-template-columns: repeat(2, 1fr);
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
  top: 12px;
  right: 12px;
  background: var(--primary-maroon);
  color: #FFF;
  font-size: 0.75rem;
  font-weight: 700;
  padding: 4px 10px;
  border-radius: 20px;
}

.puja-card-body {
  padding: 22px;
  display: flex;
  flex-direction: column;
  flex-grow: 1;
}

.puja-card-title {
  font-size: 1.25rem;
  margin-bottom: 10px;
  line-height: 1.35;
}

.puja-card-title a:hover {
  color: var(--saffron);
}

.puja-card-desc {
  font-size: 0.9rem;
  color: var(--text-muted);
  line-height: 1.6;
  margin-bottom: 20px;
  flex-grow: 1;
}

.puja-card-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-top: 1px solid var(--border-subtle);
  padding-top: 14px;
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

/* --- MANTRAS & SHLOKA BOX --- */
.mantra-box {
  background: linear-gradient(135deg, #FFF6EB 0%, #FFFDF9 100%);
  border: 2px dashed var(--gold-border);
  border-radius: var(--radius-md);
  padding: 24px 28px;
  margin: 32px 0;
  text-align: center;
  box-shadow: inset 0 2px 8px rgba(200, 150, 10, 0.05);
}

.mantra-title {
  font-size: 1rem;
  font-weight: 700;
  color: var(--saffron);
  text-transform: uppercase;
  letter-spacing: 1px;
  margin-bottom: 10px;
}

.mantra-text {
  font-family: var(--font-devanagari);
  font-size: 1.35rem;
  color: var(--primary-maroon);
  line-height: 1.6;
  font-weight: 600;
  margin-bottom: 8px;
}

.mantra-meaning {
  font-size: 0.9rem;
  color: var(--text-muted);
  font-style: italic;
}

/* --- CONTENT BLOCKS & DETAILS --- */
.content-section {
  background: #FFF;
  border-radius: var(--radius-md);
  border: 1px solid var(--border-subtle);
  padding: 32px;
  margin-bottom: 32px;
  box-shadow: var(--shadow-sm);
}

.content-section h2 {
  font-size: 1.6rem;
  margin-bottom: 16px;
  padding-bottom: 8px;
  border-bottom: 2px solid var(--saffron-light);
}

.content-section h3 {
  font-size: 1.3rem;
  margin: 24px 0 12px;
}

.check-list {
  display: grid;
  grid-template-columns: 1fr;
  gap: 12px;
  margin: 18px 0;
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
  font-size: 0.95rem;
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
  gap: 20px;
  margin: 28px 0;
}

.vidhi-step {
  display: flex;
  gap: 18px;
  background: var(--bg-warm);
  border-radius: var(--radius-sm);
  padding: 20px;
  border-left: 4px solid var(--saffron);
}

.step-num {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: var(--primary-maroon);
  color: #FFF;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  flex-shrink: 0;
}

.step-content h4 {
  font-size: 1.15rem;
  margin-bottom: 6px;
}

.step-content p {
  margin: 0;
  font-size: 0.95rem;
}

/* --- FAQ ACCORDION --- */
.faq-wrap {
  display: flex;
  flex-direction: column;
  gap: 14px;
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
  padding: 18px 22px;
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--primary-maroon);
  cursor: pointer;
  display: flex;
  justify-content: space-between;
  align-items: center;
  user-select: none;
}

.faq-icon {
  font-size: 1.2rem;
  transition: transform 0.3s ease;
  color: var(--saffron);
}

.faq-item.active .faq-icon {
  transform: rotate(180deg);
}

.faq-answer {
  max-height: 0;
  overflow: hidden;
  transition: max-height 0.35s ease, padding 0.35s ease;
  padding: 0 22px;
  background: var(--bg-warm);
  color: var(--text-dark);
  font-size: 0.95rem;
  line-height: 1.7;
}

.faq-item.active .faq-answer {
  max-height: 600px;
  padding: 18px 22px;
}

/* --- PAYMENT & ADVANCE BOOKING BOX --- */
.booking-box {
  background: linear-gradient(135deg, #FFF9F2 0%, #FFFDF9 100%);
  border: 2px solid var(--border-gold);
  border-radius: var(--radius-lg);
  padding: 32px;
  text-align: center;
  box-shadow: var(--shadow-md);
  margin: 36px 0;
}

.booking-box-badge {
  display: inline-block;
  background: var(--primary-maroon);
  color: #FFF;
  padding: 6px 18px;
  border-radius: 30px;
  font-size: 0.85rem;
  font-weight: 700;
  margin-bottom: 16px;
}

.booking-box-title {
  font-size: 1.8rem;
  margin-bottom: 12px;
}

.booking-qr-wrap {
  width: 220px;
  height: 220px;
  margin: 20px auto;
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
  font-size: 1.1rem;
  font-weight: 700;
  color: var(--primary-maroon);
  margin: 12px 0 8px;
}

.booking-step-guide {
  font-size: 0.9rem;
  color: var(--text-muted);
  max-width: 500px;
  margin: 0 auto 20px;
}

/* --- FOOTER --- */
.footer {
  background: #230803;
  color: #E2D2C6;
  padding: 60px 0 24px;
  border-top: 4px solid var(--saffron);
}

.footer-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 36px;
  margin-bottom: 48px;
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
  font-size: 1.15rem;
  margin-bottom: 20px;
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
  gap: 10px;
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
  padding-top: 24px;
  text-align: center;
  font-size: 0.85rem;
  color: #A99385;
}

.footer-bottom a {
  color: var(--gold-border);
}

/* --- STICKY MOBILE BOTTOM BAR --- */
.mobile-bottom-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  height: 64px;
  background: #FFF;
  border-top: 1px solid var(--border-gold);
  box-shadow: 0 -4px 16px rgba(0, 0, 0, 0.1);
  display: flex;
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
  font-size: 0.95rem;
  font-weight: 700;
  text-align: center;
}

.bar-call {
  background: var(--primary-maroon);
  color: #FFF;
}

.bar-whatsapp {
  background: #25D366;
  color: #FFF;
}

/* --- REVIEWS / TESTIMONIALS --- */
.reviews-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 20px;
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
  padding: 24px;
  box-shadow: var(--shadow-sm);
}

.review-stars {
  color: #F4B400;
  font-size: 1.1rem;
  margin-bottom: 10px;
}

.review-text {
  font-size: 0.95rem;
  font-style: italic;
  margin-bottom: 14px;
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
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 18px;
  margin-top: 20px;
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
  padding: 28px;
  box-shadow: var(--shadow-md);
  margin: 28px 0;
}

.form-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 16px;
  margin-top: 18px;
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
// VEDIC PUJA UJJAIN - CLIENT SCRIPT
// Navigation, WhatsApp Routing, Language Switching & Interactive Accordions
// ==========================================================================

document.addEventListener('DOMContentLoaded', function () {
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
  faqItems.forEach(item => {
    const question = item.querySelector('.faq-question');
    if (question) {
      question.addEventListener('click', () => {
        const isActive = item.classList.contains('active');
        // close all other items in this section
        faqItems.forEach(other => other.classList.remove('active'));
        if (!isActive) {
          item.classList.add('active');
        }
      });
    }
  });

  // Open the first FAQ item by default
  if (faqItems.length > 0) {
    faqItems[0].classList.add('active');
  }

  // --- CHECK HINDI COOKIE ---
  if (document.cookie.includes('googtrans=/en/hi')) {
    const btn = document.getElementById('translateBtn');
    if (btn) btn.innerHTML = '🇬🇧 English';
  }
});

// --- GOOGLE TRANSLATE TOGGLE ---
function googleTranslateElementInit() {
  new google.translate.TranslateElement({
    pageLanguage: 'en',
    includedLanguages: 'hi,en',
    autoDisplay: false
  }, 'google_translate_element');
}

let isHindi = document.cookie.includes('googtrans=/en/hi');

function toggleLanguage() {
  const btn = document.getElementById('translateBtn');
  if (!isHindi) {
    setCookie('googtrans', '/en/hi');
    isHindi = true;
    if (btn) btn.innerHTML = '🇬🇧 English';
  } else {
    setCookie('googtrans', '');
    deleteCookie('googtrans');
    isHindi = false;
    if (btn) btn.innerHTML = '🇮🇳 हिंदी';
  }
  location.reload();
}

function setCookie(name, value) {
  document.cookie = name + '=' + value + '; path=/; domain=' + location.hostname;
}

function deleteCookie(name) {
  document.cookie = name + '=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/; domain=' + location.hostname;
}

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
    `_Sent from Pandit Rahul Sharma Vedic Puja Ujjain Portal_`;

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
