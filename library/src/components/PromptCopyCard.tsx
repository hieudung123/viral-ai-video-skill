import React from 'react';
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface PromptCopyCardProps {
  kicker?: string;
  title?: string;
  prompt?: string;
  tip?: string;
  copyLabel?: string;
  accent?: string;
}

interface PromptSegment {
  text: string;
  isPlaceholder: boolean;
}

function tokenizePrompt(prompt: string): PromptSegment[] {
  const parts: PromptSegment[] = [];
  const regex = /(\[[A-Z0-9 _/-]+\])/g;
  let lastIdx = 0;
  let match: RegExpExecArray | null;
  while ((match = regex.exec(prompt)) !== null) {
    if (match.index > lastIdx) {
      parts.push({ text: prompt.slice(lastIdx, match.index), isPlaceholder: false });
    }
    parts.push({ text: match[1], isPlaceholder: true });
    lastIdx = match.index + match[0].length;
  }
  if (lastIdx < prompt.length) {
    parts.push({ text: prompt.slice(lastIdx), isPlaceholder: false });
  }
  return parts;
}

/**
 * Clean editorial AI prompt-box card with animated typing-cursor reveal,
 * highlighted [PLACEHOLDER] pill chips, and a "COPY PROMPT" -> "✓ COPIED" action badge
 * strictly inside 9:16 and 16:9 safe zones.
 */
export const PromptCopyCard: React.FC<PromptCopyCardProps> = ({
  kicker = 'PROMPT TEMPLATE',
  title = 'Turn Any Draft Into Clear Proof',
  prompt = 'Rewrite my draft on [YOUR TOPIC] for [AUDIENCE]. Cut every filler word, add [3 REAL EXAMPLES], and end with one clear next step.',
  tip = 'Replace the blue [BRACKETS] and paste into any free AI chat.',
  copyLabel = 'COPY PROMPT',
  accent = '#2563EB',
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height, durationInFrames } = useVideoConfig();
  const isVertical = height >= width;
  const pop = snappyPop(frame, fps, 0);
  const op = fastOpacity(frame, 0, 4);

  const typeStart = 6;
  const typeEnd = Math.max(36, Math.min(durationInFrames - 36, Math.round(fps * 2.1)));
  const revealedChars = Math.round(
    interpolate(frame, [typeStart, typeEnd], [0, prompt.length], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    }),
  );

  const isTypingDone = revealedChars >= prompt.length;
  const copyTriggerFrame = typeEnd + 10;
  const isCopied = frame >= copyTriggerFrame;
  const copyPop = isCopied ? snappyPop(frame - copyTriggerFrame, fps, 0) : 0;
  const cursorVisible = !isTypingDone || Math.floor(frame / 10) % 2 === 0;

  const segments = tokenizePrompt(prompt);
  let remaining = revealedChars;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: isVertical ? '195px 132px 460px 56px' : '90px 140px 130px 140px',
      }}
    >
      <div
        style={{
          width: '100%',
          maxWidth: isVertical ? 900 : 1480,
          borderRadius: 32,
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
        {/* Top Prompt-Window Header Bar */}
        <div
          style={{
            backgroundColor: '#0F172A',
            padding: isVertical ? '22px 30px' : '24px 40px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            gap: 14,
            borderBottom: `3px solid ${EDITORIAL_COLORS.borderInk}`,
          }}
        >
          <span
            style={{
              padding: '7px 18px',
              borderRadius: 999,
              backgroundColor: EDITORIAL_COLORS.highlightYellow,
              border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 17,
              fontWeight: 800,
              color: EDITORIAL_COLORS.ink,
              whiteSpace: 'nowrap',
            }}
          >
            {kicker}
          </span>

          <div
            style={{
              padding: '8px 20px',
              borderRadius: 999,
              backgroundColor: isCopied ? EDITORIAL_COLORS.accentMint : '#1E293B',
              border: `2px solid ${isCopied ? EDITORIAL_COLORS.borderInk : 'rgba(255,255,255,0.28)'}`,
              transform: isCopied ? `scale(${0.94 + copyPop * 0.06})` : 'scale(1)',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 17,
              fontWeight: 800,
              color: isCopied ? EDITORIAL_COLORS.ink : '#F8FAFC',
              letterSpacing: 0.5,
              whiteSpace: 'nowrap',
            }}
          >
            {isCopied ? '✓ COPIED' : `⧉ ${copyLabel}`}
          </div>
        </div>

        {/* Prompt Body */}
        <div
          style={{
            padding: isVertical ? '38px 36px 34px 36px' : '44px 52px 40px 52px',
            display: 'flex',
            flexDirection: 'column',
            gap: 24,
          }}
        >
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: isVertical ? 38 : 44,
              fontWeight: 800,
              lineHeight: 1.16,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {title}
          </div>

          {/* Monospace / Editorial Prompt Input Well */}
          <div
            style={{
              minHeight: isVertical ? 330 : 250,
              borderRadius: 22,
              backgroundColor: '#F8FAFC',
              border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
              padding: isVertical ? '30px 28px' : '34px 38px',
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: isVertical ? 33 : 38,
              fontWeight: 700,
              lineHeight: 1.5,
              color: '#0F172A',
            }}
          >
            {segments.map((seg, idx) => {
              if (remaining <= 0) return null;
              const sliceLen = Math.min(remaining, seg.text.length);
              remaining -= sliceLen;
              const visibleText = seg.text.slice(0, sliceLen);

              if (seg.isPlaceholder) {
                return (
                  <span
                    key={idx}
                    style={{
                      display: 'inline-block',
                      padding: '2px 12px',
                      margin: '0 3px',
                      borderRadius: 10,
                      backgroundColor: '#DBEAFE',
                      border: `2px solid ${accent}`,
                      fontFamily: EDITORIAL_FONTS.mono,
                      fontSize: isVertical ? 26 : 30,
                      fontWeight: 800,
                      color: '#1E3A8A',
                      verticalAlign: 'baseline',
                    }}
                  >
                    {visibleText}
                  </span>
                );
              }
              return <React.Fragment key={idx}>{visibleText}</React.Fragment>;
            })}
            <span
              style={{
                display: 'inline-block',
                width: 4,
                height: isVertical ? 34 : 38,
                backgroundColor: accent,
                marginLeft: 4,
                verticalAlign: 'middle',
                opacity: cursorVisible ? 1 : 0,
              }}
            />
          </div>

          {/* Bottom Tip Bar */}
          {tip && (
            <div
              style={{
                display: 'flex',
                alignItems: 'center',
                gap: 12,
                padding: '14px 20px',
                borderRadius: 14,
                backgroundColor: '#FEF9C3',
                border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
                fontFamily: EDITORIAL_FONTS.caption,
                fontSize: isVertical ? 22 : 24,
                fontWeight: 700,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontWeight: 800 }}>TIP</span>
              <span>{tip}</span>
            </div>
          )}
        </div>
      </div>
    </AbsoluteFill>
  );
};
