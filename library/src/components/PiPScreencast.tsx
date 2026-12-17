import React from 'react';
import { AbsoluteFill, OffthreadVideo, useCurrentFrame, useVideoConfig } from 'remotion';
import {
  EDITORIAL_COLORS,
  EDITORIAL_FONTS,
  fastOpacity,
  punchInSpringScale,
  resolveMediaSrc,
  safeVideoStartFrame,
  snappyPop,
} from '../core';
import type { ShotItem, TimelineMeta } from '../core';

export interface PiPScreencastProps {
  shot: ShotItem;
  meta: TimelineMeta;
  showPiP?: boolean;
  chapterTitle?: string;
  artifactCallout?: string;
  mockup?: string;
  mediaFile?: string;
}

const WorkspaceMockup16x9: React.FC<{ mockup: string; chapterTitle: string; frame: number }> = ({
  mockup,
  chapterTitle,
  frame,
}) => {
  if (mockup === 'inbox') {
    return (
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1.15fr', gap: 32, padding: '86px 48px 48px', height: '100%' }}>
        {/* Left: Inbox files + Copyable Prompt */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 20 }}>
          <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 34, fontWeight: 800, color: EDITORIAL_COLORS.ink }}>
            Inbox Folder (3 New)
          </div>
          {[
            { file: 'Q4_Industry_Report.pdf', meta: '24 pages • Ready' },
            { file: 'AI_Workflow_Guide.url', meta: 'Web article • Ready' },
            { file: 'Interview_Transcript.txt', meta: '18 min • Ready' },
          ].map((item) => (
            <div
              key={item.file}
              style={{
                padding: '18px 22px',
                borderRadius: 14,
                backgroundColor: EDITORIAL_COLORS.surfaceMuted,
                border: `2px solid ${EDITORIAL_COLORS.gridLine}`,
                display: 'flex',
                justifyContent: 'space-between',
                alignItems: 'center',
              }}
            >
              <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 20, fontWeight: 700, color: EDITORIAL_COLORS.ink }}>
                {item.file}
              </span>
              <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 16, color: '#059669', fontWeight: 700 }}>
                {item.meta}
              </span>
            </div>
          ))}
          <div
            style={{
              padding: '22px 24px',
              borderRadius: 16,
              backgroundColor: '#FEF2F2',
              border: `2.5px solid ${EDITORIAL_COLORS.accentCoral}`,
            }}
          >
            <div style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 17, fontWeight: 700, color: '#B91C1C', marginBottom: 8 }}>
              COPYABLE PROMPT #1
            </div>
            <div style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 19, color: EDITORIAL_COLORS.ink, lineHeight: 1.45 }}>
              &quot;Summarize into 3 plain-English takeaways, 1 practical action, and cite the source link.&quot;
            </div>
          </div>
        </div>

        {/* Right: Live 3-Bullet Summary Output */}
        <div
          style={{
            borderRadius: 20,
            backgroundColor: '#F8FAFC',
            border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
            padding: '32px 34px',
            display: 'flex',
            flexDirection: 'column',
            gap: 18,
          }}
        >
          <span
            style={{
              alignSelf: 'flex-start',
              padding: '6px 16px',
              borderRadius: 999,
              backgroundColor: '#DBEAFE',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 17,
              fontWeight: 700,
              color: '#1E40AF',
            }}
          >
            LIVE 1-MINUTE BRIEF
          </span>
          <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 30, fontWeight: 800, color: EDITORIAL_COLORS.ink }}>
            Q4 Industry Report — Key Brief
          </div>
          {[
            'Teams using shared prompt templates cut review cycles by 42%.',
            'Short weekly digests retain 3x more insights than raw bookmarks.',
            'Direct paragraph citations eliminate manual fact-checking.',
          ].map((b, i) => (
            <div key={i} style={{ display: 'flex', gap: 12, fontFamily: EDITORIAL_FONTS.caption, fontSize: 22, color: EDITORIAL_COLORS.inkMuted, lineHeight: 1.4 }}>
              <span style={{ color: EDITORIAL_COLORS.accentBlue, fontWeight: 800 }}>•</span>
              <span>{b}</span>
            </div>
          ))}
          <div
            style={{
              marginTop: 8,
              padding: '16px 20px',
              borderRadius: 12,
              backgroundColor: '#DCFCE7',
              border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: 21,
              fontWeight: 700,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            Action: Add 3 recurring sources to your Sunday Digest folder.
          </div>
        </div>
      </div>
    );
  }

  if (mockup === 'digest') {
    return (
      <div style={{ padding: '86px 48px 40px', display: 'flex', flexDirection: 'column', gap: 22, height: '100%' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 40, fontWeight: 800, color: EDITORIAL_COLORS.ink }}>
            {chapterTitle || 'Weekly Reading Digest'}
          </div>
          <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 19, fontWeight: 700, color: '#059669' }}>
            AUTO-COMPILED • SUNDAY 9:00 AM
          </span>
        </div>

        <div
          style={{
            borderRadius: 20,
            border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
            overflow: 'hidden',
            backgroundColor: '#FFFFFF',
          }}
        >
          <div
            style={{
              backgroundColor: EDITORIAL_COLORS.surfaceMuted,
              padding: '16px 26px',
              display: 'grid',
              gridTemplateColumns: '0.8fr 1.2fr 2fr 0.9fr',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 18,
              fontWeight: 700,
              color: EDITORIAL_COLORS.inkMuted,
              borderBottom: `2px solid ${EDITORIAL_COLORS.gridLine}`,
            }}
          >
            <span>TOPIC</span>
            <span>SOURCE</span>
            <span>KEY TAKEAWAY</span>
            <span>CITATION</span>
          </div>
          {[
            { tag: 'PRODUCTIVITY', bg: '#FEF9C3', src: 'Deep Work Study', take: 'Batching reading to 1 weekly brief saves 3.5 hrs/wk.', link: 'Para §4.2 →' },
            { tag: 'AI TOOLS', bg: '#DBEAFE', src: 'Browser Workspace', take: 'Local tab capture replaces 3 paid clipping extensions.', link: 'Para §2.1 →' },
            { tag: 'WORKFLOWS', bg: '#DCFCE7', src: 'Prompt Hygiene', take: '3-bullet constraints stop rambling AI summaries.', link: 'Para §1.8 →' },
            { tag: 'RESEARCH', bg: '#FCE7F3', src: 'Fact-Check Loop', take: 'Always bind every bullet to its exact source link.', link: 'Para §6.0 →' },
          ].map((r, i) => (
            <div
              key={r.src}
              style={{
                padding: '22px 26px',
                display: 'grid',
                gridTemplateColumns: '0.8fr 1.2fr 2fr 0.9fr',
                alignItems: 'center',
                borderBottom: i < 3 ? `1.5px solid ${EDITORIAL_COLORS.gridLine}` : 'none',
                fontFamily: EDITORIAL_FONTS.display,
                fontSize: 22,
                fontWeight: 600,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              <span
                style={{
                  width: 'fit-content',
                  padding: '5px 14px',
                  borderRadius: 999,
                  backgroundColor: r.bg,
                  fontFamily: EDITORIAL_FONTS.mono,
                  fontSize: 16,
                  fontWeight: 700,
                }}
              >
                {r.tag}
              </span>
              <span style={{ fontWeight: 800 }}>{r.src}</span>
              <span style={{ color: EDITORIAL_COLORS.inkMuted, paddingRight: 16 }}>{r.take}</span>
              <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 18, fontWeight: 700, color: EDITORIAL_COLORS.accentBlue }}>
                {r.link}
              </span>
            </div>
          ))}
        </div>
      </div>
    );
  }

  // Default / 'dashboard' (L01 full workspace preview)
  return (
    <div style={{ display: 'grid', gridTemplateColumns: '320px 1fr', height: '100%' }}>
      {/* Left sidebar */}
      <div
        style={{
          backgroundColor: EDITORIAL_COLORS.surfaceMuted,
          borderRight: `2px solid ${EDITORIAL_COLORS.gridLine}`,
          padding: '84px 28px 32px',
          display: 'flex',
          flexDirection: 'column',
          gap: 14,
        }}
      >
        <div style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 17, fontWeight: 700, color: EDITORIAL_COLORS.inkMuted, marginBottom: 6 }}>
          PERSONAL WORKSPACE
        </div>
        {['📥 Reading Inbox (12)', '⚡ 1-Min Briefs (48)', '🏷️ Topic Tags (6)', '🗓️ Sunday Digest', '🔍 Instant Search'].map(
          (nav, idx) => (
            <div
              key={nav}
              style={{
                padding: '14px 18px',
                borderRadius: 12,
                backgroundColor: idx === 0 ? '#FFFFFF' : 'transparent',
                border: idx === 0 ? `2px solid ${EDITORIAL_COLORS.borderInk}` : '2px solid transparent',
                fontFamily: EDITORIAL_FONTS.display,
                fontSize: 21,
                fontWeight: idx === 0 ? 800 : 600,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              {nav}
            </div>
          ),
        )}
      </div>

      {/* Main dashboard canvas */}
      <div style={{ padding: '84px 48px 40px', display: 'flex', flexDirection: 'column', gap: 28 }}>
        <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 44, fontWeight: 800, color: EDITORIAL_COLORS.ink }}>
          {chapterTitle || 'Finished Workspace Preview'}
        </div>
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: 22 }}>
          {[
            { label: 'OPEN TABS CLEARED', val: '50 → 1', bg: '#FEF9C3' },
            { label: 'AVG READ TIME', val: '60 sec', bg: '#DBEAFE' },
            { label: 'WEEKLY DIGEST', val: 'Automated', bg: '#DCFCE7' },
          ].map((k) => (
            <div
              key={k.label}
              style={{
                padding: '24px 26px',
                borderRadius: 18,
                backgroundColor: k.bg,
                border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
              }}
            >
              <div style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 16, fontWeight: 700, color: EDITORIAL_COLORS.inkMuted }}>
                {k.label}
              </div>
              <div style={{ fontFamily: EDITORIAL_FONTS.extended, fontSize: 38, fontWeight: 800, color: EDITORIAL_COLORS.ink, marginTop: 8 }}>
                {k.val}
              </div>
            </div>
          ))}
        </div>
        <div
          style={{
            padding: '24px 28px',
            borderRadius: 18,
            backgroundColor: '#F8FAFC',
            border: `2px solid ${EDITORIAL_COLORS.gridLine}`,
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
          }}
        >
          <div>
            <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 26, fontWeight: 800, color: EDITORIAL_COLORS.ink }}>
              Latest Processed: &quot;2026 Consumer AI Adoption Report&quot;
            </div>
            <div style={{ fontFamily: EDITORIAL_FONTS.caption, fontSize: 21, color: EDITORIAL_COLORS.inkMuted, marginTop: 4 }}>
              3 key takeaways extracted • Tagged #Productivity • Linked to Sunday Digest
            </div>
          </div>
          <span
            style={{
              width: 14,
              height: 14,
              borderRadius: '50%',
              backgroundColor: '#10B981',
              opacity: 0.6 + 0.4 * Math.sin(frame * 0.25),
            }}
          />
        </div>
      </div>
    </div>
  );
};

/**
 * 16:9 Long-Form Screencast Bezel (~89% screen) + Optional Bottom-Right Rounded PiP (~21%)
 * plus Copyable Artifact Spotlight callout. Zero burned-in captions.
 */
export const PiPScreencast: React.FC<PiPScreencastProps> = ({
  shot,
  meta,
  showPiP = true,
  chapterTitle,
  artifactCallout,
  mockup = 'dashboard',
  mediaFile,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = snappyPop(frame, fps);
  const op = fastOpacity(frame, 0, 4);

  const screen = resolveMediaSrc(meta, mediaFile, meta.media.screenFile || 'screen.mp4');
  const face = resolveMediaSrc(meta, undefined, meta.media.faceFile || 'face.mp4');
  const screenStart = safeVideoStartFrame(meta, screen.fileName, shot.startFrame, shot.durationFrames, fps, true);
  const faceStart = safeVideoStartFrame(meta, face.fileName, shot.startFrame, shot.durationFrames, fps, true);
  const pipPunchScale = punchInSpringScale(shot.startFrame + frame, fps, meta.punchInMarkers);
  const ringPulse = 1 + Math.sin(frame * 0.3) * 0.08;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        padding: '38px 64px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
      }}
    >
      {/* Main 89% Screencast Viewport */}
      <div
        style={{
          width: '100%',
          height: '100%',
          borderRadius: 24,
          overflow: 'hidden',
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '0 24px 60px rgba(18, 19, 22, 0.14)',
          position: 'relative',
          display: 'flex',
          flexDirection: 'column',
          opacity: op,
        }}
      >
        <div
          style={{
            height: 54,
            backgroundColor: EDITORIAL_COLORS.surfaceMuted,
            borderBottom: `2px solid ${EDITORIAL_COLORS.gridLine}`,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            padding: '0 24px',
          }}
        >
          <div style={{ display: 'flex', gap: 10 }}>
            <span style={{ width: 12, height: 12, borderRadius: '50%', backgroundColor: '#F87171' }} />
            <span style={{ width: 12, height: 12, borderRadius: '50%', backgroundColor: '#FBBF24' }} />
            <span style={{ width: 12, height: 12, borderRadius: '50%', backgroundColor: '#34D399' }} />
          </div>
          <div
            style={{
              padding: '5px 16px',
              borderRadius: 999,
              backgroundColor: EDITORIAL_COLORS.bgWhite,
              border: `1.5px solid ${EDITORIAL_COLORS.borderInk}`,
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 18,
              fontWeight: 800,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {shot.beat.replace(/_/g, ' ')} • {chapterTitle || 'Live Walkthrough'}
          </div>
          <div
            style={{
              padding: '4px 14px',
              borderRadius: 999,
              backgroundColor: '#DBEAFE',
              border: '1.5px solid #2563EB',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 15,
              fontWeight: 800,
              color: '#1E40AF',
            }}
          >
            16:9 HD
          </div>
        </div>

        <div style={{ flex: 1, position: 'relative', overflow: 'hidden', backgroundColor: '#FFFFFF' }}>
          {screen.src ? (
            <OffthreadVideo
              src={screen.src}
              muted
              startFrom={screenStart}
              delayRenderTimeoutInMilliseconds={120000}
              style={{ width: '100%', height: '100%', objectFit: 'cover' }}
            />
          ) : (
            <WorkspaceMockup16x9 mockup={mockup} chapterTitle={chapterTitle || 'Workspace Preview'} frame={frame} />
          )}

          {artifactCallout && (
            <div
              style={{
                position: 'absolute',
                top: 20,
                left: 28,
                padding: '9px 22px',
                borderRadius: 12,
                backgroundColor: EDITORIAL_COLORS.bgWhite,
                border: `3px solid ${EDITORIAL_COLORS.accentCoral}`,
                boxShadow: '0 8px 24px rgba(239, 68, 68, 0.18)',
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 20,
                fontWeight: 700,
                color: EDITORIAL_COLORS.ink,
                transform: `scale(${0.94 + enter * 0.06})`,
              }}
            >
              {artifactCallout}
            </div>
          )}
        </div>
      </div>

      {/* Bottom-Right Rounded PiP Host Frame (always visible when showPiP=true, hidden when showPiP=false) */}
      {showPiP && (
        <div
          style={{
            position: 'absolute',
            right: 88,
            bottom: 62,
            width: 368,
            height: 208,
            borderRadius: 20,
            overflow: 'hidden',
            border: `3.5px solid ${pipPunchScale > 1.02 ? '#3B82F6' : EDITORIAL_COLORS.borderInk}`,
            boxShadow:
              pipPunchScale > 1.02
                ? '0 0 0 6px rgba(59, 130, 246, 0.28), 0 16px 40px rgba(15, 23, 42, 0.36)'
                : '0 16px 40px rgba(15, 23, 42, 0.32)',
            background: 'linear-gradient(145deg, #1E293B 0%, #0F172A 100%)',
            transform: `translateY(${(1 - enter) * 16}px)`,
            opacity: op,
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
                transform: pipPunchScale !== 1.0 ? `scale(${pipPunchScale})` : undefined,
              }}
            />
          ) : (
            <div
              style={{
                width: '100%',
                height: '100%',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                gap: 20,
                padding: '0 24px',
                transform: pipPunchScale !== 1.0 ? `scale(${1 + (pipPunchScale - 1) * 0.45})` : undefined,
                transformOrigin: 'center center',
              }}
            >
              <div
                style={{
                  width: 82,
                  height: 82,
                  borderRadius: '50%',
                  backgroundColor: '#3B82F6',
                  border: '3px solid #93C5FD',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  transform: `scale(${ringPulse})`,
                  fontFamily: EDITORIAL_FONTS.display,
                  fontSize: 30,
                  fontWeight: 800,
                  color: '#FFFFFF',
                }}
              >
                AI
              </div>
              <div style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
                <span style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 22, fontWeight: 800, color: '#F8FAFC' }}>
                  Host Walkthrough
                </span>
                <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                  <span style={{ width: 10, height: 10, borderRadius: '50%', backgroundColor: '#22C55E' }} />
                  <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 15, color: '#94A3B8', fontWeight: 700 }}>
                    LIVE VOICEOVER
                  </span>
                </div>
                {/* Animated equalizer micro-bars */}
                <div style={{ display: 'flex', alignItems: 'flex-end', gap: 5, height: 22, marginTop: 4 }}>
                  {[0.6, 1.0, 0.75, 0.9, 0.5, 0.85].map((amp, i) => {
                    const h = Math.max(6, Math.round(8 + amp * 12 * Math.abs(Math.sin(frame * 0.28 + i * 0.9))));
                    return (
                      <span
                        key={i}
                        style={{
                          width: 6,
                          height: h,
                          borderRadius: 3,
                          backgroundColor: '#60A5FA',
                        }}
                      />
                    );
                  })}
                </div>
              </div>
            </div>
          )}
        </div>
      )}
    </AbsoluteFill>
  );
};
