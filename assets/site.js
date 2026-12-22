/* Glass refraction, hero filmstrip, screenshot gallery buttons and menus. Every page works without it. */
(function () {
  // Liquid glass: bends what is behind an element along its edges, through an SVG displacement map used as backdrop-filter.
  // Only Chromium renders url() in backdrop-filter; the other browsers keep the plain blur from style.css.
  var chromium = navigator.userAgentData && navigator.userAgentData.brands.some(function (b) { return b.brand === 'Chromium'; });
  if (chromium && !matchMedia('(prefers-reduced-transparency: reduce)').matches) {
    var defs = document.createElement('div');
    defs.className = 'lens-defs';
    defs.setAttribute('aria-hidden', 'true');
    document.body.appendChild(defs);
    document.querySelectorAll('[data-lens]').forEach(function (el, i) {
      var holder = document.createElement('div');
      defs.appendChild(holder);
      new ResizeObserver(function () {
        var w = el.offsetWidth, h = el.offsetHeight;
        if (!w || !h) return;
        var r = Math.min(parseFloat(getComputedStyle(el).borderTopLeftRadius) || 0, h / 2);
        var edge = Math.min(14, h / 4);
        // Red pushes along x, blue along y; the blurred grey centre (128) means "no displacement".
        var map = '<svg xmlns="http://www.w3.org/2000/svg" width="' + w + '" height="' + h + '"><defs>' +
          '<linearGradient id="x"><stop stop-color="#000"/><stop offset="1" stop-color="#f00"/></linearGradient>' +
          '<linearGradient id="y" x2="0" y2="1"><stop stop-color="#000"/><stop offset="1" stop-color="#00f"/></linearGradient></defs>' +
          '<rect width="100%" height="100%" fill="url(#x)"/><rect width="100%" height="100%" fill="url(#y)" style="mix-blend-mode:screen"/>' +
          '<rect x="' + edge + '" y="' + edge + '" width="' + (w - 2 * edge) + '" height="' + (h - 2 * edge) + '" rx="' + Math.max(0, r - edge) +
          '" fill="#808080" style="filter:blur(' + edge / 2 + 'px)"/></svg>';
        holder.innerHTML = '<svg width="0" height="0"><filter id="lens' + i + '" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">' +
          '<feImage href="data:image/svg+xml,' + encodeURIComponent(map) + '" width="' + w + '" height="' + h + '" result="map"/>' +
          '<feDisplacementMap in="SourceGraphic" in2="map" scale="-70" xChannelSelector="R" yChannelSelector="B"/></filter></svg>';
        el.style.backdropFilter = 'blur(var(--glass-blur)) url(#lens' + i + ') saturate(1.6)';
      }).observe(el);
    });
  }

  // Filmstrip: a click shows that photo full width behind the title.
  var strip = document.querySelector('.strip');
  if (strip) {
    var stage = document.querySelector('.hero-photo');
    var wanted = 0;
    strip.hidden = false;
    strip.addEventListener('click', function (event) {
      var button = event.target.closest('button');
      if (!button || button.getAttribute('aria-pressed') === 'true') return;
      strip.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', String(b === button)); });
      var base = button.dataset.photo;
      var next = stage.querySelector('img').cloneNode();
      next.srcset = base + '-1200.webp 1200w, ' + base + '-2400.webp 2400w';
      next.src = base + '-1200.webp';
      var ticket = ++wanted;
      next.decode().then(function () {
        if (ticket !== wanted) return; // another photo was picked while this one was loading
        next.className = 'incoming';
        stage.appendChild(next);
        setTimeout(function () { while (stage.firstChild !== next && next.parentNode) stage.firstChild.remove(); }, 700);
      }, function () { /* the current photo stays if the new one cannot load */ });
    });
  }

  var shots = document.querySelector('.shots');
  if (shots) {
    var shotsNav = document.querySelector('.shots-nav');
    shotsNav.hidden = false;
    shotsNav.addEventListener('click', function (event) {
      var button = event.target.closest('button');
      if (button) shots.scrollBy({ left: button.dataset.dir * shots.querySelector('figure').offsetWidth });
    });
  }

  function closeMenus(except) {
    document.querySelectorAll('.menu[open]').forEach(function (m) { if (m !== except) m.open = false; });
  }
  document.addEventListener('click', function (event) { closeMenus(event.target.closest('.menu')); });
  document.addEventListener('keydown', function (event) {
    var open = event.key === 'Escape' && document.querySelector('.menu[open]');
    if (open) { open.open = false; open.querySelector('summary').focus(); }
  });
})();
