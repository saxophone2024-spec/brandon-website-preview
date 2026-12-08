/* Brandon Jinwoo Choi — Chinese page (zh/) interactions
   Mirrors assets/js/jp.js without the in-page language switch. */
(function () {
  'use strict';
  var doc = document.documentElement;
  var nav = document.getElementById('nav');

  /* 1. nav + active section + floating cta */
  var links = document.querySelectorAll('.nav__link');
  var sections = ['about', 'programs', 'schedule', 'works', 'education', 'press', 'media', 'downloads', 'contact']
    .map(function (id) { return document.getElementById(id); }).filter(Boolean);
  function onScroll() {
    var y = window.scrollY || window.pageYOffset;
    if (nav) nav.classList.toggle('is-solid', y > 12);
    var current = '';
    var mid = y + window.innerHeight * 0.35;
    sections.forEach(function (s) { if (s.offsetTop <= mid) current = s.id; });
    links.forEach(function (l) { l.classList.toggle('is-active', l.dataset.sec === current); });
    var cta = document.getElementById('mobile-cta');
    var contact = document.getElementById('contact');
    if (cta) {
      var show = y > window.innerHeight * 0.55;
      if (contact) { var r = contact.getBoundingClientRect(); if (r.top < window.innerHeight * 0.98) show = false; }
      cta.classList.toggle('is-on', show);
    }
  }
  var ticking = false;
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; requestAnimationFrame(function () { onScroll(); ticking = false; }); }
  }, { passive: true });
  window.addEventListener('resize', onScroll);
  onScroll();

  var formEl = document.getElementById('book-form');
  if (formEl && window.matchMedia('(max-width: 900px)').matches) {
    formEl.addEventListener('focusin', function () {
      var c = document.getElementById('mobile-cta');
      if (c) c.classList.remove('is-on');
    });
  }

  /* 2. mobile menu */
  var burger = document.querySelector('.nav__burger');
  function closeMenu() {
    document.body.classList.remove('menu-open');
    if (burger) { burger.setAttribute('aria-expanded', 'false'); burger.setAttribute('aria-label', '菜单'); }
  }
  if (burger) {
    burger.addEventListener('click', function () {
      var open = document.body.classList.toggle('menu-open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      burger.setAttribute('aria-label', open ? '关闭菜单' : '菜单');
    });
  }
  document.querySelectorAll('.menu a').forEach(function (a) { a.addEventListener('click', closeMenu); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeMenu(); });
  window.addEventListener('resize', function () { if (window.innerWidth > 900) closeMenu(); });

  /* 3. reveal */
  var reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.06 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('is-in'); });
  }

  /* 4. programme card → select */
  var programSelect = document.getElementById('f-program');
  document.querySelectorAll('[data-program]').forEach(function (a) {
    a.addEventListener('click', function () {
      if (!programSelect) return;
      var v = a.dataset.program;
      var exists = Array.prototype.some.call(programSelect.options, function (o) { return o.value === v; });
      if (exists) programSelect.value = v;
    });
  });

  /* 5. form → mailto (Chinese) */
  var form = document.getElementById('book-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var data = new FormData(form);
      var name = (data.get('name') || '').toString().trim();
      var email = (data.get('email') || '').toString().trim();
      if (!name || !email) {
        var f = !name ? document.getElementById('f-name') : document.getElementById('f-email');
        if (f) f.focus();
        return;
      }
      var opt = programSelect && programSelect.selectedOptions[0];
      var label = opt ? opt.textContent.trim() : '';
      var subject = '[演出邀约] ' + (label || '咨询') + ' — ' + name;
      var lines = [
        '姓名: ' + name,
        '机构: ' + ((data.get('org') || '').toString().trim() || '-'),
        '邮箱: ' + email,
        '演出节目: ' + (label || '-'),
        '希望日期: ' + ((data.get('date') || '').toString().trim() || '-'),
        '',
        (data.get('message') || '').toString().trim(),
        '',
        '— brandonjinwoochoi.com/zh/'
      ];
      window.location.href = 'mailto:admin@mosphere.org?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
      form.classList.add('is-sent');
    });
  }

  /* 6. year */
  var y = document.getElementById('year');
  if (y) y.textContent = String(new Date().getFullYear());

  /* 7. schedule — drop dates that have already passed from "近期演出" */
  var upcoming = document.getElementById('sched-upcoming');
  if (upcoming) {
    var today = new Date();
    today.setHours(0, 0, 0, 0);
    var kept = [];
    Array.prototype.slice.call(upcoming.querySelectorAll('.sched-row')).forEach(function (li) {
      var iso = li.getAttribute('data-date');
      if (!iso) { kept.push(li); return; }
      var p = iso.split('-');
      var dt = new Date(+p[0], +p[1] - 1, +p[2]);
      if (dt < today) {
        if (li.parentNode) li.parentNode.removeChild(li);
      } else {
        kept.push(li);
      }
    });
    var flag = upcoming.querySelector('.sched-row__flag');
    if (flag && flag.parentNode) flag.parentNode.removeChild(flag);
    if (kept.length) {
      var next = document.createElement('span');
      next.className = 'sched-row__flag';
      next.textContent = '下一场';
      kept[0].appendChild(next);
    }
    var count = document.getElementById('sched-count');
    if (count) count.textContent = kept.length + ' 场';
    var emptyNote = document.getElementById('sched-empty');
    if (!kept.length) {
      upcoming.hidden = true;
      if (emptyNote) emptyNote.hidden = false;
    }
  }
})();
