import React from 'react';
import { AbsoluteFill, OffthreadVideo, useCurrentFrame, useVideoConfig } from 'remotion';
import {
  EDITORIAL_COLORS,
  EDITORIAL_FONTS,
  fastOpacity,
  resolveMediaSrc,
  safeVideoStartFrame,
  snappyPop,
  subtleZoomScale,
} from '../core';
import type { ShotItem, TimelineMeta } from '../core';

export interface ScreenDemoSpotlightProps {
  shot: ShotItem;
  meta: TimelineMeta;
  title?: string;
  urlBar?: string;
  callout?: string;
  mockup?: string;
  mediaFile?: string;
  mediaStartSec?: number;
}

const RichScreenMockup: React.FC<{ mockup: string; title: string; frame: number }> = ({
  mockup,
  title,
  frame,
}) => {
  if (mockup === 'pdf-drop') {
    const prog = Math.min(100, 35 + frame * 3);
    return (
      <div style={{ padding: '32px 34px', display: 'flex', flexDirection: 'column', gap: 22, height: '100%' }}>
        {/* Emerald 3-step tracker */}
        <div style={{ display: 'flex', gap: 10 }}>
          {['1. Import PDF', '2. Outline', '3. Quiz Export'].map((s, idx) => (
            <div
              key={s}
              style={{
                flex: 1,
                padding: '10px 12px',
                borderRadius: 12,
                backgroundColor: idx === 0 ? '#A7F3D0' : EDITORIAL_COLORS.surfaceMuted,
                border: `2px solid ${idx === 0 ? EDITORIAL_COLORS.borderInk : EDITORIAL_COLORS.gridLine}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 17,
                fontWeight: 700,
                textAlign: 'center',
                color: EDITORIAL_COLORS.ink,
              }}
            >
              {s}
            </div>
          ))}
        </div>
        <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 38, fontWeight: 800, color: EDITORIAL_COLORS.ink }}>
          {title}
        </div>
        <div
          style={{
            borderRadius: 22,
            border: `3px dashed #059669`,
            backgroundColor: '#ECFDF5',
            padding: '30px 28px',
            display: 'flex',
            flexDirection: 'column',
            gap: 16,
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 22, fontWeight: 700, color: '#065F46' }}>
              2026_Policy_Report.pdf
            </span>
            <span
              style={{
                padding: '6px 14px',
                borderRadius: 999,
                backgroundColor: '#D1FAE5',
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 18,
                fontWeight: 700,
                color: '#065F46',
              }}
            >
              42 PAGES
            </span>
          </div>
          <div style={{ height: 18, borderRadius: 999, backgroundColor: '#A7F3D0', overflow: 'hidden' }}>
            <div style={{ width: `${prog}%`, height: '100%', backgroundColor: '#059669' }} />
          </div>
          <div style={{ fontFamily: EDITORIAL_FONTS.caption, fontSize: 22, color: '#047857', fontWeight: 600 }}>
            Indexed 42 pages • Zero signup • Local browser session
          </div>
        </div>
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 14 }}>
          {[
            { k: 'SECTIONS FOUND', v: '7 Chapters' },
            { k: 'TABLES DETECTED', v: '4 Charts' },
          ].map((b) => (
            <div
              key={b.k}
              style={{
                padding: '18px 20px',
                borderRadius: 14,
                backgroundColor: EDITORIAL_COLORS.surfaceMuted,
                border: `2px solid ${EDITORIAL_COLORS.gridLine}`,
              }}
            >
              <div style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 16, fontWeight: 700, color: EDITORIAL_COLORS.inkMuted }}>
                {b.k}
              </div>
              <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 28, fontWeight: 800, color: EDITORIAL_COLORS.ink, marginTop: 4 }}>
                {b.v}
              </div>
            </div>
          ))}
        </div>
      </div>
    );
  }

  if (mockup === 'outline-extract') {
    return (
      <div style={{ padding: '32px 34px', display: 'flex', flexDirection: 'column', gap: 20, height: '100%' }}>
        <div style={{ display: 'flex', gap: 10 }}>
          {['✓ 1. Import PDF', '2. Outline', '3. Quiz Export'].map((s, idx) => (
            <div
              key={s}
              style={{
                flex: 1,
                padding: '10px 12px',
                borderRadius: 12,
                backgroundColor: idx === 1 ? '#A7F3D0' : idx === 0 ? '#ECFDF5' : EDITORIAL_COLORS.surfaceMuted,
                border: `2px solid ${idx === 1 ? EDITORIAL_COLORS.borderInk : EDITORIAL_COLORS.gridLine}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 17,
                fontWeight: 700,
                textAlign: 'center',
                color: EDITORIAL_COLORS.ink,
              }}
            >
              {s}
            </div>
          ))}
        </div>
        <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 36, fontWeight: 800, color: EDITORIAL_COLORS.ink }}>
          {title}
        </div>
        {[
          { pg: 'p. 4', txt: 'Plain-English thesis: cut manual review time by 68%.' },
          { pg: 'p. 19', txt: 'Key bottleneck: unindexed attachments lose 3 hrs/wk.' },
          { pg: 'p. 34', txt: 'Action rule: bind every takeaway to its exact page.' },
        ].map((item, i) => (
          <div
            key={item.pg}
            style={{
              padding: '20px 22px',
              borderRadius: 16,
              backgroundColor: i === 1 ? '#ECFDF5' : '#FFFFFF',
              border: `2.5px solid ${i === 1 ? '#059669' : EDITORIAL_COLORS.borderInk}`,
              display: 'flex',
              alignItems: 'center',
              gap: 18,
            }}
          >
            <span
              style={{
                padding: '6px 14px',
                borderRadius: 10,
                backgroundColor: '#FEF08A',
                border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 18,
                fontWeight: 800,
                color: EDITORIAL_COLORS.ink,
                flexShrink: 0,
              }}
            >
              {item.pg}
            </span>
            <span style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 24, fontWeight: 700, color: EDITORIAL_COLORS.ink, lineHeight: 1.3 }}>
              {item.txt}
            </span>
          </div>
        ))}
      </div>
    );
  }

  if (mockup === 'flashcard-export') {
    return (
      <div style={{ padding: '32px 34px', display: 'flex', flexDirection: 'column', gap: 20, height: '100%' }}>
        <div style={{ display: 'flex', gap: 10 }}>
          {['✓ 1. Import PDF', '✓ 2. Outline', '3. Quiz Export'].map((s, idx) => (
            <div
              key={s}
              style={{
                flex: 1,
                padding: '10px 12px',
                borderRadius: 12,
                backgroundColor: idx === 2 ? '#A7F3D0' : '#ECFDF5',
                border: `2px solid ${idx === 2 ? EDITORIAL_COLORS.borderInk : EDITORIAL_COLORS.gridLine}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 17,
                fontWeight: 700,
                textAlign: 'center',
                color: EDITORIAL_COLORS.ink,
              }}
            >
              {s}
            </div>
          ))}
        </div>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 36, fontWeight: 800, color: EDITORIAL_COLORS.ink }}>
            {title}
          </div>
          <span
            style={{
              padding: '8px 18px',
              borderRadius: 10,
              backgroundColor: '#059669',
              color: '#FFFFFF',
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: 19,
              fontWeight: 800,
            }}
          >
            Export PDF →
          </span>
        </div>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
          {[
            { q: 'Q1: What drives the 68% time savings?', a: 'Structured 3-bullet extraction with page citations.' },
            { q: 'Q2: Why add 5 self-test questions?', a: 'Active recall locks key facts in 2 minutes.' },
            { q: 'Q3: Where can you review the export?', a: 'Print 1-pager or phone flashcards.' },
          ].map((card) => (
            <div
              key={card.q}
              style={{
                padding: '18px 22px',
                borderRadius: 16,
                backgroundColor: '#F8FAFC',
                border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
              }}
            >
              <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 22, fontWeight: 800, color: EDITORIAL_COLORS.ink }}>
                {card.q}
              </div>
              <div style={{ fontFamily: EDITORIAL_FONTS.caption, fontSize: 20, color: '#047857', fontWeight: 600, marginTop: 6 }}>
                → {card.a}
              </div>
            </div>
          ))}
        </div>
      </div>
    );
  }

  if (mockup === 'upload') {
    const bars = [28, 52, 74, 42, 88, 60, 36, 78, 92, 48, 64, 38, 72, 54, 30];
    return (
      <div style={{ padding: '36px 36px', display: 'flex', flexDirection: 'column', gap: 24, height: '100%' }}>
        <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 40, fontWeight: 800, color: EDITORIAL_COLORS.ink }}>
          {title}
        </div>
        {/* Drag-and-drop card */}
        <div
          style={{
            borderRadius: 22,
            border: `3px dashed ${EDITORIAL_COLORS.accentBlue}`,
            backgroundColor: '#EFF6FF',
            padding: '32px 28px',
            display: 'flex',
            flexDirection: 'column',
            gap: 18,
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 22, fontWeight: 700, color: '#1D4ED8' }}>
              team_sync_recording.m4a
            </span>
            <span
              style={{
                padding: '6px 14px',
                borderRadius: 999,
                backgroundColor: '#DBEAFE',
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 18,
                fontWeight: 700,
                color: '#1E40AF',
              }}
            >
              15:12 • UPLOADED
            </span>
          </div>
          {/* Live waveform */}
          <div style={{ display: 'flex', alignItems: 'center', gap: 10, height: 96, padding: '8px 4px' }}>
            {bars.map((h, i) => {
              const pulse = Math.sin(frame * 0.25 + i * 0.7) * 12;
              return (
                <div
                  key={i}
                  style={{
                    flex: 1,
                    height: Math.max(18, Math.min(92, h + pulse)),
                    borderRadius: 8,
                    backgroundColor: i < 11 ? EDITORIAL_COLORS.accentBlue : '#93C5FD',
                  }}
                />
              );
            })}
          </div>
        </div>
        {/* Extracted status rows */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
          {[
            'Transcript cleaned (zero filler words)',
            '4 decisions & owners auto-tagged',
            'Due dates synced to summary card',
          ].map((item) => (
            <div
              key={item}
              style={{
                padding: '18px 22px',
                borderRadius: 14,
                backgroundColor: EDITORIAL_COLORS.surfaceMuted,
                border: `2px solid ${EDITORIAL_COLORS.gridLine}`,
                fontFamily: EDITORIAL_FONTS.display,
                fontSize: 24,
                fontWeight: 700,
                color: EDITORIAL_COLORS.ink,
                display: 'flex',
                alignItems: 'center',
                gap: 14,
              }}
            >
              <span style={{ color: '#059669', fontSize: 26 }}>✓</span>
              <span>{item}</span>
            </div>
          ))}
        </div>
      </div>
    );
  }

  if (mockup === 'summary') {
    return (
      <div style={{ padding: '36px 36px', display: 'flex', flexDirection: 'column', gap: 22, height: '100%' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 38, fontWeight: 800, color: EDITORIAL_COLORS.ink }}>
            {title}
          </div>
          <span
            style={{
              padding: '8px 18px',
              borderRadius: 10,
              backgroundColor: EDITORIAL_COLORS.accentBlue,
              color: '#FFFFFF',
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: 20,
              fontWeight: 700,
            }}
          >
            Email Brief →
          </span>
        </div>

        {/* Action-items table */}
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
              padding: '14px 22px',
              display: 'grid',
              gridTemplateColumns: '1.8fr 1fr 0.8fr',
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 18,
              fontWeight: 700,
              color: EDITORIAL_COLORS.inkMuted,
              borderBottom: `2px solid ${EDITORIAL_COLORS.gridLine}`,
            }}
          >
            <span>ACTION ITEM</span>
            <span>OWNER</span>
            <span>DUE</span>
          </div>
          {[
            { task: 'Finalize Q3 launch checklist', owner: 'Maya R.', due: 'Thu 5pm', bg: '#FEF9C3' },
            { task: 'Send client onboarding deck', owner: 'Devon K.', due: 'Fri 12pm', bg: '#DBEAFE' },
            { task: 'Publish updated pricing FAQ', owner: 'Sam T.', due: 'Mon 9am', bg: '#DCFCE7' },
          ].map((r, i) => (
            <div
              key={r.task}
              style={{
                padding: '20px 22px',
                display: 'grid',
                gridTemplateColumns: '1.8fr 1fr 0.8fr',
                alignItems: 'center',
                borderBottom: i < 2 ? `1.5px solid ${EDITORIAL_COLORS.gridLine}` : 'none',
                fontFamily: EDITORIAL_FONTS.display,
                fontSize: 22,
                fontWeight: 700,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              <span>{r.task}</span>
              <span
                style={{
                  display: 'inline-block',
                  width: 'fit-content',
                  padding: '4px 12px',
                  borderRadius: 999,
                  backgroundColor: r.bg,
                  fontSize: 19,
                }}
              >
                {r.owner}
              </span>
              <span style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 19, color: EDITORIAL_COLORS.inkMuted }}>
                {r.due}
              </span>
            </div>
          ))}
        </div>
      </div>
    );
  }

  // Default / 'tabs' quick-start checklist mockup
  return (
    <div style={{ padding: '36px 36px', display: 'flex', flexDirection: 'column', gap: 22, height: '100%' }}>
      <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 40, fontWeight: 800, color: EDITORIAL_COLORS.ink }}>
        {title}
      </div>
      {[
        { step: 'STEP 01', label: 'Open free browser workspace', tag: '0 Installs', bg: '#FEF9C3' },
        { step: 'STEP 02', label: 'Drop voice memo or meeting audio', tag: '18 Sec', bg: '#DBEAFE' },
        { step: 'STEP 03', label: 'Export 1-page action brief', tag: '1 Click', bg: '#DCFCE7' },
      ].map((item) => (
        <div
          key={item.step}
          style={{
            padding: '24px 26px',
            borderRadius: 18,
            backgroundColor: item.bg,
            border: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
          }}
        >
          <div>
            <div style={{ fontFamily: EDITORIAL_FONTS.mono, fontSize: 18, fontWeight: 700, color: EDITORIAL_COLORS.inkMuted }}>
              {item.step}
            </div>
            <div style={{ fontFamily: EDITORIAL_FONTS.display, fontSize: 28, fontWeight: 800, color: EDITORIAL_COLORS.ink, marginTop: 4 }}>
              {item.label}
            </div>
          </div>
          <span
            style={{
              padding: '8px 16px',
              borderRadius: 999,
              backgroundColor: '#FFFFFF',
              border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 18,
              fontWeight: 700,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {item.tag}
          </span>
        </div>
      ))}
    </div>
  );
};

export const ScreenDemoSpotlight: React.FC<ScreenDemoSpotlightProps> = ({
  shot,
  meta,
  title,
  urlBar = 'notes.workspace.local',
  callout,
  mockup = 'tabs',
  mediaFile,
  mediaStartSec = 0,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = snappyPop(frame, fps);
  const op = fastOpacity(frame, 0, 4);
  const scale = subtleZoomScale(frame, shot.durationFrames, 1.0, 1.02);

  const screen = resolveMediaSrc(meta, mediaFile, meta.media.screenFile || 'screen.mp4');
  const startFrom = safeVideoStartFrame(
    meta,
    screen.fileName,
    Math.round(mediaStartSec * fps),
    shot.durationFrames,
    fps,
    true,
  );

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgPaper,
        backgroundImage: `linear-gradient(${EDITORIAL_COLORS.gridLine} 1px, transparent 1px), linear-gradient(90deg, ${EDITORIAL_COLORS.gridLine} 1px, transparent 1px)`,
        backgroundSize: '60px 60px',
        // Strict 9:16 safe zone: top >= 185px, bottom <= 1340px (leaving clean room for y=1410px caption!), right >= 132px
        padding: '185px 132px 580px 56px',
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'center',
      }}
    >
      <div
        style={{
          flex: 1,
          borderRadius: 28,
          overflow: 'hidden',
          backgroundColor: EDITORIAL_COLORS.bgWhite,
          border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '10px 10px 0px rgba(24, 22, 17, 0.92)',
          display: 'flex',
          flexDirection: 'column',
          transform: `translateY(${(1 - enter) * 18}px)`,
          opacity: op,
        }}
      >
        {/* Minimal light browser chrome */}
        <div
          style={{
            height: 60,
            backgroundColor: EDITORIAL_COLORS.surfaceMuted,
            borderBottom: `2.5px solid ${EDITORIAL_COLORS.borderInk}`,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            padding: '0 22px',
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <span style={{ width: 13, height: 13, borderRadius: '50%', backgroundColor: '#F87171' }} />
            <span style={{ width: 13, height: 13, borderRadius: '50%', backgroundColor: '#FBBF24' }} />
            <span style={{ width: 13, height: 13, borderRadius: '50%', backgroundColor: '#34D399' }} />
            <div
              style={{
                marginLeft: 10,
                padding: '5px 16px',
                borderRadius: 999,
                backgroundColor: EDITORIAL_COLORS.bgWhite,
                border: `1.5px solid ${EDITORIAL_COLORS.gridLine}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 20,
                color: EDITORIAL_COLORS.inkMuted,
              }}
            >
              {urlBar}
            </div>
          </div>
          {callout && (
            <span
              style={{
                padding: '5px 14px',
                borderRadius: 999,
                backgroundColor: EDITORIAL_COLORS.highlightYellow,
                border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
                fontFamily: EDITORIAL_FONTS.mono,
                fontSize: 17,
                fontWeight: 700,
                color: EDITORIAL_COLORS.ink,
              }}
            >
              {callout}
            </span>
          )}
        </div>

        {/* Viewport */}
        <div style={{ flex: 1, position: 'relative', overflow: 'hidden', backgroundColor: '#FFFFFF' }}>
          {screen.src ? (
            <OffthreadVideo
              src={screen.src}
              muted
              startFrom={startFrom}
              delayRenderTimeoutInMilliseconds={120000}
              style={{
                width: '100%',
                height: '100%',
                objectFit: 'cover',
                transform: `scale(${scale})`,
              }}
            />
          ) : (
            <RichScreenMockup mockup={mockup} title={title || 'Live Browser Workflow'} frame={frame} />
          )}
        </div>
      </div>
    </AbsoluteFill>
  );
};
