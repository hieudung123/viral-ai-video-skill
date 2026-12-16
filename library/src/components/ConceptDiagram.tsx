import React from 'react';
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';
import { EDITORIAL_COLORS, EDITORIAL_FONTS, fastOpacity, snappyPop } from '../core';

export interface ConceptDiagramProps {
  kicker?: string;
  title: string;
  subtitle?: string;
  diagram?: string; // 'desk-full' | 'before-after' | 'three-rules'
  beforeTitle?: string;
  beforeBody?: string;
  afterTitle?: string;
  afterBody?: string;
}

const StickyNoteSvg: React.FC<{
  x: number;
  y: number;
  w: number;
  h: number;
  bg: string;
  stroke?: string;
  tag: string;
  label: string;
  tagColor?: string;
  opacity?: number;
  transform?: string;
  dashed?: boolean;
}> = ({
  x,
  y,
  w,
  h,
  bg,
  stroke = EDITORIAL_COLORS.borderInk,
  tag,
  label,
  tagColor = EDITORIAL_COLORS.inkMuted,
  opacity = 1,
  transform,
  dashed = false,
}) => {
  const fold = 18;
  const d = `M ${x} ${y + 10} Q ${x} ${y} ${x + 10} ${y} L ${x + w - fold} ${y} L ${x + w} ${y + fold} L ${x + w} ${y + h - 10} Q ${x + w} ${y + h} ${x + w - 10} ${y + h} L ${x + 10} ${y + h} Q ${x} ${y + h} ${x} ${y + h - 10} Z`;
  const foldD = `M ${x + w - fold} ${y} L ${x + w - fold} ${y + fold} L ${x + w} ${y + fold} Z`;

  return (
    <g opacity={opacity} transform={transform}>
      <path d={d} fill="rgba(24, 22, 17, 0.14)" transform="translate(4, 5)" />
      <path
        d={d}
        fill={bg}
        stroke={stroke}
        strokeWidth={2.5}
        strokeDasharray={dashed ? '6 4' : undefined}
      />
      <path d={foldD} fill="rgba(24, 22, 17, 0.1)" stroke={stroke} strokeWidth={2} strokeLinejoin="round" />
      <text
        x={x + 14}
        y={y + 34}
        fontFamily={EDITORIAL_FONTS.mono}
        fontSize={17}
        fontWeight={800}
        fill={tagColor}
      >
        {tag}
      </text>
      <text
        x={x + 14}
        y={y + 68}
        fontFamily={EDITORIAL_FONTS.display}
        fontSize={21}
        fontWeight={800}
        fill={EDITORIAL_COLORS.ink}
      >
        {label}
      </text>
    </g>
  );
};

const DeskFullSvg: React.FC<{ frame: number; fps: number }> = ({ frame, fps }) => {
  const fallProgress = interpolate(frame, [8, 42], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const dropPop = spring({
    frame: Math.max(0, frame - 4),
    fps,
    config: { damping: 14, stiffness: 220, mass: 0.7 },
  });

  const fallX = -fallProgress * 34;
  const fallY = fallProgress * 36;
  const fallRot = -fallProgress * 12;
  const fallOp = interpolate(fallProgress, [0, 0.65, 1], [1, 0.92, 0.62]);
  const dropScale = 0.86 + dropPop * 0.14;

  const notes = [
    { x: 214, y: 118, bg: '#FEF9C3', tag: '#2 FORMAT', label: 'Use bullets' },
    { x: 388, y: 118, bg: '#FEF9C3', tag: '#3 AUDIENCE', label: 'Plain words' },
    { x: 562, y: 118, bg: '#DBEAFE', tag: '#4 EXAMPLE', label: 'Short intro' },
    { x: 214, y: 242, bg: '#DBEAFE', tag: '#5 REPLY 10', label: 'Draft email' },
    { x: 388, y: 242, bg: '#DCFCE7', tag: '#6 REPLY 22', label: 'Edit tone' },
  ];

  return (
    <svg viewBox="0 0 760 540" width="100%" height="100%" preserveAspectRatio="xMidYMid meet">
      {/* Drop-off danger zone on left edge */}
      <rect
        x={12}
        y={48}
        width={142}
        height={376}
        rx={18}
        fill="#FEF2F2"
        stroke="#EF4444"
        strokeWidth={2.5}
        strokeDasharray="8 6"
      />
      <text
        x={83}
        y={84}
        textAnchor="middle"
        fontFamily={EDITORIAL_FONTS.mono}
        fontSize={16}
        fontWeight={800}
        fill="#B91C1C"
      >
        DESK EDGE
      </text>
      <text
        x={83}
        y={396}
        textAnchor="middle"
        fontFamily={EDITORIAL_FONTS.mono}
        fontSize={16}
        fontWeight={800}
        fill="#B91C1C"
      >
        FORGOTTEN
      </text>

      {/* Main fixed desk board */}
      <rect
        x={170}
        y={42}
        width={576}
        height={382}
        rx={24}
        fill="#F8FAFC"
        stroke={EDITORIAL_COLORS.borderInk}
        strokeWidth={3.5}
      />
      {/* Desk edge highlight line */}
      <line x1={170} y1={42} x2={170} y2={424} stroke="#EF4444" strokeWidth={5} />

      {/* Top desk header bar */}
      <text
        x={198}
        y={84}
        fontFamily={EDITORIAL_FONTS.mono}
        fontSize={18}
        fontWeight={800}
        fill={EDITORIAL_COLORS.inkMuted}
      >
        AI WORKING DESK (FIXED SIZE)
      </text>
      <rect x={578} y={60} width={144} height={34} rx={17} fill="#FEE2E2" stroke="#EF4444" strokeWidth={2} />
      <text
        x={650}
        y={82}
        textAnchor="middle"
        fontFamily={EDITORIAL_FONTS.mono}
        fontSize={16}
        fontWeight={800}
        fill="#991B1B"
      >
        FULL (7/7)
      </text>

      {/* Static notes #2 - #6 */}
      {notes.map((n) => (
        <StickyNoteSvg
          key={n.tag}
          x={n.x}
          y={n.y}
          w={158}
          h={98}
          bg={n.bg}
          tag={n.tag}
          label={n.label}
        />
      ))}

      {/* Note #7 New message pushing from bottom-right */}
      <g transform={`translate(641, 291) scale(${dropScale}) translate(-641, -291)`}>
        <StickyNoteSvg
          x={562}
          y={242}
          w={158}
          h={98}
          bg="#DDD6FE"
          stroke="#4F46E5"
          tag="#7 NEW MSG"
          tagColor="#4338CA"
          label="Just sent!"
        />
      </g>

      {/* Animated push arrow on desk */}
      <path
        d="M 550 374 L 236 374"
        fill="none"
        stroke="#4F46E5"
        strokeWidth={3.5}
        strokeDasharray="10 6"
      />
      <polygon points="224,374 240,365 240,383" fill="#4F46E5" />
      <rect x={312} y={356} width={182} height={32} rx={16} fill="#EEF2FF" stroke="#4F46E5" strokeWidth={2} />
      <text
        x={403}
        y={377}
        textAnchor="middle"
        fontFamily={EDITORIAL_FONTS.mono}
        fontSize={15}
        fontWeight={800}
        fill="#3730A3"
      >
        PUSHES OLDEST OFF
      </text>

      {/* Note #1 sliding off the left edge of the desk */}
      <g transform={`translate(${fallX}, ${fallY}) rotate(${fallRot} 142 214)`} opacity={fallOp}>
        <StickyNoteSvg
          x={64}
          y={166}
          w={156}
          h={96}
          bg="#FEE2E2"
          stroke="#EF4444"
          tag="#1 TONE RULE"
          tagColor="#B91C1C"
          label="Be concise"
          dashed
        />
      </g>

      {/* Trajectory arrow for falling note */}
      <path
        d="M 168 158 Q 124 148 98 166"
        fill="none"
        stroke="#EF4444"
        strokeWidth={3}
        strokeDasharray="5 5"
      />
      <polygon points="88,172 96,156 107,169" fill="#EF4444" />

      {/* Bottom punchline strip */}
      <rect
        x={12}
        y={452}
        width={732}
        height={68}
        rx={18}
        fill="#FEF2F2"
        stroke="#EF4444"
        strokeWidth={2.5}
        strokeDasharray="8 5"
      />
      <text
        x={378}
        y={494}
        textAnchor="middle"
        fontFamily={EDITORIAL_FONTS.display}
        fontSize={24}
        fontWeight={800}
        fill="#991B1B"
      >
        When a new note lands, your earliest rule slides off.
      </text>
    </svg>
  );
};

const BeforeAfterSvg: React.FC<{
  frame: number;
  fps: number;
  beforeTitle?: string;
  beforeBody?: string;
  afterTitle?: string;
  afterBody?: string;
}> = ({ frame, fps, beforeTitle, beforeBody, afterTitle, afterBody }) => {
  const isCustom = Boolean(beforeTitle || afterTitle);
  const topBadge = beforeTitle || '✗ ONE GIANT 40+ MSG CHAT';
  const topLines = beforeBody ? beforeBody.split(';').map((s) => s.trim()).filter(Boolean) : [];
  const topHead = isCustom ? (topLines[0] || 'Conflicting buzzwords') : 'Old rules get buried';
  const topB1 = isCustom ? (topLines[1] || 'Stiff corporate clichés') : 'AI forgets your earliest format';
  const topB2 = isCustom ? (topLines[2] || 'Generic rewrite needed') : 'Answers drift & repeat mistakes';

  const botBadge = afterTitle || '✓ FRESH TAB + 3-LINE RECAP';
  const botLines = afterBody ? afterBody.split(';').map((s) => s.trim()).filter(Boolean) : [];
  const botHead = isCustom ? (botLines[0] || 'Clear 3-line brief') : 'Clean desk, sharp AI';
  const botB1 = isCustom ? (botLines[1] || 'Matches your real voice') : 'Zero buried conversation clutter';
  const botB2 = isCustom ? (botLines[2] || 'Ready on draft #1') : 'Accurate on the very first reply';

  const centerBadge = isCustom ? '3-LINE SWAP' : '10-SECOND DESK RESET';
  const stackTop = isCustom ? '250-Word Template' : '40+ Messages piled';
  const stackMid = isCustom ? '10 Buzzwords...' : 'Reply #24...';
  const stackBot = isCustom ? 'VOICE LOST' : '#1 RULE (BURIED)';
  const pin1 = isCustom ? '✓ 1. Audience' : '✓ 1. Main Goal';
  const pin2 = isCustom ? '✓ 2. Your Sample' : '✓ 2. Tone Rule';
  const pin3 = isCustom ? '✓ 3. Word Limit' : '✓ 3. Exact Format';
  const topPop = snappyPop(frame, fps, 0);
  const arrowProgress = interpolate(frame, [10, 26], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const botPop = spring({
    frame: Math.max(0, frame - 16),
    fps,
    config: { damping: 14, stiffness: 210, mass: 0.7 },
  });

  const note1Active = interpolate(frame, [26, 36], [0.4, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const note2Active = interpolate(frame, [40, 50], [0.4, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const note3Active = interpolate(frame, [54, 64], [0.4, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });

  return (
    <svg viewBox="0 0 760 560" width="100%" height="100%" preserveAspectRatio="xMidYMid meet">
      {/* TOP CARD: Cluttered 40+ msg chat */}
      <g opacity={topPop} transform={`translate(0, ${(1 - topPop) * 14})`}>
        <rect x={14} y={14} width={732} height={224} rx={22} fill="rgba(185, 28, 28, 0.14)" />
        <rect x={10} y={10} width={732} height={224} rx={22} fill="#FEF2F2" stroke="#EF4444" strokeWidth={3} />

        {/* Left SVG: Messy overflowing stack */}
        <rect x={30} y={30} width={236} height={184} rx={16} fill="#FFFFFF" stroke="#FCA5A5" strokeWidth={2} />
        <g transform="rotate(-6 127 166)">
          <rect x={42} y={142} width={170} height={48} rx={8} fill="#FEE2E2" stroke="#EF4444" strokeWidth={2} strokeDasharray="4 3" />
          <text x={127} y={171} textAnchor="middle" fontFamily={EDITORIAL_FONTS.mono} fontSize={14} fontWeight={800} fill="#B91C1C">
            {stackBot}
          </text>
        </g>
        <g transform="rotate(4 150 120)">
          <rect x={68} y={98} width={160} height={42} rx={8} fill="#FEF9C3" stroke={EDITORIAL_COLORS.borderInk} strokeWidth={2} />
          <text x={148} y={125} textAnchor="middle" fontFamily={EDITORIAL_FONTS.mono} fontSize={15} fontWeight={700} fill={EDITORIAL_COLORS.ink}>
            {stackMid}
          </text>
        </g>
        <g transform="rotate(-3 145 78)">
          <rect x={54} y={50} width={180} height={44} rx={8} fill="#E2E8F0" stroke={EDITORIAL_COLORS.borderInk} strokeWidth={2} />
          <text x={144} y={78} textAnchor="middle" fontFamily={EDITORIAL_FONTS.mono} fontSize={15} fontWeight={700} fill={EDITORIAL_COLORS.ink}>
            {stackTop}
          </text>
        </g>

        {/* Right Copy */}
        <rect x={290} y={32} width={356} height={34} rx={17} fill="#FEE2E2" stroke="#EF4444" strokeWidth={2} />
        <text x={468} y={55} textAnchor="middle" fontFamily={EDITORIAL_FONTS.mono} fontSize={16} fontWeight={800} fill="#B91C1C">
          {topBadge}
        </text>
        <text x={290} y={110} fontFamily={EDITORIAL_FONTS.display} fontSize={30} fontWeight={800} fill={EDITORIAL_COLORS.ink}>
          {topHead}
        </text>
        <text x={290} y={154} fontFamily={EDITORIAL_FONTS.caption} fontSize={22} fontWeight={600} fill={EDITORIAL_COLORS.inkMuted}>
          • {topB1}
        </text>
        <text x={290} y={188} fontFamily={EDITORIAL_FONTS.caption} fontSize={22} fontWeight={600} fill={EDITORIAL_COLORS.inkMuted}>
          • {topB2}
        </text>
      </g>

      {/* CENTER CONNECTOR: 10-SECOND RESET */}
      <g opacity={arrowProgress}>
        <line
          x1={376}
          y1={238}
          x2={376}
          y2={238 + arrowProgress * 72}
          stroke={EDITORIAL_COLORS.borderInk}
          strokeWidth={4}
        />
        <polygon points="376,318 364,300 388,300" fill={EDITORIAL_COLORS.borderInk} />
        <rect
          x={246}
          y={254}
          width={260}
          height={40}
          rx={20}
          fill={EDITORIAL_COLORS.highlightYellow}
          stroke={EDITORIAL_COLORS.borderInk}
          strokeWidth={2.5}
        />
        <text
          x={376}
          y={280}
          textAnchor="middle"
          fontFamily={EDITORIAL_FONTS.mono}
          fontSize={17}
          fontWeight={800}
          fill={EDITORIAL_COLORS.ink}
        >
          {centerBadge}
        </text>
      </g>

      {/* BOTTOM CARD: Fresh chat + 3-line recap */}
      <g opacity={botPop} transform={`translate(0, ${(1 - botPop) * 16})`}>
        <rect x={14} y={328} width={732} height={224} rx={22} fill="rgba(5, 150, 105, 0.14)" />
        <rect x={10} y={324} width={732} height={224} rx={22} fill="#ECFDF5" stroke="#059669" strokeWidth={3} />

        {/* Left SVG: Clean desk with 3 crisp pinned notes */}
        <rect x={30} y={344} width={236} height={184} rx={16} fill="#FFFFFF" stroke="#6EE7B7" strokeWidth={2} />
        <g opacity={note1Active}>
          <rect x={46} y={362} width={204} height={42} rx={10} fill="#FEF9C3" stroke={EDITORIAL_COLORS.borderInk} strokeWidth={2} />
          <text x={62} y={389} fontFamily={EDITORIAL_FONTS.mono} fontSize={17} fontWeight={800} fill={EDITORIAL_COLORS.ink}>
            {pin1}
          </text>
        </g>
        <g opacity={note2Active}>
          <rect x={46} y={415} width={204} height={42} rx={10} fill="#DBEAFE" stroke={EDITORIAL_COLORS.borderInk} strokeWidth={2} />
          <text x={62} y={442} fontFamily={EDITORIAL_FONTS.mono} fontSize={17} fontWeight={800} fill={EDITORIAL_COLORS.ink}>
            {pin2}
          </text>
        </g>
        <g opacity={note3Active}>
          <rect x={46} y={468} width={204} height={42} rx={10} fill="#DCFCE7" stroke={EDITORIAL_COLORS.borderInk} strokeWidth={2} />
          <text x={62} y={495} fontFamily={EDITORIAL_FONTS.mono} fontSize={17} fontWeight={800} fill={EDITORIAL_COLORS.ink}>
            {pin3}
          </text>
        </g>

        {/* Right Copy */}
        <rect x={290} y={346} width={356} height={34} rx={17} fill="#D1FAE5" stroke="#059669" strokeWidth={2} />
        <text x={468} y={369} textAnchor="middle" fontFamily={EDITORIAL_FONTS.mono} fontSize={16} fontWeight={800} fill="#047857">
          {botBadge}
        </text>
        <text x={290} y={424} fontFamily={EDITORIAL_FONTS.display} fontSize={30} fontWeight={800} fill={EDITORIAL_COLORS.ink}>
          {botHead}
        </text>
        <text x={290} y={468} fontFamily={EDITORIAL_FONTS.caption} fontSize={22} fontWeight={600} fill={EDITORIAL_COLORS.inkMuted}>
          • {botB1}
        </text>
        <text x={290} y={502} fontFamily={EDITORIAL_FONTS.caption} fontSize={22} fontWeight={600} fill={EDITORIAL_COLORS.inkMuted}>
          • {botB2}
        </text>
      </g>
    </svg>
  );
};

const ThreeRulesSvg: React.FC<{ frame: number; fps: number }> = ({ frame, fps }) => {
  const arrow1 = interpolate(frame, [10, 24], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const arrow2 = interpolate(frame, [26, 40], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });

  const cards = [
    {
      num: '01',
      title: 'One topic per chat tab',
      desc: 'Never mix meal plans with work emails.',
      bg: '#FEF9C3',
      delay: 4,
      icon: 'tab',
    },
    {
      num: '02',
      title: 'Ask for a 3-line summary',
      desc: 'Save your key rules before switching tabs.',
      bg: '#DBEAFE',
      delay: 18,
      icon: 'lines',
    },
    {
      num: '03',
      title: 'Paste into a fresh chat',
      desc: 'Instant clean desk with full context.',
      bg: '#DCFCE7',
      delay: 32,
      icon: 'spark',
    },
  ];

  return (
    <svg viewBox="0 0 760 550" width="100%" height="100%" preserveAspectRatio="xMidYMid meet">
      {/* Top 3-Step Visual Flow Strip */}
      <rect x={10} y={10} width={206} height={74} rx={16} fill="#FEF9C3" stroke={EDITORIAL_COLORS.borderInk} strokeWidth={2.5} />
      <text x={113} y={42} textAnchor="middle" fontFamily={EDITORIAL_FONTS.mono} fontSize={15} fontWeight={800} fill={EDITORIAL_COLORS.inkMuted}>
        STEP 1
      </text>
      <text x={113} y={68} textAnchor="middle" fontFamily={EDITORIAL_FONTS.display} fontSize={20} fontWeight={800} fill={EDITORIAL_COLORS.ink}>
        1 Topic / Tab
      </text>

      <g opacity={arrow1}>
        <line x1={222} y1={47} x2={264} y2={47} stroke={EDITORIAL_COLORS.borderInk} strokeWidth={3.5} />
        <polygon points="274,47 258,38 258,56" fill={EDITORIAL_COLORS.borderInk} />
      </g>

      <rect x={280} y={10} width={206} height={74} rx={16} fill="#DBEAFE" stroke={EDITORIAL_COLORS.borderInk} strokeWidth={2.5} />
      <text x={383} y={42} textAnchor="middle" fontFamily={EDITORIAL_FONTS.mono} fontSize={15} fontWeight={800} fill={EDITORIAL_COLORS.inkMuted}>
        STEP 2
      </text>
      <text x={383} y={68} textAnchor="middle" fontFamily={EDITORIAL_FONTS.display} fontSize={20} fontWeight={800} fill={EDITORIAL_COLORS.ink}>
        3-Line Recap
      </text>

      <g opacity={arrow2}>
        <line x1={492} y1={47} x2={534} y2={47} stroke={EDITORIAL_COLORS.borderInk} strokeWidth={3.5} />
        <polygon points="544,47 528,38 528,56" fill={EDITORIAL_COLORS.borderInk} />
      </g>

      <rect x={550} y={10} width={200} height={74} rx={16} fill="#DCFCE7" stroke={EDITORIAL_COLORS.borderInk} strokeWidth={2.5} />
      <text x={650} y={42} textAnchor="middle" fontFamily={EDITORIAL_FONTS.mono} fontSize={15} fontWeight={800} fill={EDITORIAL_COLORS.inkMuted}>
        STEP 3
      </text>
      <text x={650} y={68} textAnchor="middle" fontFamily={EDITORIAL_FONTS.display} fontSize={20} fontWeight={800} fill={EDITORIAL_COLORS.ink}>
        Fresh Chat
      </text>

      {/* Stacked Habit Cards */}
      {cards.map((c, idx) => {
        const y = 114 + idx * 144;
        const pop = spring({
          frame: Math.max(0, frame - c.delay),
          fps,
          config: { damping: 14, stiffness: 220, mass: 0.7 },
        });
        return (
          <g key={c.num} opacity={pop} transform={`translate(0, ${(1 - pop) * 16})`}>
            <rect x={14} y={y + 6} width={736} height={122} rx={20} fill="rgba(24, 22, 17, 0.9)" />
            <rect
              x={10}
              y={y}
              width={736}
              height={122}
              rx={20}
              fill={c.bg}
              stroke={EDITORIAL_COLORS.borderInk}
              strokeWidth={3}
            />
            {/* Number badge */}
            <rect
              x={32}
              y={y + 27}
              width={68}
              height={68}
              rx={16}
              fill="#FFFFFF"
              stroke={EDITORIAL_COLORS.borderInk}
              strokeWidth={2.5}
            />
            <text
              x={66}
              y={y + 70}
              textAnchor="middle"
              fontFamily={EDITORIAL_FONTS.mono}
              fontSize={26}
              fontWeight={800}
              fill={EDITORIAL_COLORS.ink}
            >
              {c.num}
            </text>

            {/* Title & Description */}
            <text
              x={124}
              y={y + 54}
              fontFamily={EDITORIAL_FONTS.display}
              fontSize={30}
              fontWeight={800}
              fill={EDITORIAL_COLORS.ink}
            >
              {c.title}
            </text>
            <text
              x={124}
              y={y + 92}
              fontFamily={EDITORIAL_FONTS.caption}
              fontSize={22}
              fontWeight={600}
              fill={EDITORIAL_COLORS.inkMuted}
            >
              {c.desc}
            </text>

            {/* Right mini vector glyph */}
            <circle cx={692} cy={y + 61} r={26} fill="#FFFFFF" stroke={EDITORIAL_COLORS.borderInk} strokeWidth={2.5} />
            {c.icon === 'tab' && (
              <g stroke={EDITORIAL_COLORS.ink} strokeWidth={2.5} fill="none">
                <rect x={678} y={y + 49} width={28} height={24} rx={4} />
                <line x1={678} y1={y + 57} x2={706} y2={y + 57} />
              </g>
            )}
            {c.icon === 'lines' && (
              <g stroke={EDITORIAL_COLORS.ink} strokeWidth={3} strokeLinecap="round">
                <line x1={680} y1={y + 51} x2={704} y2={y + 51} />
                <line x1={680} y1={y + 61} x2={704} y2={y + 61} />
                <line x1={680} y1={y + 71} x2={696} y2={y + 71} />
              </g>
            )}
            {c.icon === 'spark' && (
              <path
                d={`M 692 ${y + 45} L 696 ${y + 57} L 708 ${y + 61} L 696 ${y + 65} L 692 ${y + 77} L 688 ${y + 65} L 676 ${y + 61} L 688 ${y + 57} Z`}
                fill="#059669"
                stroke={EDITORIAL_COLORS.ink}
                strokeWidth={1.8}
              />
            )}
          </g>
        );
      })}
    </svg>
  );
};

export const ConceptDiagram: React.FC<ConceptDiagramProps> = ({
  kicker = 'PLAIN-ENGLISH MODEL',
  title,
  subtitle,
  diagram = 'desk-full',
  beforeTitle,
  beforeBody,
  afterTitle,
  afterBody,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = snappyPop(frame, fps);
  const op = fastOpacity(frame, 0, 4);

  return (
    <AbsoluteFill
      style={{
        backgroundColor: EDITORIAL_COLORS.bgWhite,
        backgroundImage: 'radial-gradient(#E5E7EB 1.5px, transparent 1.5px)',
        backgroundSize: '36px 36px',
        padding: '185px 132px 600px 56px',
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'center',
      }}
    >
      <div
        style={{
          width: '100%',
          flex: 1,
          borderRadius: 30,
          backgroundColor: '#FFFFFF',
          border: `3.5px solid ${EDITORIAL_COLORS.borderInk}`,
          boxShadow: '12px 12px 0px rgba(24, 22, 17, 0.92)',
          padding: '34px 36px',
          display: 'flex',
          flexDirection: 'column',
          gap: 18,
          transform: `scale(${0.95 + pop * 0.05})`,
          opacity: op,
        }}
      >
        <div>
          <span
            style={{
              display: 'inline-block',
              padding: '7px 20px',
              borderRadius: 999,
              backgroundColor: '#EFF6FF',
              border: `2px solid ${EDITORIAL_COLORS.borderInk}`,
              fontFamily: EDITORIAL_FONTS.mono,
              fontSize: 20,
              fontWeight: 800,
              color: EDITORIAL_COLORS.ink,
              marginBottom: 14,
            }}
          >
            {kicker}
          </span>
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.display,
              fontSize: 42,
              fontWeight: 800,
              lineHeight: 1.16,
              color: EDITORIAL_COLORS.ink,
            }}
          >
            {title}
          </div>
        </div>

        {/* Visual Whiteboard SVG Diagram Area */}
        <div
          style={{
            flex: 1,
            minHeight: 0,
            width: '100%',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
          }}
        >
          {diagram === 'desk-full' && <DeskFullSvg frame={frame} fps={fps} />}
          {diagram === 'before-after' && (
            <BeforeAfterSvg
              frame={frame}
              fps={fps}
              beforeTitle={beforeTitle}
              beforeBody={beforeBody}
              afterTitle={afterTitle}
              afterBody={afterBody}
            />
          )}
          {diagram === 'three-rules' && <ThreeRulesSvg frame={frame} fps={fps} />}
        </div>

        {subtitle && (
          <div
            style={{
              fontFamily: EDITORIAL_FONTS.caption,
              fontSize: 25,
              fontWeight: 600,
              color: EDITORIAL_COLORS.inkMuted,
              lineHeight: 1.32,
            }}
          >
            {subtitle}
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};
