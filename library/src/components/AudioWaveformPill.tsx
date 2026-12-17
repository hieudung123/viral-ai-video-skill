import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface AudioWaveformPillProps {
  label?: string;
  badge?: string;
  headline?: string;
  caption?: string;
  lufsTarget?: number;
  barCount?: number;
  accent?: string;
  compact?: boolean;
}

/**
 * Tactile editorial multi-bar voice-activity waveform pill (e.g. LIVE VOICE · -14 LUFS)
 * with smooth multi-frequency bar animation, pulsing speaking-status dot, and subtle drop
 * shadow strictly inside 9:16 and 16:9 safe zones.
 */
export const AudioWaveformPill: React.FC<AudioWaveformPillProps> = ({
  label = 'LIVE VOICE · -14 LUFS',
  badge = '184 WPM · BGM -26 dB',
  headline = 'Broadcast Voice Clarity',
  caption = 'Zero dead air · Vocal bed rides +12 dB above music',
  lufsTarget = -14.0,
  barCount = 24,
  accent = EDITORIAL_COLORS.accentMint,
  compact = false,
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const isVertical = height >= width;
  const pop = snappyPop(frame, fps, 0);
  const op = fastOpacity(frame, 0, 4);
  const t = frame / Math.max(1, fps);

  // Smooth speaking-status dot pulse
  const dotPulse = 0.55 + 0.45 * Math.sin(t * 7.5);
  const ringScale = 1 + 0.65 * ((t * 1.4) % 1);
  const ringOp = (1 - ((t * 1.4) % 1)) * 0.7;

  // Syllable-like speech envelope (keeps activity lively with natural phrasing)
  const speechEnvelope = 0.62 + 0.38 * (0.5 + 0.5 * Math.sin(t * 8.4 + Math.sin(t * 2.7)));
  const liveLufs = (lufsTarget + Math.sin(t * 5.2) * 0.4).toFixed(1);

  const count = Math.max(12, Math.min(32, Math.round(barCount)));
  const bars = Array.from({ length: count }, (_, idx) => {
    const norm = (idx / (count - 1)) * 2 - 1; // -1..1
    const bell = Math.exp(-norm * norm * 1.75); // vocal formant center weighting
    const waveA = 0.5 + 0.5 * Math.sin(t * 11.2 + idx * 0.64);
    const waveB = 0.5 + 0.5 * Math.sin(t * 6.8 - idx * 0.43 + 1.1);
    const waveC = 0.5 + 0.5 * Math.cos(t * 15.1 + idx * 0.91);
    const raw = (waveA * 0.48 + waveB * 0.32 + waveC * 0.2) * bell * speechEnvelope;
    const amp = Math.max(0.14, Math.min(1.0, raw * 1.38));
    return amp;
  });

  const pillNode = (
    <div
      style={{
        display: 'flex',
        flexDirection: 'column',
        gap: compact ? 12 : 20,
        padding: compact ? '16px 22px' : isVertical ? '26px 28px' : '30px 38px',
        borderRadius: compact ? 999 : 26,
        backgroundColor: '#0F172A',
        border: `3px solid ${EDITORIAL_COLORS.borderInk}`,
        boxShadow: compact
          ? '6px 6px 0px rgba(24, 22, 17, 0.88)'
          : '10px 10px 0px rgba(24, 22, 17, 0.92)',
      }}
    >
      {/* Top Status Row: Pulsing Speaking Dot + Mic Icon + LIVE VOICE label + Live LUFS pill */}
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          gap: 14,
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          {/* Pulsing Speaking Status Dot */}
          <div style={{ position: 'relative', width: 16, height: 16, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <span
              style={{
                position: 'absolute',
                width: 16,
                height: 16,
                borderRadius: '50%',
                border: `2.5px solid ${accent}`,
                transform: `scale(${ringScale})`,
                opacity: ringOp,
              }}
            />
            <span
              style={{
                width: 11,
                height: 11,
                borderRadius: '50%',
                backgroundColor: accent,
                opacity: 0.75 + dotPulse * 0.25,
                boxShadow: `0 0 10px ${accent}`,
              }}
            />
          </div>

          {/* Crisp Vector Mic Glyph */}
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none">
            <rect x="9" y="3" width="6" height="11" rx="3" fill={accent} />
            <path d="M6 11a6 6 0 0 0 12 0" stroke="#F8FAFC" strokeWidth="2.2" strokeLinecap="round" />
            <path d="M12 17v4M9 21h6" stroke="#F8FAFC" strokeWidth="2.2" strokeLinecap="round" />
          </svg>

          <span
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: compact ? 15 : isVertical ? 18 : 21,
              fontWeight: 800,
              letterSpacing: '0.04em',
              color: '#F8FAFC',
              whiteSpace: 'nowrap',
            }}
          >
            {label}
          </span>
        </div>

        <span
          style={{
            padding: '5px 12px',
            borderRadius: 999,
            backgroundColor: '#1E293B',
            border: '1.5px solid rgba(248, 250, 252, 0.22)',
            fontFamily: EDITORIAL_FONTS.mono,
            fontSize: compact ? 12 : isVertical ? 14 : 16,
            fontWeight: 800,
            color: accent,
            whiteSpace: 'nowrap',
          }}
        >
          {liveLufs} LUFS
        </span>
      </div>

      {/* Multi-Bar Voice Activity Waveform */}
      <div
        style={{
          height: compact ? 44 : isVertical ? 116 : 128,
          padding: compact ? '0 8px' : '12px 16px',
          borderRadius: 18,
          backgroundColor: '#1E293B',
          border: '1.5px solid rgba(148, 163, 184, 0.22)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          gap: compact ? 4 : 6,
        }}
      >
        {bars.map((amp, i) => {
          const barColor = amp > 0.68 ? accent : amp > 0.42 ? '#60A5FA' : '#94A3B8';
          return (
            <div
              key={i}
              style={{
                flex: 1,
                height: `${Math.round(amp * 92)}%`,
                borderRadius: 999,
                backgroundColor: barColor,
                boxShadow: amp > 0.68 ? `0 0 10px rgba(52, 211, 153, 0.45)` : 'none',
              }}
            />
          );
        })}
      </div>

      {/* Secondary Pacing & Ducking Telemetry Strip */}
      {!compact && (
        <div
          style={{
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            gap: 10,
            flexWrap: 'nowrap',
          }}
        >
          <span
            style={{
              padding: '6px 14px',
              borderRadius: 999,
              backgroundColor: 'rgba(52, 211, 153, 0.14)',
              border: `1.5px solid ${accent}`,
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: isVertical ? 14 : 16,
              fontWeight: 800,
              color: accent,
              whiteSpace: 'nowrap',
            }}
          >
            {badge}
          </span>
          <span
            style={{
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: isVertical ? 14 : 16,
              fontWeight: 700,
              color: '#CBD5E1',
              whiteSpace: 'nowrap',
            }}
          >
            DEAD AIR 0ms · PEAK -1.4 dB
          </span>
        </div>
      )}
    </div>
  );

  if (compact) {
    return (
      <div style={{ transform: `scale(${0.92 + pop * 0.08})`, opacity: op }}>
        {pillNode}
      </div>
    );
  }

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: isVertical ? '210px 132px 470px 56px' : '100px 140px 150px 140px',
      }}
    >
      <div
        style={{
          width: '100%',
          maxWidth: isVertical ? 884 : 1260,
          borderRadius: 30,
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '14px 14px 0px rgba(24, 22, 17, 0.92)',
          padding: isVertical ? '34px 32px' : '42px 48px',
          transform: `scale(${0.94 + pop * 0.06})`,
          opacity: op,
          display: 'flex',
          flexDirection: 'column',
          gap: 24,
        }}
      >
        {/* Editorial Kicker + Headline */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 12 }}>
            <span
              style={{
                padding: '6px 14px',
                borderRadius: 999,
                backgroundColor: '#FEF9C3',
                border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 14,
                fontWeight: 800,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              AUDIO TELEMETRY
            </span>
            <span
              style={{
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 15,
                fontWeight: 800,
                color: '#065F46',
              }}
            >
              ● BROADCAST LOCK
            </span>
          </div>
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: isVertical ? 40 : 48,
              fontWeight: 900,
              lineHeight: 1.12,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {headline}
          </div>
        </div>

        {/* Core Tactile Waveform Pill */}
        {pillNode}

        {/* Crisp Footer Explanation */}
        <div
          style={{
            padding: '14px 18px',
            borderRadius: 16,
            backgroundColor: '#ECFDF5',
            border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
            fontFamily: EDITORIAL_FONTS.display,
            fontSize: isVertical ? 21 : 24,
            fontWeight: 700,
            color: EDITORIAL_COLORS.ink,
          }}
        >
          {caption}
        </div>
      </div>
    </AbsoluteFill>
  );
};
