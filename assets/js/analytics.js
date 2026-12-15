/* Brandon Jinwoo Choi — GA4 engagement events (G-E63YYV4H4Y)
   No personal data is sent: only page, placement and item identifiers. */
(function () {
  'use strict';
  if (typeof window.gtag !== 'function') return;

  function send(name, params) {
    try { window.gtag('event', name, params || {}); } catch (e) {}
  }
  function placement(el) {
    var sec = el.closest('section[id]');
    return (sec && sec.id) || 'page';
  }
  function track(fn) {
    document.addEventListener('click', function (e) {
      var el = e.target.closest('a,button,summary');
      if (el) fn(el);
    }, true);
  }

  /* clicks */
  track(function (el) {
    var href = el.getAttribute('href') || '';

    /* representative videos */
    if (el.matches('.watch__video, .vid, [data-ga="video_play"]')) {
      send('video_play', {
        video_id: el.dataset.gaVideo || href.replace(/^.*(?:v=|youtu\.be\/)/, '').slice(0, 11),
        placement: placement(el),
        language: document.documentElement.lang
      });
      return;
    }

    /* EPK tabs and downloads */
    if (el.classList.contains('tab')) {
      send('epk_view', { item: (el.textContent || '').trim().slice(0, 40), placement: 'epk' });
      return;
    }
    if (el.hasAttribute('download') || /EPK.*\.pdf/i.test(href)) {
      send('epk_download', { item: href.split('/').pop(), placement: placement(el) });
      return;
    }

    /* language switch */
    if (el.matches('[data-lang-btn]')) {
      send('language_switch', { language: el.dataset.langBtn });
      return;
    }

    /* booking enquiry */
    if (el.dataset.ga === 'corporate_email' || /^mailto:/.test(href)) {
      send('booking_email_click', { placement: placement(el) });
      return;
    }
    if (href === '#contact' || /#contact$/.test(href)) {
      send('booking_cta_click', {
        placement: placement(el),
        program: el.dataset.program || ''
      });
    }
  });

  /* enquiry form submit (programme label only — no name, e-mail or message) */
  var form = document.getElementById('book-form');
  if (form) {
    form.addEventListener('submit', function () {
      var sel = document.getElementById('f-program');
      var opt = sel && sel.selectedOptions && sel.selectedOptions[0];
      send('booking_form_submit', { program: opt ? opt.value : '' });
    });
  }
})();
