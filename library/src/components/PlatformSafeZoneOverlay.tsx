import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export type SafeZonePlatform = 'youtube' | 'reels' | 'tiktok';

export interface PlatformSafeZoneOverlayProps {
  visible?: boolean;
  showLabels?: boolean;
  platforms?: SafeZonePlatform[];
  opacity?: number;
  /** When true, renders a subtle editorial reference card centered inside the universal safe box. */
  demoBackdrop?: boolean;
}

/**
 * Toggleable tri-platform (YouTube Shorts + Instagram Reels + TikTok) 1080x1920 safe-zone
 * wireframe overlay. Highlights shared UI danger zones (top chrome, right action rail x >= 948px,
 * bottom handle/caption bar y >= 1500px, left bevel x <= 48px) and frames the universal
 * 900x1280 emerald safe zone.
 */
export const PlatformSafeZoneOverlay: React.FC<PlatformSafeZoneOverlayProps> = ({
  visible = true,
  showLabels = true,
  platforms = ['youtube', 'reels', 'tiktok'],
  opacity = 1,
  demoBackdrop = false,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();

  if (!visible) return null;

  const isVertical = height >= width;
  const op = fastOpacity(frame, 0, 5) * opacity;
  const pop = snappyPop(frame, fps, 0);

  if (!isVertical) {
    // 16:9 YouTube Long-Form safe zone (clears bottom player scrubber y >= 960px & top title bar y <= 84px)
    return (
      <AbsoluteFill style={{ pointerEvents: 'none', opacity: op, zIndex: 90 }}>
        <div
          style={{
            position: 'absolute',
            left: 0,
            right: 0,
            top: 0,
            height: 84,
            backgroundColor: 'rgba(239, 68, 68, 0.14)',
            borderBottom: '2px dashed #EF4444',
          }}
        />
        <div
          style={{
            position: 'absolute',
            left: 0,
            right: 0,
            bottom: 0,
            height: 120,
            backgroundColor: 'rgba(239, 68, 68, 0.18)',
            borderTop: '2px dashed #EF4444',
          }}
        />
        <div
          style={{
            position: 'absolute',
            left: 80,
            right: 80,
            top: 84,
            bottom: 120,
            border: '3px dashed #10B981',
            borderRadius: 16,
          }}
        />
      </AbsoluteFill>
    );
  }

  // Tri-Platform 1080x1920 conservative intersection bounds:
  // Top chrome (TikTok/Reels search + status): 220px | Bottom handle/caption (TikTok/Reels/YT): 420px (y=1500..1920)
  // Right action rail (Like/Comment/Share/Audio): 132px (x=948..1080) | Left bevel: 48px
  const topDanger = 220;
  const bottomDanger = 420;
  const rightDanger = 132;
  const leftDanger = 48;
  const safeW = width - leftDanger - rightDanger; // 900px
  const safeH = height - topDanger - bottomDanger; // 1280px

  const platformTags = platforms.map((p) =>
    p === 'youtube' ? 'YT SHORTS' : p === 'reels' ? 'IG REELS' : 'TIKTOK',
  );

  return (
    <AbsoluteFill
      style={{
        pointerEvents: 'none',
        opacity: op,
        zIndex: 90,
        backgroundColor: demoBackdrop ? EDITORIAL_COLORS.bgPaper : 'transparent',
        backgroundImage: demoBackdrop
          ? `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`
          : undefined,
        backgroundSize: demoBackdrop ? '60px 60px' : undefined,
      }}
    >
      {/* Optional Editorial Demo Card centered strictly inside the Universal Safe Box */}
      {demoBackdrop && (
        <div
          style={{
            position: 'absolute',
            left: leftDanger + 28,
            top: topDanger + 160,
            width: safeW - 56,
            borderRadius: 28,
            backgroundColor: EDITORIAL_COLORS.bgWhite,
            border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
            boxShadow: '12px 12px 0px rgba(24, 22, 17, 0.90)',
            padding: '32px 30px',
            transform: `scale(${0.94 + pop * 0.06})`,
            display: 'flex',
            flexDirection: 'column',
            gap: 18,
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
            <span
              style={{
                padding: '5px 14px',
                borderRadius: 999,
                backgroundColor: '#ECFDF5',
                border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 14,
                fontWeight: 800,
                color: '#065F46',
              }}
            >
              ✓ 100% SAFE ZONE FIT
            </span>
            <span
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 14,
                fontWeight: 800,
                color: '#475569',
              }}
            >
              {safeW} × {safeH} PX
            </span>
          </div>

          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: 40,
              fontWeight: 900,
              lineHeight: 1.12,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            One Master Cut. Zero UI Collisions.
          </div>

          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: 22,
              fontWeight: 600,
              lineHeight: 1.38,
              color: '#334155',
            }}
          >
            Every headline, proof card, and caption stays inside the shared emerald frame across YouTube Shorts, Instagram Reels, and TikTok.
          </div>

          <div style={{ display: 'flex', gap: 10, flexWrap: 'wrap', marginTop: 4 }}>
            {platformTags.map((tag) => (
              <span
                key={tag}
                style={{
                  padding: '7px 14px',
                  borderRadius: 12,
                  backgroundColor: '#0F172A',
                  fontFamily: EDITORIAL_FONTS.mono,
                  fontSize: 14,
                  fontWeight: 800,
                  color: EDITORIAL_COLORS.accentMint,
                }}
              >
                ✓ {tag}
              </span>
            ))}
          </div>
        </div>
      )}

      {/* Top Chrome Danger Zone (0..220px) */}
      <div
        style={{
          position: 'absolute',
          left: 0,
          right: 0,
          top: 0,
          height: topDanger,
          backgroundColor: 'rgba(239, 68, 68, 0.14)',
          borderBottom: '2.5px dashed #EF4444',
          display: 'flex',
          alignItems: 'flex-end',
          justifyContent: 'space-between',
          padding: '0 24px 14px 24px',
        }}
      >
        {showLabels && (
          <>
            <span
              style={{
                padding: '5px 12px',
                borderRadius: 8,
                backgroundColor: '#7F1D1D',
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 14,
                fontWeight: 800,
                color: '#FEE2E2',
              }}
            >
              TOP UI DANGER · 0–220px (SEARCH / FOLLOWING / STATUS)
            </span>
            <span
              style={{
                padding: '5px 12px',
                borderRadius: 8,
                backgroundColor: '#0F172A',
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 13,
                fontWeight: 800,
                color: '#F8FAFC',
              }}
            >
              {platformTags.join(' · ')}
            </span>
          </>
        )}
      </div>

      {/* Left Bevel Margin (0..48px) */}
      <div
        style={{
          position: 'absolute',
          left: 0,
          top: topDanger,
          width: leftDanger,
          height: safeH,
          backgroundColor: 'rgba(245, 158, 11, 0.14)',
          borderRight: '2px dashed #D97706',
        }}
      />

      {/* Right Action Rail Danger Zone (948..1080px) */}
      <div
        style={{
          position: 'absolute',
          right: 0,
          top: topDanger,
          width: rightDanger,
          height: safeH,
          backgroundColor: 'rgba(239, 68, 68, 0.16)',
          borderLeft: '2.5px dashed #EF4444',
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          justifyContent: 'flex-end',
          gap: 26,
          paddingBottom: 60,
        }}
      >
        {showLabels && (
          <>
            {['LIKE', 'CMT', 'SHR', 'SFX'].map((icon) => (
              <div
                key={icon}
                style={{
                  width: 58,
                  height: 58,
                  borderRadius: '50%',
                  backgroundColor: 'rgba(127, 29, 29, 0.72)',
                  border: '2px solid #FCA5A5',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  fontFamily: EDITORIAL_FONTS.mono,
                  fontSize: 13,
                  fontWeight: 800,
                  color: '#FEE2E2',
                }}
              >
                {icon}
              </div>
            ))}
            <span
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 12,
                fontWeight: 800,
                color: '#991B1B',
                textAlign: 'center',
              }}
            >
              RAIL
              <br />
              132px
            </span>
          </>
        )}
      </div>

      {/* Bottom Handle / Caption / Nav Danger Zone (1500..1920px) */}
      <div
        style={{
          position: 'absolute',
          left: 0,
          right: 0,
          bottom: 0,
          height: bottomDanger,
          backgroundColor: 'rgba(239, 68, 68, 0.16)',
          borderTop: '2.5px dashed #EF4444',
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'flex-start',
          justifyContent: 'space-between',
          padding: '16px 24px 28px 24px',
        }}
      >
        {showLabels && (
          <>
            <span
              style={{
                padding: '5px 12px',
                borderRadius: 8,
                backgroundColor: '#7F1D1D',
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 14,
                fontWeight: 800,
                color: '#FEE2E2',
              }}
            >
              BOTTOM UI DANGER · y=1500–1920px (HANDLE / DESCRIPTION / NAV BAR)
            </span>
            <div style={{ display: 'flex', gap: 10 }}>
              <span
                style={{
                  padding: '6px 12px',
                  borderRadius: 8,
                  backgroundColor: 'rgba(15, 23, 42, 0.85)',
                  fontFamily: EDITORIAL_FONTS.mono,
                  fontSize: 13,
                  fontWeight: 700,
                  color: '#FDE68A',
                }}
              >
                YT Shorts: y &gt;= 1536px
              </span>
              <span
                style={{
                  padding: '6px 12px',
                  borderRadius: 8,
                  backgroundColor: 'rgba(15, 23, 42, 0.85)',
                  fontFamily: EDITORIAL_FONTS.mono,
                  fontSize: 13,
                  fontWeight: 700,
                  color: '#FDE68A',
                }}
              >
                IG Reels &amp; TikTok: y &gt;= 1500px
              </span>
            </div>
          </>
        )}
      </div>

      {/* Universal Emerald Tri-Platform Safe Box Wireframe (48..948 x 220..1500) */}
      <div
        style={{
          position: 'absolute',
          left: leftDanger,
          top: topDanger,
          width: safeW,
          height: safeH,
          border: '3.5px dashed #059669',
          borderRadius: 16,
          boxShadow: 'inset 0 0 0 2px rgba(16, 185, 129, 0.28)',
        }}
      >
        {showLabels && (
          <div
            style={{
              position: 'absolute',
              left: 14,
              top: 14,
              padding: '6px 14px',
              borderRadius: 999,
              backgroundColor: '#065F46',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 14,
              fontWeight: 800,
              color: '#ECFDF5',
            }}
          >
            UNIVERSAL SAFE ZONE · {safeW}×{safeH}px (x:48–948, y:220–1500)
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};
