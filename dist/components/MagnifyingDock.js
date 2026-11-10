/*
 * MagnifyingDock — adapted from Bencho's MIT-licensed Magnifying dock.
 * Source: https://bencho.dev/?c=dock&theme=dark
 * Licence: https://bencho.dev/licence
 * Framework-native adaptation: page links and text replace icon buttons.
 */
class MagnifyingDock {
  constructor(bar, { magnify = 1.22, spread = 2, lift = 5 } = {}) {
    this.bar = bar;
    this.items = [...bar.querySelectorAll('.gdock-item')];
    this.desktop = matchMedia('(min-width: 701px)');
    this.reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');

    /* ══ dock, distance based magnification ═══════════════════
       Scale falls off with distance from the cursor rather than
       applying only to the hovered item, which is what stops it
       reading as a row of buttons that happen to grow. */
    const to = (hover) => {
      this.items.forEach((item, i) => {
        const d = hover === null ? 99 : Math.abs(i - hover);
        /* A raised cosine over the reach, rather than the three
           hand-picked steps this used to carry. Those could not
           be made adjustable without also picking every
           intermediate value by hand, and a curve is what the
           effect was always imitating: 1 under the cursor,
           easing to 0 at the edge of the reach, and flat zero
           past it. */
        const f = !this.desktop.matches || this.reducedMotion.matches || d > spread
          ? 0 : (1 + Math.cos(Math.PI * d / (spread + 1))) / 2;
        item.style.setProperty('--dock-scale', 1 + (magnify - 1) * f);
        item.style.setProperty('--dock-y', -lift * f + 'px');
        if (d <= 1 && this.desktop.matches) item.dataset.near = d;
        else delete item.dataset.near;
      });
    };

    /* ── THE BAR READS THE POINTER, THE ITEMS DO NOT ─────────
       One handler on the bar, and the index comes from where the
       pointer is: the nearest item centre to the pointer's x.
       Measured rather than derived from the index, because the
       items are not all the same width once one of them is
       magnified — the geometry moves as you sweep, which is
       exactly what makes a dock a dock, and an arithmetic guess
       would lag it. */
    const at = (clientX) => {
      let best = 0, gap = Infinity;
      this.items.forEach((item, i) => {
        const b = item.getBoundingClientRect();
        const d = Math.abs(clientX - (b.left + b.width / 2));
        if (d < gap) { gap = d; best = i; }
      });
      return best;
    };
    bar.addEventListener('pointermove', e => {
      /* a mouse magnifies on hover, the way it always did; a
         finger passing over the navigation should still scroll.
         Touch navigation keeps native anchor behavior. */
      if (e.pointerType === 'mouse' && this.desktop.matches) to(at(e.clientX));
    });
    bar.addEventListener('pointerleave', () => to(null));
    bar.addEventListener('focusin', e => {
      const i = this.items.indexOf(e.target.closest('.gdock-item'));
      to(i < 0 ? null : i);
    });
    bar.addEventListener('focusout', e => {
      if (!bar.contains(e.relatedTarget)) to(null);
    });
    this.desktop.addEventListener('change', () => to(null));
    this.reducedMotion.addEventListener('change', () => to(null));
  }
}
new MagnifyingDock(document.querySelector('#nav'));
