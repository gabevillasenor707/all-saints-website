(function () {
  window.siteReady = true;
  var root = document.documentElement;
  var motion = root.classList.contains('motion');

  // ----- Reveal on scroll -----
  if (motion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    document.querySelectorAll('[data-reveal]').forEach(function (el, i) {
      el.style.transitionDelay = (i % 3) * 90 + 'ms';
      io.observe(el);
    });
  }

  // ----- Homepage opening -----
  var intro = document.getElementById('intro');
  if (intro) {
    var timers = [];
    var skipEvents = ['click', 'keydown', 'wheel', 'touchmove'];
    var finish = function () {
      timers.forEach(clearTimeout); timers = [];
      try { sessionStorage.setItem('as-intro', '1'); } catch (e) {}
      skipEvents.forEach(function (t) { window.removeEventListener(t, finish); });
      if (!root.classList.contains('intro-on')) return;
      root.classList.remove('intro-on');
      root.classList.add('intro-done');
    };
    if (root.classList.contains('intro-on')) {
      var frame = intro.querySelector('.intro-frame');
      var words = intro.querySelectorAll('.intro-words span');
      var pics = frame.querySelectorAll('img');
      var r = intro.querySelector('.intro-slot').getBoundingClientRect();
      frame.style.cssText = 'left:' + r.left + 'px;top:' + r.top + 'px;width:' + r.width + 'px;height:' + r.height + 'px';
      var step = function (i) {
        words[i].classList.add('on');
        pics.forEach(function (p, n) { p.classList.toggle('on', n === i); });
      };
      var at = function (ms, fn) { timers.push(setTimeout(fn, ms)); };
      at(100, function () { step(0); });
      at(550, function () { step(1); });
      at(1000, function () { step(2); });
      at(1500, function () {
        intro.classList.add('expanded');
        frame.style.cssText = 'left:0;top:0;width:' + window.innerWidth + 'px;height:' + window.innerHeight + 'px';
      });
      at(2900, function () { intro.classList.add('leaving'); });
      at(3400, finish);
      skipEvents.forEach(function (t) { window.addEventListener(t, finish, { passive: true }); });
    }
  }
  var replay = document.getElementById('replay');
  if (replay) replay.addEventListener('click', function () {
    try { sessionStorage.removeItem('as-intro'); } catch (err) {}
    location.reload();
  });

  // ----- Order of worship: the panel pins while you scroll, and each line lights in turn -----
  var box = document.getElementById('liturgy');
  if (box) {
    var buttons = box.querySelectorAll('.order button');
    var photos = box.querySelectorAll('.stack img');
    var title = document.getElementById('liturgy-title');
    var note = document.getElementById('liturgy-note');
    var track = box.parentElement;
    var current = 0;
    var show = function (i) {
      if (i === current && buttons[i].classList.contains('on')) return;
      current = i;
      buttons.forEach(function (b, n) { b.classList.toggle('on', n === i); b.setAttribute('aria-pressed', String(n === i)); });
      photos.forEach(function (p, n) { p.classList.toggle('on', n === i); });
      title.textContent = buttons[i].textContent;
      note.textContent = buttons[i].dataset.note;
    };
    if (track.classList.contains('liturgy-track')) {
      track.classList.add('js', 'pinned');
      // How far the page can scroll while the panel stays pinned, and where that stretch begins.
      var geometry = function () {
        var top = parseFloat(getComputedStyle(box).top) || 0;
        var start = track.getBoundingClientRect().top + window.scrollY - top;
        return { start: start, span: Math.max(1, track.offsetHeight - box.offsetHeight) };
      };
      // Measured on each scroll: fonts and photos arriving late move this section, so a cached position goes stale.
      var update = function () {
        if (!track.classList.contains('pinned')) return;
        var g = geometry();
        var progress = Math.max(0, Math.min(0.9999, (window.scrollY - g.start) / g.span));
        show(Math.floor(progress * buttons.length));
      };
      // Sit the pinned panel in the middle of the space under the header when there is room.
      // Pin only when the whole panel fits under the header (it will not at very large text sizes);
      // otherwise leave it as an ordinary block whose lines are chosen by tapping.
      // On a phone the visible height changes as the browser's bars slide away. Measure the smallest
      // height the screen will have (100svh), so the panel is judged against the worst case and
      // does not flip between pinned and unpinned while someone scrolls.
      var probe = document.createElement('div');
      probe.style.cssText = 'position:fixed;top:0;left:0;width:0;height:100svh;visibility:hidden;pointer-events:none';
      document.body.appendChild(probe);
      var screenHeight = function () { return probe.offsetHeight || window.innerHeight; };
      var centre = function () {
        box.style.top = '';
        track.classList.add('pinned');
        var floor = parseFloat(getComputedStyle(box).top) || 0;
        var free = screenHeight() - floor - box.offsetHeight;
        if (free < 0) { track.classList.remove('pinned'); return; }
        box.style.top = Math.round(floor + free / 2) + 'px';
      };
      // If the panel cannot pin, it still moves: it steps through the parts by itself while on screen.
      var onScreen = false, touched = false;
      new IntersectionObserver(function (e) { onScreen = e[0].isIntersecting; }, { threshold: 0.35 }).observe(box);
      setInterval(function () {
        if (motion && onScreen && !touched && !track.classList.contains('pinned')) show((current + 1) % buttons.length);
      }, 3000);
      var lastWidth = window.innerWidth;
      window.addEventListener('load', function () { centre(); update(); });
      window.addEventListener('scroll', update, { passive: true });
      window.addEventListener('resize', function () {
        // A phone fires resize when its address bar hides; only re-measure when the width really changes.
        if (window.innerWidth !== lastWidth) { lastWidth = window.innerWidth; centre(); }
        update();
      });
      window.addEventListener('orientationchange', function () { setTimeout(function () { centre(); update(); }, 250); });
      centre();
      update();
      // Choosing a line moves the page to that line's place in the scroll.
      buttons.forEach(function (b, i) {
        b.addEventListener('click', function () {
          if (!track.classList.contains('pinned')) { touched = true; show(i); return; }
          var g = geometry();
          window.scrollTo({ top: g.start + (i + 0.5) / buttons.length * g.span, behavior: motion ? 'smooth' : 'auto' });
        });
      });
    } else {
      buttons.forEach(function (b, i) { b.addEventListener('click', function () { show(i); }); });
    }
  }

  // ----- About menu: opens on click, closes on Escape, outside click, or when focus leaves -----
  document.querySelectorAll('.nav-group').forEach(function (group) {
    var btn = group.querySelector('.nav-btn');
    group.classList.add('js');
    var set = function (open) { btn.setAttribute('aria-expanded', String(open)); };
    btn.addEventListener('click', function () { set(btn.getAttribute('aria-expanded') !== 'true'); });
    // Listen on the document: some browsers do not focus a button when it is clicked.
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && btn.getAttribute('aria-expanded') === 'true') { set(false); btn.focus(); }
    });
    group.addEventListener('focusout', function (e) { if (!group.contains(e.relatedTarget)) set(false); });
    document.addEventListener('click', function (e) { if (!group.contains(e.target)) set(false); });
  });

  // ----- Ticker: a button to stop and restart the moving text -----
  var toggle = document.getElementById('ticker-toggle');
  if (toggle) toggle.addEventListener('click', function () {
    var paused = toggle.parentElement.classList.toggle('paused');
    toggle.setAttribute('aria-pressed', String(paused));
    toggle.setAttribute('aria-label', paused ? 'Play the moving text' : 'Pause the moving text');
  });

  // ----- Contact form: checks the fields, then opens the visitor's email program with the message -----
  var form = document.getElementById('contact-form');
  if (form) {
    var status = document.getElementById('form-status');
    var rules = {
      name: function (v) { return v.trim() ? '' : 'Enter your name.'; },
      email: function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()) ? '' : 'Enter a valid email address.'; },
      message: function (v) { return v.trim() ? '' : 'Enter a message.'; }
    };
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var first = null;
      Object.keys(rules).forEach(function (key) {
        var field = form.elements[key];
        var msg = rules[key](field.value);
        var err = document.getElementById(key + '-error');
        err.textContent = msg;
        field.setAttribute('aria-invalid', msg ? 'true' : 'false');
        if (msg && !first) first = field;
      });
      if (first) { status.textContent = ''; first.focus(); return; }
      // No form service yet: hand the message to the visitor's own email program, addressed to the pastor.
      var newline = String.fromCharCode(10);
      var body = form.elements.message.value.trim() + newline + newline + form.elements.name.value.trim() + newline + form.elements.email.value.trim();
      window.location.href = 'mailto:' + form.dataset.to +
        '?subject=' + encodeURIComponent('Message from the All Saints website') +
        '&body=' + encodeURIComponent(body);
      status.textContent = 'Your email app should open with your message ready to send. If it does not, write to ' + form.dataset.to + '.';
    });
  }
})();
