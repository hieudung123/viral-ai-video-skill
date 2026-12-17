import React from 'react';
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface LiveBrowserFrameProps {
  url?: string;
  pageTitle?: string;
  promptText?: string;
  buttonLabel?: string;
  doneLabel?: string;
  resultLines?: string[];
  accent?: string;
}

const DEFAULT_RESULT_LINES = [
  '1. Key Decision: Ship free browser workflow Friday',
  '2. Owner: Team Ops · Zero paid licenses needed',
  '3. Next Action: Share 1-page summary brief',
];

/**
 * Clean editorial browser window chrome with animated URL bar, smooth cubic-eased
 * 1.0x -> 1.5x focal zoom onto the active prompt box/action button, and an animated
 * pointer cursor + click ripple strictly inside 9:16 and 16:9 safe zones.
 */
export const LiveBrowserFrame: React.FC<LiveBrowserFrameProps> = ({
  url = 'free-ai-tool.app/workspace',
  pageTitle = 'Instant Voice-to-Brief Workspace',
  promptText = 'Summarize this meeting memo into 3 decisions and 1 next action.',
  buttonLabel = 'Generate 1-Page Brief',
  doneLabel = '✓ Brief Ready (18s)',
  resultLines = DEFAULT_RESULT_LINES,
  accent = EDITORIAL_COLORS.accentMint,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const isVertical = height >= width;
  const pop = snappyPop(frame, fps, 0);
  const op = fastOpacity(frame, 0, 4);

  // 1. Animated URL typing (f4..f22)
  const urlChars = Math.round(
    interpolate(frame, [4, 22], [0, url.length], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    }),
  );
  const visibleUrl = url.slice(0, urlChars);

  // 2. Smooth 1.0x -> 1.5x focal zoom onto the centered prompt/action canvas (f24..f54, held cleanly)
  const zoomScale = interpolate(frame, [24, 54], [1.0, 1.5], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.inOut(Easing.cubic),
  });

  // 3. Animated cursor glide directly onto the action button center (f18..f46) + click at f48
  const cursorT = interpolate(frame, [18, 46], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.inOut(Easing.cubic),
  });
  const cursorDx = interpolate(cursorT, [0, 1], [-170, 0]);
  const cursorDy = interpolate(cursorT, [0, 1], [110, 0]);
  const cursorOp = frame >= 16 ? fastOpacity(frame - 16, 0, 4) : 0;

  const clickFrame = 48;
  const isClicked = frame >= clickFrame;
  const clickPress = frame >= clickFrame && frame <= clickFrame + 4 ? 0.94 : 1.0;

  // Expanding click ripple (f48..f68)
  const rippleProgress = interpolate(frame, [clickFrame, clickFrame + 20], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
  const rippleOp = frame >= clickFrame && frame <= clickFrame + 20 ? (1 - rippleProgress) * 0.85 : 0;

  // Result card reveal after click (f54+)
  const resPop = frame >= clickFrame + 6 ? snappyPop(frame - (clickFrame + 6), fps, 0) : 0;
  const resOp = frame >= clickFrame + 6 ? fastOpacity(frame - (clickFrame + 6), 0, 5) : 0;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: isVertical ? '190px 132px 460px 56px' : '84px 130px 130px 130px',
      }}
    >
      <div
        style={{
          width: '100%',
          maxWidth: isVertical ? 892 : 1520,
          height: isVertical ? 840 : 720,
          borderRadius: 28,
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '14px 14px 0px rgba(24, 22, 17, 0.92)',
          overflow: 'hidden',
          transform: `scale(${0.94 + pop * 0.06})`,
          opacity: op,
          display: 'flex',
          flexDirection: 'column',
        }}
      >
        {/* Browser Top Chrome + Animated URL Bar */}
        <div
          style={{
            backgroundColor: '#0F172A',
            padding: '16px 24px',
            display: 'flex',
            alignItems: 'center',
            gap: 16,
            borderBottom: `3px solid ${EDITORIAL_COLORS.borderInk}`,
            flexShrink: 0,
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', gap: 9 }}>
            <span style={{ width: 14, height: 14, borderRadius: '50%', backgroundColor: '#EF4444' }} />
            <span style={{ width: 14, height: 14, borderRadius: '50%', backgroundColor: '#F59E0B' }} />
            <span style={{ width: 14, height: 14, borderRadius: '50%', backgroundColor: '#10B981' }} />
          </div>

          <div
            style={{
              flex: 1,
              padding: '9px 18px',
              borderRadius: 999,
              backgroundColor: '#1E293B',
              border: '1.5px solid rgba(248, 250, 252, 0.22)',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'space-between',
              gap: 10,
            }}
          >
            <span
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 18,
                fontWeight: 700,
                color: '#F8FAFC',
                whiteSpace: 'nowrap',
                overflow: 'hidden',
              }}
            >
              🔒 {visibleUrl}
              {urlChars < url.length ? '|' : ''}
            </span>
            <span
              style={{
                padding: '3px 10px',
                borderRadius: 999,
                backgroundColor: accent,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 13,
                fontWeight: 800,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              FREE TAB
            </span>
          </div>
        </div>

        {/* Clipped Zoomable Browser Viewport — centered focal column fits 100% unclipped at 1.5x zoom */}
        <div
          style={{
            position: 'relative',
            flex: 1,
            overflow: 'hidden',
            backgroundColor: '#F1F5F9',
          }}
        >
          <div
            style={{
              position: 'absolute',
              inset: 0,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              transform: `scale(${zoomScale})`,
              transformOrigin: '50% 50%',
            }}
          >
            {/* Centered Focal Workspace Column (544px in 9:16 -> 816px at 1.5x inside 885px viewport = 100% unclipped) */}
            <div
              style={{
                width: isVertical ? 544 : 880,
                display: 'flex',
                flexDirection: 'column',
                gap: 14,
              }}
            >
              {/* App Header */}
              <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 10 }}>
                <div
                  style={{
                    fontFamily: EDITORIAL_FONTS.display,
                    fontSize: isVertical ? 22 : 28,
                    fontWeight: 900,
                    color: EDITORIAL_COLORS.ink,
                    whiteSpace: 'nowrap',
                  }}
                >
                  {pageTitle}
                </div>
                <span
                  style={{
                    padding: '4px 10px',
                    borderRadius: 999,
                    backgroundColor: '#FEF9C3',
                    border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
                    fontFamily: EDITORIAL_FONTS.mono,
                    fontSize: 11,
                    fontWeight: 800,
                    color: EDITORIAL_COLORS.ink,
                    whiteSpace: 'nowrap',
                  }}
                >
                  150% ZOOM
                </span>
              </div>

              {/* Active Prompt Input Box */}
              <div
                style={{
                  borderRadius: 16,
                  backgroundColor: '#FFFFFF',
                  border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
                  boxShadow: '5px 5px 0px rgba(15, 23, 42, 0.12)',
                  padding: '14px 16px',
                  display: 'flex',
                  flexDirection: 'column',
                  gap: 10,
                }}
              >
                <div style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 11, fontWeight: 800, color: '#64748B' }}>
                  PROMPT INPUT
                </div>
                <div
                  style={{
                    fontFamily: EDITORIAL_FONTS.display,
                    fontSize: isVertical ? 17 : 21,
                    fontWeight: 700,
                    lineHeight: 1.32,
                    color: EDITORIAL_COLORS.ink,
                  }}
                >
                  {promptText}
                </div>

                {/* Action Button Row with anchored Cursor + Click Ripple */}
                <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 10, marginTop: 2 }}>
                  <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 11, fontWeight: 700, color: '#64748B', whiteSpace: 'nowrap' }}>
                    📎 meeting_memo.m4a (2.4 MB)
                  </span>

                  <div style={{ position: 'relative', display: 'inline-flex' }}>
                    <div
                      style={{
                        padding: '9px 15px',
                        borderRadius: 12,
                        backgroundColor: isClicked ? accent : '#2563EB',
                        border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
                        boxShadow: '3px 3px 0px rgba(15, 23, 42, 0.85)',
                        transform: `scale(${clickPress})`,
                        fontFamily: EDITORIAL_FONTS.mono,
                        fontSize: 13,
                        fontWeight: 800,
                        color: isClicked ? '#064E3B' : '#FFFFFF',
                        whiteSpace: 'nowrap',
                      }}
                    >
                      {isClicked ? doneLabel : buttonLabel}
                    </div>

                    {/* Pixel-accurate Pointer Cursor + Expanding Click Ripple anchored to button center */}
                    <div
                      style={{
                        position: 'absolute',
                        left: '54%',
                        top: '56%',
                        transform: `translate(${cursorDx}px, ${cursorDy}px)`,
                        pointerEvents: 'none',
                        zIndex: 30,
                        opacity: cursorOp,
                      }}
                    >
                      {rippleOp > 0 && (
                        <div
                          style={{
                            position: 'absolute',
                            left: -26,
                            top: -26,
                            width: 52,
                            height: 52,
                            borderRadius: '50%',
                            border: `3.5px solid ${accent}`,
                            transform: `scale(${0.4 + rippleProgress * 1.4})`,
                            opacity: rippleOp,
                          }}
                        />
                      )}
                      <svg width="26" height="30" viewBox="0 0 34 38" style={{ filter: 'drop-shadow(2px 3px 3px rgba(0,0,0,0.35))' }}>
                        <path
                          d="M4 3 L4 30 L11 23 L17 34 L22 31 L16 20 L27 20 Z"
                          fill="#0F172A"
                          stroke="#FFFFFF"
                          strokeWidth="3"
                          strokeLinejoin="round"
                        />
                      </svg>
                    </div>
                  </div>
                </div>
              </div>

              {/* Output Preview Slot (subtle idle placeholder -> crisp green brief after click) */}
              <div
                style={{
                  position: 'relative',
                  minHeight: isVertical ? 146 : 164,
                  borderRadius: 16,
                  backgroundColor: isClicked ? '#ECFDF5' : '#FFFFFF',
                  border: isClicked ? `2.5px solid ${EDITORIAL_COLORS.borderInk}` : '2px dashed #CBD5E1',
                  padding: '14px 16px',
                  display: 'flex',
                  flexDirection: 'column',
                  justifyContent: isClicked ? 'flex-start' : 'center',
                  gap: 7,
                }}
              >
                {!isClicked ? (
                  <div
                    style={{
                      textAlign: 'center',
                      fontFamily: EDITORIAL_FONTS.mono,
                      fontSize: 12,
                      fontWeight: 700,
                      color: '#94A3B8',
                    }}
                  >
                    Output preview · Click Generate to run in browser
                  </div>
                ) : (
                  <div
                    style={{
                      opacity: resOp,
                      transform: `translateY(${(1 - resPop) * 10}px)`,
                      display: 'flex',
                      flexDirection: 'column',
                      gap: 7,
                    }}
                  >
                    <div style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 11, fontWeight: 800, color: '#065F46' }}>
                      ✓ GENERATED 1-PAGE BRIEF
                    </div>
                    {resultLines.map((line, idx) => (
                      <div
                        key={idx}
                        style={{
                          fontFamily: EDITORIAL_FONTS.display,
                          fontSize: isVertical ? 15 : 18,
                          fontWeight: 700,
                          lineHeight: 1.3,
                          color: EDITORIAL_COLORS.ink,
                        }}
                      >
                        {line}
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
