/* Runs before first paint: decides whether the intro plays (homepage, once per session, never with reduced motion). */
(function () {
  var d = document.documentElement;
  d.classList.add('js');
  try {
    if (d.hasAttribute('data-intro') &&
        !window.matchMedia('(prefers-reduced-motion: reduce)').matches &&
        !sessionStorage.getItem('hp-intro')) {
      d.classList.add('intro-on');
    }
  } catch (e) { /* storage blocked: skip intro */ }
})();
