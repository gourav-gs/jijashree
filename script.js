// ==========================================================================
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

  const message = `🕉️ *New Vedic Puja Booking Request*\n\n` +
    `👤 *Name:* ${name}\n` +
    `📞 *Phone:* ${phone}\n` +
    `🪔 *Puja Service:* ${puja}\n` +
    `📅 *Preferred Date:* ${date || 'Earliest Auspicious Muhurat'}\n` +
    `📝 *Kundali / Notes:* ${notes || 'None'}\n\n` +
    `_Sent from Pandit Rahul Sharma Vedic Puja Ujjain Portal_`;

  const url = `https://wa.me/919752041540?text=${encodeURIComponent(message)}`;
  window.open(url, '_blank');
}
