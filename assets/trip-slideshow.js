for (const slider of document.querySelectorAll('.trip-slider')) {
  const slides = Array.from(slider.querySelectorAll('.trip-slide'));
  if (slides.length < 2) continue;
  const frame = slider.querySelector('[data-frame]');
  const controls = slider.querySelector('[data-controls]');
  const toggle = slider.querySelector('[data-toggle]');
  const status = slider.querySelector('[data-status]');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  let index = 0, timer, hover = false, inView = false, manualPause = reduce.matches, touchStart;

  function setSlide(offset, announce = false) {
    const next = (index + offset + slides.length) % slides.length;
    slides[index].hidden = true;
    slides[next].hidden = false;
    index = next;
    if (announce) status.textContent = slides[index].getAttribute('aria-label');
  }
  function schedule() {
    clearTimeout(timer);
    if (!manualPause && !hover && inView && !document.hidden) {
      timer = setTimeout(() => { setSlide(1); schedule(); }, 4600);
    }
  }
  function pause(paused) {
    manualPause = paused;
    toggle.setAttribute('aria-label', paused ? slider.dataset.play : slider.dataset.pause);
    toggle.querySelector('[data-play-icon]').toggleAttribute('hidden', !paused);
    toggle.querySelector('[data-pause-icon]').toggleAttribute('hidden', paused);
    schedule();
  }
  function navigate(offset) { pause(true); setSlide(offset, true); }
  slider.querySelector('[data-prev]').addEventListener('click', () => navigate(-1));
  slider.querySelector('[data-next]').addEventListener('click', () => navigate(1));
  toggle.addEventListener('click', () => pause(!manualPause));
  slider.addEventListener('keydown', (evt) => {
    if (evt.key !== 'ArrowLeft' && evt.key !== 'ArrowRight') return;
    evt.preventDefault(); navigate(evt.key === 'ArrowLeft' ? -1 : 1);
  });
  slider.addEventListener('focusin', (evt) => { if (evt.target !== toggle || evt.target.matches(':focus-visible')) pause(true); });
  slider.addEventListener('pointerenter', (evt) => { if (evt.pointerType === 'mouse') { hover = true; schedule(); } });
  slider.addEventListener('pointerleave', (evt) => { if (evt.pointerType === 'mouse') { hover = false; schedule(); } });
  frame.addEventListener('pointerdown', (evt) => {
    if (evt.pointerType !== 'touch' || !evt.isPrimary) return;
    pause(true);
    touchStart = [evt.clientX, evt.clientY];
    frame.setPointerCapture(evt.pointerId);
  });
  frame.addEventListener('pointercancel', () => { touchStart = null; });
  frame.addEventListener('pointerup', (evt) => {
    if (!touchStart) return;
    const dx = evt.clientX - touchStart[0], dy = evt.clientY - touchStart[1];
    touchStart = null;
    if (Math.abs(dx) >= 36 && Math.abs(dx) > Math.abs(dy)) navigate(dx < 0 ? 1 : -1);
  });
  reduce.addEventListener('change', (evt) => { if (evt.matches) pause(true); });
  document.addEventListener('visibilitychange', schedule);
  if (typeof IntersectionObserver === 'function') {
    new IntersectionObserver(([entry]) => { inView = entry.isIntersecting; schedule(); }, {threshold: 0.25}).observe(frame);
  } else inView = true;
  controls.hidden = false;
  pause(manualPause);
}
