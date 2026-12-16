export const EDITORIAL_COLORS = {
  bgPaper: '#F2EFE6',
  bgWhite: '#FDFDFD',
  bgDark: '#121316',
  gridLine: '#E6E2D8',
  surfaceCard: '#FFFFFF',
  surfaceMuted: '#F7F5EE',
  ink: '#181611',
  inkMuted: '#4A463E',
  inkLight: '#F8F7F4',
  borderInk: '#26231D',
  accentBlue: '#2563EB',
  accentMint: '#10B981',
  accentAmber: '#F59E0B',
  accentCoral: '#EF4444',
  highlightYellow: '#FDE68A',
  highlightSky: '#BAE6FD',
  highlightMint: '#A7F3D0',
  captionFill: 'rgba(12, 13, 16, 0.68)',
  captionBorder: 'rgba(255, 255, 255, 0.14)',
  captionText: '#FFFFFF',
} as const;

export const EDITORIAL_FONTS = {
  caption: "'Poppins', 'Outfit', sans-serif",
  display: "'Plus Jakarta Sans', 'Outfit', sans-serif",
  extended: "'Unbounded', 'Poppins', sans-serif",
  serif: "'Playfair Display', Georgia, serif",
  mono: "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace",
} as const;

export const PASTEL_SWATCHES = [
  '#FEF08A',
  '#BFDBFE',
  '#BBF7D0',
  '#FBCFE8',
  '#FED7AA',
  '#DDD6FE',
] as const;

export const SAFE_ZONES_9x16 = {
  topClearancePct: 12,
  bottomClearancePct: 18,
  rightRailPx: 200,
  seamYPct: 49.7,
  collisionLiftYPct: 60.1,
  hostYPct: 70.0,
  uiYPct: 78.0,
} as const;
