import React from 'react';
import { AbsoluteFill, OffthreadVideo, useCurrentFrame, useVideoConfig } from 'remotion';
import {
  EDITORIAL_COLORS,
  EDITORIAL_FONTS,
  calmPulloutScale,
  fastOpacity,
  punchInSpringScale,
  resolveMediaSrc,
  safeVideoStartFrame,
  snappyPop,
} from '../core';
import type { ShotItem, TimelineMeta } from '../core';

export interface TalkingHeadSplitProps {
  shot: ShotItem;
  meta: TimelineMeta;
  topHeadline?: string;
  topSublabel?: string;
  rowsTitle?: string;
  rows?: string[];
  rowTag?: string;
  splitRatio?: number;
  facePosition?: string;
  screenMedia?: string;
}

export const TalkingHeadSplit: React.FC<TalkingHeadSplitProps> = ({
  shot,
  meta,
  topHeadline,
  topSublabel,
  rowsTitle = 'MONTHLY SUBSCRIPTIONS REPLACED',
  rows,
  rowTag,
  splitRatio = 0.5,
  facePosition,
  screenMedia,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const face = resolveMediaSrc(meta, undefined, meta.media.faceFile || 'face.mp4');
  const screen = resolveMediaSrc(meta, screenMedia, meta.media.screenFile || 'screen.mp4');
  const faceStart = safeVideoStartFrame(meta, face.fileName, shot.startFrame, shot.durationFrames, fps, true);
  const screenStart = safeVideoStartFrame(meta, screen.fileName, 0, shot.durationFrames, fps, true);

  const punchScale = punchInSpringScale(shot.startFrame + frame, fps, meta.punchInMarkers);
  const scale = calmPulloutScale(frame, shot.durationFrames, 1.04, 1.0) * punchScale;
  const fallbackUiScale =
    calmPulloutScale(frame, shot.durationFrames, 1.02, 1.0) * (1 + (punchScale - 1) * 0.35);
  const enter = snappyPop(frame, fps);
  const op = fastOpacity(frame, 0, 4);
  const topPct = Math.round(splitRatio * 100);
  const objPos = facePosition || meta.faceObjectPosition?.split || 'center 30%';

  return (
    <AbsoluteFill style={{ backgroundColor: EDITORIAL_COLORS.bgPaper, overflow: 'hidden' }}>
      {/* Top half: Screen proof or crisp editorial receipt card (strict safe zone: top >= 180px, right >= 132px) */}
      <div
        style={{
          position: 'absolute',
          top: 0,
          left: 0,
          right: 0,
          height: `${topPct}%`,
          overflow: 'hidden',
          borderBottom: `4px solid ${EDITORIAL_COLORS.borderInk}`,
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
          backgroundSize: '48px 48px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          padding: '185px 132px 140px 56px',
        }}
      >
        {screen.src ? (
          <OffthreadVideo
            src={screen.src}
            muted
            startFrom={screenStart}
            delayRenderTimeoutInMilliseconds={120000}
            style={{ width: '100%', height: '100%', objectFit: 'cover' }}
          />
        ) : (
          <div
            style={{
              width: '100%',
              backgroundColor: EDITORIAL_COLORS.bgWhite,
              borderRadius: 28,
              border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
              boxShadow: '10px 10px 0px rgba(24, 22, 17, 0.9)',
              padding: '40px 40px',
              textAlign: 'center',
              transform: `translateY(${(1 - enter) * 18}px)`,
              opacity: op,
            }}
          >
            {topSublabel && (
              <div
                style={{
                  display: 'inline-block',
                  padding: '8px 22px',
                  marginBottom: 18,
                  borderRadius: 999,
                  backgroundColor: EDITORIAL_COLORS.highlightYellow,
                  border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
                  fontFamily: EDITORIAL_FONTS.mono,
                  fontSize: 22,
                  fontWeight: 700,
                  color: EDITORIAL_COLORS.ink,
                }}
              >
                {topSublabel}
              </div>
            )}
            <div
              style={{
                fontFamily: EDITORIAL_FONTS.display,
                fontSize: 56,
                fontWeight: 800,
                lineHeight: 1.14,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              {topHeadline || shot.narration.slice(0, 72)}
            </div>
          </div>
        )}
      </div>

      {/* Bottom half: Real talking head OR studio-grade comparison rows (right >= 132px, bottom <= 1520px) */}
      <div
        style={{
          position: 'absolute',
          top: `${topPct}%`,
          left: 0,
          right: 0,
          bottom: 0,
          overflow: 'hidden',
          background: 'linear-gradient(160deg, #1E293B 0%, #0F172A 100%)',
          display: 'flex',
          alignItems: 'flex-start',
          justifyContent: 'center',
          padding: '52px 132px 420px 56px',
        }}
      >
        {face.src ? (
          <OffthreadVideo
            src={face.src}
            muted
            startFrom={faceStart}
            delayRenderTimeoutInMilliseconds={120000}
            style={{
              width: '100%',
              height: '100%',
              objectFit: 'cover',
              objectPosition: objPos,
              transform: `scale(${scale})`,
            }}
          />
        ) : (
          <div
            style={{
              width: '100%',
              display: 'flex',
              flexDirection: 'column',
              gap: 18,
              transform: `scale(${fallbackUiScale})`,
              transformOrigin: '46% 50%',
            }}
          >
            <div
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 20,
                fontWeight: 700,
                letterSpacing: 1.5,
                color: '#94A3B8',
                marginBottom: 4,
              }}
            >
              {rowsTitle}
            </div>
            {(rows && rows.length > 0
              ? rows.map((label, i) => {
                  const tagNorm = rowTag ? rowTag.trim() : 'SKIPPED';
                  const showTag = tagNorm.toLowerCase() !== 'none' && tagNorm !== '';
                  const isStrike = !rowTag || tagNorm.toUpperCase() === 'SKIPPED';
                  return {
                    name: label,
                    price: showTag ? tagNorm : '',
                    isStrike,
                    color: ['#FCA5A5', '#FCD34D', '#93C5FD'][i % 3],
                  };
                })
              : [
                  { name: 'Paid Transcriber', price: '$20/mo', isStrike: true, color: '#FCA5A5' },
                  { name: 'Paid Note Sorter', price: '$20/mo', isStrike: true, color: '#FCD34D' },
                  { name: 'Paid Slide Formatter', price: '$20/mo', isStrike: true, color: '#93C5FD' },
                ]
            ).map((row, idx) => (
              <div
                key={row.name}
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'space-between',
                  padding: '22px 26px',
                  borderRadius: 18,
                  backgroundColor: 'rgba(255, 255, 255, 0.09)',
                  border: '1.5px solid rgba(255, 255, 255, 0.18)',
                  opacity: fastOpacity(frame, idx * 2, 4),
                }}
              >
                <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
                  {rowTag?.toLowerCase() === 'none' ? (
                    <span
                      style={{
                        width: 28,
                        height: 28,
                        borderRadius: '50%',
                        backgroundColor: 'rgba(248, 113, 113, 0.2)',
                        border: '1.5px solid #FCA5A5',
                        display: 'inline-flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                        fontFamily: EDITORIAL_FONTS.mono,
                        fontSize: 16,
                        fontWeight: 800,
                        color: '#FCA5A5',
                        flexShrink: 0,
                      }}
                    >
                      ✗
                    </span>
                  ) : (
                    <span style={{ width: 14, height: 14, borderRadius: '50%', backgroundColor: row.color, flexShrink: 0 }} />
                  )}
                  <span style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 31, fontWeight: 700, color: '#F8FAFC' }}>
                    {row.name}
                  </span>
                </div>
                {row.price && (
                  <span
                    style={{
                      fontFamily: EDITORIAL_FONTS.mono,
                      fontSize: 26,
                      fontWeight: 700,
                      color: '#FDA4AF',
                      textDecoration: row.isStrike ? 'line-through' : 'none',
                    }}
                  >
                    {row.price}
                  </span>
                )}
              </div>
            ))}
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};
