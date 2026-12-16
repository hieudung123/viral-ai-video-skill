import { useEffect, useState } from 'react';
import { continueRender, delayRender, staticFile } from 'remotion';

/**
 * Deterministically loads bundled offline open-source fonts (public/fonts/fonts.css)
 * and blocks frame 0 via delayRender() until document.fonts.ready resolves.
 */
export function useBundledFonts(enabled: boolean): boolean {
  const [ready, setReady] = useState(!enabled);
  const [handle] = useState(() => (enabled ? delayRender('Loading bundled fonts') : null));

  useEffect(() => {
    if (!enabled || handle === null) return;

    let cancelled = false;
    const href = staticFile('fonts/fonts.css');
    let link = document.querySelector<HTMLLinkElement>('link[data-bundled-fonts="true"]');

    const finish = () => {
      if (cancelled) return;
      setReady(true);
      continueRender(handle);
    };

    const waitFonts = () => {
      if (document.fonts && document.fonts.ready) {
        document.fonts.ready
          .then(() => {
            const families = [
              '500 60px Poppins',
              '600 60px Poppins',
              '700 60px Poppins',
              '800 60px Poppins',
              '600 48px Outfit',
              '800 48px Outfit',
              '800 80px Unbounded',
              'italic 700 100px "Playfair Display"',
              '700 54px "Plus Jakarta Sans"',
              '600 36px "JetBrains Mono"',
            ];
            return Promise.allSettled(families.map((f) => document.fonts.load(f)));
          })
          .finally(finish);
      } else {
        finish();
      }
    };

    if (!link) {
      link = document.createElement('link');
      link.rel = 'stylesheet';
      link.href = href;
      link.setAttribute('data-bundled-fonts', 'true');
      link.onload = waitFonts;
      link.onerror = finish;
      document.head.appendChild(link);
    } else {
      waitFonts();
    }

    const timer = setTimeout(finish, 5000);
    return () => {
      cancelled = true;
      clearTimeout(timer);
    };
  }, [enabled, handle]);

  return ready;
}
