import React from 'react';
import { AbsoluteFill, useVideoConfig } from 'remotion';
import { EDITORIAL_FONTS } from './tokens';

export interface SafeZoneGuidesProps {
  enabled?: boolean;
}

/**
 * Optional diagnostic overlay (default disabled = 100% no-op in production).
 * When `meta.showSafeZoneGuides === true`, renders translucent YouTube Shorts +
 * Instagram Reels UI exclusion boxes on 9:16 (1080x1920) or player-chrome guides on 16:9.
 */
export const SafeZoneGuides: React.FC<SafeZoneGuidesProps> = ({ enabled = false }) => {
  const { width, height } = useVideoConfig();
  if (!enabled) return null;

  const isVertical = height >= width;

  if (!isVertical) {
    // 16:9 YouTube player chrome + 5% title-safe diagnostic guide
    const bottomPlayerH = Math.round(height * 0.095); // ~103px on 1080h
    return (
      <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 999 }}>
        <div
          style={{
            position: 'absolute',
            left: 0,
            right: 0,
            bottom: 0,
            height: bottomPlayerH,
            backgroundColor: 'rgba(239, 68, 68, 0.22)',
            borderTop: '2px dashed #EF4444',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            fontFamily: EDITORIAL_FONTS.mono,
            fontSize: 18,
            fontWeight: 700,
            color: '#991B1B',
          }}
        >
          YOUTUBE PLAYER CHROME EXCLUSION (y &gt;= {height - bottomPlayerH}px)
        </div>
        <div
          style={{
            position: 'absolute',
            left: Math.round(width * 0.05),
            right: Math.round(width * 0.05),
            top: Math.round(height * 0.05),
            bottom: bottomPlayerH,
            border: '2px dashed rgba(16, 185, 129, 0.75)',
          }}
        />
      </AbsoluteFill>
    );
  }

  // 9:16 (1080x1920) Dual-Platform YouTube Shorts + Instagram Reels exclusion zones
  const topBarH = Math.round(height * 0.05625); // 108px on 1920h
  const rightRailW = Math.round(width * 0.1222); // 132px on 1080w -> x >= 948px
  const rightRailTop = Math.round(height * 0.448); // 860px on 1920h
  const bottomBarH = Math.round(height * 0.2); // 384px on 1920h -> y >= 1536px
  const bottomY = height - bottomBarH;
  const rightX = width - rightRailW;

  return (
    <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 999 }}>
      {/* Top platform header / status bar (Shorts + Reels) */}
      <div
        style={{
          position: 'absolute',
          left: 0,
          right: 0,
          top: 0,
          height: topBarH,
          backgroundColor: 'rgba(239, 68, 68, 0.22)',
          borderBottom: '2px dashed #EF4444',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        <span
          style={{
            fontFamily: EDITORIAL_FONTS.mono,
            fontSize: 17,
            fontWeight: 800,
            letterSpacing: 0.6,
            color: '#991B1B',
            backgroundColor: 'rgba(255, 255, 255, 0.86)',
            padding: '4px 12px',
            borderRadius: 6,
          }}
        >
          TOP UI EXCLUSION · SHORTS / REELS (y &lt;= {topBarH}px)
        </span>
      </div>

      {/* Right action rail (Like / Comment / Share / Audio) */}
      <div
        style={{
          position: 'absolute',
          left: rightX,
          right: 0,
          top: rightRailTop,
          height: bottomY - rightRailTop,
          backgroundColor: 'rgba(245, 158, 11, 0.22)',
          borderLeft: '2px dashed #F59E0B',
          borderTop: '2px dashed #F59E0B',
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          justifyContent: 'space-evenly',
          padding: '18px 0',
        }}
      >
        <span
          style={{
            fontFamily: EDITORIAL_FONTS.mono,
            fontSize: 13,
            fontWeight: 800,
            color: '#92400E',
            backgroundColor: 'rgba(255, 255, 255, 0.88)',
            padding: '3px 6px',
            borderRadius: 4,
            textAlign: 'center',
            lineHeight: 1.2,
          }}
        >
          RIGHT RAIL
          <br />
          x&gt;={rightX}
        </span>
        {[0, 1, 2, 3].map((slot) => (
          <div
            key={slot}
            style={{
              width: 54,
              height: 54,
              borderRadius: '50%',
              border: '2px dashed rgba(180, 83, 9, 0.65)',
              backgroundColor: 'rgba(255, 255, 255, 0.35)',
            }}
          />
        ))}
      </div>

      {/* Bottom caption / handle / description exclusion zone */}
      <div
        style={{
          position: 'absolute',
          left: 0,
          right: 0,
          top: bottomY,
          bottom: 0,
          backgroundColor: 'rgba(239, 68, 68, 0.22)',
          borderTop: '2px dashed #EF4444',
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          justifyContent: 'center',
          gap: 10,
        }}
      >
        <span
          style={{
            fontFamily: EDITORIAL_FONTS.mono,
            fontSize: 18,
            fontWeight: 800,
            letterSpacing: 0.6,
            color: '#991B1B',
            backgroundColor: 'rgba(255, 255, 255, 0.9)',
            padding: '6px 14px',
            borderRadius: 8,
          }}
        >
          BOTTOM UI EXCLUSION · SHORTS + REELS (y &gt;= {bottomY}px)
        </span>
        <span
          style={{
            fontFamily: EDITORIAL_FONTS.mono,
            fontSize: 15,
            fontWeight: 700,
            color: '#7F1D1D',
            backgroundColor: 'rgba(255, 255, 255, 0.78)',
            padding: '3px 10px',
            borderRadius: 6,
          }}
        >
          HANDLE · CAPTION · AUDIO MARQUEE · NAV BAR
        </span>
      </div>

      {/* Inner emerald safe-zone perimeter */}
      <div
        style={{
          position: 'absolute',
          left: 36,
          right: rightRailW,
          top: topBarH,
          bottom: bottomBarH,
          border: '2px dashed rgba(16, 185, 129, 0.8)',
          borderRadius: 8,
        }}
      >
        <div
          style={{
            position: 'absolute',
            right: 12,
            bottom: 12,
            fontFamily: EDITORIAL_FONTS.mono,
            fontSize: 14,
            fontWeight: 800,
            color: '#065F46',
            backgroundColor: 'rgba(236, 253, 245, 0.92)',
            border: '1.5px solid #10B981',
            padding: '4px 10px',
            borderRadius: 6,
          }}
        >
          SAFE ZONE · SHORTS + REELS
        </div>
      </div>
    </AbsoluteFill>
  );
};
