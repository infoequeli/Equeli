/* Equeli – mreža sodelovanj: iskanje, vrsta ustanove in klik na regijo. */
(function () {
  var q = document.getElementById('nmap-q');
  if (!q) return;
  var sec = q.closest('section');
  var items = [].slice.call(sec.querySelectorAll('.nw-i'));
  var groups = [].slice.call(sec.querySelectorAll('.nw-type'));
  var chips = [].slice.call(sec.querySelectorAll('.nw-chips .cf-chip'));
  var dots = [].slice.call(sec.querySelectorAll('.rm-dot'));
  var sel = document.getElementById('nmap-sel'), all = document.getElementById('nmap-all');
  var region = null, type = '';
  function norm(s) { return String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  var list = sec.querySelector('.nw-list');
  var empty = document.createElement('p'); empty.className = 'nw-empty'; empty.hidden = true;
  empty.textContent = 'Ni zadetkov. Poskusite z imenom kraja ali centra ali izberite drugo vrsto ustanove.';
  if (list) list.prepend(empty);
  function apply() {
    var words = norm(q.value.trim()).split(/\s+/).filter(Boolean), any = false;
    items.forEach(function (it) {
      var txt = norm(it.textContent + ' ' + it.getAttribute('data-r'));
      var ok = (!region || it.getAttribute('data-r') === region) && (!type || it.getAttribute('data-t') === type) &&
        words.every(function (w) { return txt.indexOf(w) >= 0; });
      it.hidden = !ok; if (ok) any = true;
    });
    groups.forEach(function (g) { g.hidden = !g.querySelector('.nw-i:not([hidden])'); });
    empty.hidden = any;
    dots.forEach(function (d) { d.classList.toggle('on', d.getAttribute('data-r') === region); });
    if (sel) { sel.hidden = !region; sel.querySelector('span').textContent = region ? 'Prikazana regija: ' + region + '.' : ''; }
  }
  chips.forEach(function (b) {
    b.addEventListener('click', function () {
      type = b.getAttribute('data-t');
      chips.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      apply();
    });
  });
  dots.forEach(function (d) {
    d.setAttribute('tabindex', '0'); d.setAttribute('role', 'button');
    function pick() {
      region = region === d.getAttribute('data-r') ? null : d.getAttribute('data-r'); apply();
      if (region && list) list.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
    d.addEventListener('click', pick);
    d.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); pick(); } });
  });
  if (all) all.addEventListener('click', function () { region = null; apply(); });
  q.addEventListener('input', apply);
})();

/* kartice mreže: na zaslonih na dotik se sodelovanje pokaže ob tapu */
(function () {
  document.addEventListener('click', function (e) {
    var it = e.target.closest('.nw-items .nw-i'); if (!it || e.target.closest('a')) return;
    var was = it.classList.contains('open');
    document.querySelectorAll('.nw-items .nw-i.open').forEach(function (x) { x.classList.remove('open'); });
    if (!was) it.classList.add('open');
  });
  document.addEventListener('keydown', function (e) {
    var it = e.target.closest && e.target.closest('.nw-items .nw-i');
    if (it && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); it.classList.toggle('open'); }
    if (e.key === 'Escape') document.querySelectorAll('.nw-items .nw-i.open').forEach(function (x) { x.classList.remove('open'); });
  });
})();
