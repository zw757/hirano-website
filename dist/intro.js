/* A brief brand entrance, once per tab session. Never waits on page resources. */
(() => {
  const key = 'hirano-intro-seen';
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  try {
    if (sessionStorage.getItem(key)) return;
    sessionStorage.setItem(key, '1');
  } catch {
    // Storage may be unavailable in privacy modes; skip repeat internal visits.
    if (document.referrer && new URL(document.referrer).origin === location.origin) return;
  }
  const overlay = document.createElement('div');
  overlay.className = 'hirano-intro';
  overlay.setAttribute('aria-hidden', 'true');
  const brand = document.createElement('div');
  brand.className = 'hirano-intro-brand';
  const logo = document.createElement('img');
  logo.src = 'assets/wordmark.png';
  logo.alt = '';
  logo.width = 380;
  logo.decoding = 'sync';
  brand.append(logo);
  overlay.append(brand);
  document.body.prepend(overlay);
  let timer;
  const dismiss = () => {
    overlay.remove();
    clearTimeout(timer);
    document.removeEventListener('keydown', dismiss);
    window.removeEventListener('pagehide', dismiss);
  };
  overlay.addEventListener('click', dismiss, { once: true });
  document.addEventListener('keydown', dismiss, { once: true });
  window.addEventListener('pagehide', dismiss, { once: true });
  timer = setTimeout(dismiss, 1600);
})();
