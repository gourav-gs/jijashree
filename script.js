// ==========================================================================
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
  const match = document.cookie.match(/(?:^|;\s*)googtrans=([^;]+)/);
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

  const message = `🕉️ *New Vedic Puja Booking Request*\n\n` +
    `👤 *Name:* ${name}\n` +
    `📞 *Phone:* ${phone}\n` +
    `🪔 *Puja Service:* ${puja}\n` +
    `📅 *Preferred Date:* ${date || 'Earliest Auspicious Muhurat'}\n` +
    `📝 *Kundali / Notes:* ${notes || 'None'}\n\n` +
    `_Sent from Pandit Ji Ujjain (Pandit Rahul Sharma) Portal_`;

  const url = `https://wa.me/919752041540?text=${encodeURIComponent(message)}`;
  window.open(url, '_blank');
}
