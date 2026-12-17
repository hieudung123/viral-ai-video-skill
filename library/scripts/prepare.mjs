import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const rootDir = path.resolve(__dirname, '..');
const publicDir = path.join(rootDir, 'public');
const publicMediaDir = path.join(publicDir, 'media');
const publicSfxDir = path.join(publicDir, 'sfx');
const assetsSfxDir = path.join(rootDir, 'assets', 'sfx');
const generatedDir = path.join(rootDir, 'src', 'generated');

function parseFrontmatter(text) {
  const config = {
    title: 'Viral AI Video',
    theme: 'light-editorial',
    preset: 'tool-replace',
    captions: 'auto',
    fps: 30,
    target_wpm: 174,
    cta_mode: 'pinned-comment',
    voice_file: 'voice.wav',
    bgm_file: 'bgm.wav',
    bgm_delay_s: 0,
    bgm_volume: 0.22,
    voice_volume: 1.0,
    sfx_volume: 0.35,
    face_file: 'face.mp4',
    screen_file: 'screen.mp4',
    face_split_pos: 'center 30%',
    face_full_pos: 'center center',
    face_cta_pos: 'center center',
  };
  const clean = text.replace(/^\uFEFF/, '');
  const match = clean.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n([\s\S]*)$/);
  if (!match) return { config, body: clean };
  for (const rawLine of match[1].split(/\r?\n/)) {
    const trimmed = rawLine.trim();
    if (!trimmed || trimmed.startsWith('#')) continue;
    const idx = rawLine.indexOf(':');
    if (idx === -1) continue;
    const key = rawLine.slice(0, idx).trim();
    let val = rawLine.slice(idx + 1).trim();
    // Strip inline # comments outside quotes
    let inQuote = false;
    let qChar = '';
    for (let i = 0; i < val.length; i++) {
      const ch = val[i];
      if ((ch === '"' || ch === "'") && (!inQuote || ch === qChar)) {
        inQuote = !inQuote;
        qChar = inQuote ? ch : '';
      } else if (ch === '#' && !inQuote) {
        val = val.slice(0, i).trim();
        break;
      }
    }
    if (!key) continue;
    if (['fps', 'target_wpm', 'bgm_delay_s', 'bgm_volume', 'voice_volume', 'sfx_volume'].includes(key)) {
      const n = Number(val);
      if (!Number.isNaN(n)) config[key] = n;
    } else {
      config[key] = val.replace(/^["']|["']$/g, '');
    }
  }
  return { config, body: match[2] };
}

function parseDirective(raw) {
  const parts = [];
  let cur = '';
  let inQuotes = false;
  let quoteChar = '';
  for (let i = 0; i < raw.length; i++) {
    const ch = raw[i];
    if ((ch === '"' || ch === "'") && (!inQuotes || ch === quoteChar)) {
      inQuotes = !inQuotes;
      quoteChar = inQuotes ? ch : '';
      cur += ch;
    } else if (ch === '|' && !inQuotes) {
      parts.push(cur.trim());
      cur = '';
    } else {
      cur += ch;
    }
  }
  if (cur.trim()) parts.push(cur.trim());

  const type = (parts[0] || 'FACE').trim().toUpperCase();
  const props = {};
  for (const token of parts.slice(1)) {
    const eq = token.indexOf('=');
    if (eq === -1) {
      if (token.trim()) props[token.trim()] = true;
      continue;
    }
    const k = token.slice(0, eq).trim();
    let v = token.slice(eq + 1).trim();
    if ((v.startsWith('"') && v.endsWith('"')) || (v.startsWith("'") && v.endsWith("'"))) {
      v = v.slice(1, -1);
    } else if (v === 'true') {
      v = true;
    } else if (v === 'false') {
      v = false;
    } else if (/^-?\d+(\.\d+)?$/.test(v)) {
      v = Number(v);
    }
    props[k] = v;
  }
  return { type, props };
}

function parseScript(body) {
  const shots = [];
  let currentBeat = 'HOOK';
  let currentShot = null;

  for (const rawLine of body.split(/\r?\n/)) {
    const line = rawLine.trim();
    if (!line || line.startsWith('<!--')) continue;

    const beatMatch = line.match(/^##\s*\[([A-Z0-9_ /&-]+)\]$/i);
    if (beatMatch) {
      currentBeat = beatMatch[1].trim().toUpperCase();
      continue;
    }

    const shotMatch = line.match(/^###\s*\[(.+)\]$/);
    if (shotMatch) {
      if (currentShot) shots.push(currentShot);
      const { type, props } = parseDirective(shotMatch[1]);
      const explicitId = typeof props.id === 'string' ? props.id : null;
      currentShot = {
        id: explicitId || `S${String(shots.length + 1).padStart(2, '0')}`,
        beat: currentBeat,
        type,
        props,
        narrationLines: [],
      };
      continue;
    }

    if (currentShot && !line.startsWith('>')) {
      currentShot.narrationLines.push(line);
    }
  }
  if (currentShot) shots.push(currentShot);

  return shots.map((s) => {
    const narration = s.narrationLines.join(' ').replace(/\s+/g, ' ').trim();
    const words = narration ? narration.split(/\s+/) : [];
    return {
      id: s.id,
      beat: s.beat,
      type: s.type,
      props: s.props,
      narration,
      wordCount: words.length,
    };
  });
}

function chunkWords(text) {
  const words = text.split(/\s+/).filter(Boolean);
  const chunks = [];
  let i = 0;
  while (i < words.length) {
    const remaining = words.length - i;
    let take = 2;
    if (remaining === 1) take = 1;
    else if (remaining === 3) take = 3;
    else {
      const w0 = words[i];
      const w1 = words[i + 1] || '';
      const w2 = words[i + 2] || '';
      if (/[.,!?;:]$/.test(w0) && w0.length >= 6) take = 1;
      else if (/[.,!?;:]$/.test(w1)) take = 2;
      else if (w0.length + w1.length + w2.length <= 15 && remaining !== 4) take = 3;
    }
    chunks.push(words.slice(i, i + take).join(' '));
    i += take;
  }
  return chunks;
}

function probeDurationSeconds(filePath) {
  if (!fs.existsSync(filePath)) return null;
  try {
    const out = execFileSync(
      'ffprobe',
      ['-v', 'error', '-show_entries', 'format=duration', '-of', 'default=noprint_wrappers=1:nokey=1', filePath],
      { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] },
    ).trim();
    const sec = Number(out);
    if (!Number.isNaN(sec) && sec > 0) return sec;
  } catch {
    // Fallback ignored
  }
  return null;
}

function syncSeekSafeVideo(src, dst, fps) {
  const stat = fs.statSync(src);
  const metaPath = `${dst}.proxy.json`;
  const sig = { srcSize: stat.size, srcMtimeMs: Math.round(stat.mtimeMs), fps, profile: 'h264-bf0-g10-crf18-v1' };
  if (fs.existsSync(dst) && fs.existsSync(metaPath)) {
    try {
      const prev = JSON.parse(fs.readFileSync(metaPath, 'utf8'));
      if (prev.srcSize === sig.srcSize && prev.srcMtimeMs === sig.srcMtimeMs && prev.fps === sig.fps) {
        return false;
      }
    } catch {
      // Regenerate
    }
  }
  try {
    execFileSync(
      'ffmpeg',
      [
        '-y', '-v', 'error', '-i', src,
        '-r', String(fps), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
        '-bf', '0', '-g', '10', '-keyint_min', '10', '-sc_threshold', '0',
        '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', dst,
      ],
      { stdio: 'ignore' },
    );
    fs.writeFileSync(metaPath, JSON.stringify(sig), 'utf8');
    return true;
  } catch {
    fs.copyFileSync(src, dst);
    return true;
  }
}

function resolveCaptionZone(shot, config) {
  const preset = String(config.preset || '').toLowerCase();
  const cap = String(config.captions || 'auto').toLowerCase();
  if (preset === 'deep-tutorial-16x9' || cap === 'none' || cap === 'off' || cap === 'false') {
    return 'suppressed';
  }
  const t = shot.type;
  if (['END_CREDITS', 'RADIAL_ROADMAP', 'PIP_SCREENCAST'].includes(t)) return 'suppressed';
  if (t === 'SPLIT' || t === 'CONTRARIAN_SPLIT') return 'seam';
  if (t === 'FACE') return 'host';
  return 'ui';
}

function median(arr) {
  if (!arr.length) return 0;
  const s = [...arr].sort((a, b) => a - b);
  const mid = Math.floor(s.length / 2);
  return s.length % 2 ? s[mid] : (s[mid - 1] + s[mid]) / 2;
}

function syncSfx() {
  fs.mkdirSync(publicSfxDir, { recursive: true });
  if (fs.existsSync(assetsSfxDir)) {
    for (const f of fs.readdirSync(assetsSfxDir)) {
      if (f.toLowerCase().endsWith('.wav')) {
        fs.copyFileSync(path.join(assetsSfxDir, f), path.join(publicSfxDir, f));
      }
    }
  }
  return fs
    .readdirSync(publicSfxDir)
    .filter((f) => f.toLowerCase().endsWith('.wav'))
    .map((f) => f.replace(/\.wav$/i, '').toLowerCase());
}

function main() {
  const args = process.argv.slice(2);
  let scriptArg = null;
  let timingArg = null;
  let outArg = null;
  let mediaDirArg = null;
  for (const a of args) {
    if (a.startsWith('--script=')) scriptArg = a.slice('--script='.length);
    else if (a.startsWith('--timing=')) timingArg = a.slice('--timing='.length);
    else if (a.startsWith('--out=')) outArg = a.slice('--out='.length);
    else if (a.startsWith('--media-dir=')) mediaDirArg = a.slice('--media-dir='.length);
  }

  const scriptPath = scriptArg
    ? path.resolve(rootDir, scriptArg)
    : path.join(rootDir, 'examples', 'short_tool_replace.md');
  const scriptDir = mediaDirArg ? path.resolve(rootDir, mediaDirArg) : path.dirname(scriptPath);
  const rawText = fs.readFileSync(scriptPath, 'utf8');
  const { config, body } = parseFrontmatter(rawText);
  const rawShots = parseScript(body);
  if (rawShots.length === 0) {
    throw new Error(`No shot directives found in ${scriptPath}`);
  }

  const presetNorm = String(config.preset || 'tool-replace').toLowerCase();
  const isLong = presetNorm === 'deep-tutorial-16x9';
  const width = isLong ? 1920 : 1080;
  const height = isLong ? 1080 : 1920;
  const fps = config.fps || 30;
  const captionsDisabled = isLong || ['none', 'off', 'false'].includes(String(config.captions || 'auto').toLowerCase());

  const bgmDisabled =
    String(config.bgm || '').toLowerCase() === 'none' ||
    String(config.bgm_file || '').toLowerCase() === 'none' ||
    Number(config.bgm_volume) <= 0;
  const activeBgmFile = bgmDisabled ? null : config.bgm_file;

  // Sync optional local media next to script
  fs.mkdirSync(publicMediaDir, { recursive: true });
  const available = {};
  const durationsSec = {};
  const wanted = [config.voice_file, activeBgmFile, config.face_file, config.screen_file].filter(Boolean);
  for (const fname of wanted) {
    const src = path.join(scriptDir, fname);
    if (fs.existsSync(src)) {
      const dst = path.join(publicMediaDir, fname);
      if (/\.(mp4|mov|webm|mkv)$/i.test(fname)) {
        syncSeekSafeVideo(src, dst, fps);
      } else {
        fs.copyFileSync(src, dst);
      }
      available[fname] = `media/${fname}`;
      const dur = probeDurationSeconds(dst);
      if (dur) durationsSec[fname] = Number(dur.toFixed(2));
    }
  }

  const sfxAvailable = syncSfx();
  const hasBundledFontsCss = fs.existsSync(path.join(publicDir, 'fonts', 'fonts.css'));

  const totalWords = rawShots.reduce((acc, s) => acc + Math.max(1, s.wordCount), 0);
  const voiceDurationSec = available[config.voice_file] ? durationsSec[config.voice_file] || null : null;
  const timingPath = timingArg ? path.resolve(rootDir, timingArg) : path.join(scriptDir, 'audio_timing.json');

  let timingSource = 'wpm_proportional';
  let totalDurationSec = Number(Math.max(12, (totalWords / (config.target_wpm || 174)) * 60 + 0.5).toFixed(2));
  if (voiceDurationSec) totalDurationSec = Number((voiceDurationSec + 0.4).toFixed(2));

  let totalFrames = Math.round(totalDurationSec * fps);
  const shotRanges = [];

  if (fs.existsSync(timingPath)) {
    try {
      const parsed = JSON.parse(fs.readFileSync(timingPath, 'utf8'));
      const list = parsed.shots || parsed.scenes || [];
      if (list.length === rawShots.length) {
        timingSource = 'audio_timing.json';
        const lastEnd = Number(list[list.length - 1].end_s || totalDurationSec);
        totalDurationSec = Number(Math.max(lastEnd, voiceDurationSec || 0).toFixed(2));
        totalFrames = Math.round(totalDurationSec * fps);
        let prev = 0;
        for (let i = 0; i < rawShots.length; i++) {
          const sf = i === 0 ? 0 : prev;
          const ef = i === rawShots.length - 1 ? totalFrames : Math.max(sf + 15, Math.round(Number(list[i].end_s) * fps));
          shotRanges.push({ startFrame: sf, endFrame: Math.min(totalFrames, ef) });
          prev = ef;
        }
      }
    } catch {
      // Fallback to proportional
    }
  }

  if (shotRanges.length === 0) {
    const minFrames = Math.round(fps * 1.4);
    const weights = rawShots.map((s) => Math.max(3, s.wordCount));
    const wSum = weights.reduce((a, b) => a + b, 0);
    const durs = weights.map((w) => Math.max(minFrames, Math.round((w / wSum) * totalFrames)));
    let diff = totalFrames - durs.reduce((a, b) => a + b, 0);
    let idx = durs.length - 1;
    let guard = 0;
    while (diff !== 0 && guard < 10000) {
      const step = diff > 0 ? 1 : -1;
      if (durs[idx] + step >= Math.round(fps * 1.2)) {
        durs[idx] += step;
        diff -= step;
      }
      idx = (idx - 1 + durs.length) % durs.length;
      guard++;
    }
    let cursor = 0;
    for (const d of durs) {
      shotRanges.push({ startFrame: cursor, endFrame: cursor + d });
      cursor += d;
    }
  }

  const shots = [];
  const captions = [];
  for (let i = 0; i < rawShots.length; i++) {
    const s = rawShots[i];
    const { startFrame, endFrame } = shotRanges[i];
    const durationFrames = Math.max(1, endFrame - startFrame);
    const captionZone = resolveCaptionZone(s, config);

    shots.push({
      id: s.id,
      index: i,
      beat: s.beat,
      type: s.type,
      props: s.props,
      narration: s.narration,
      wordCount: s.wordCount,
      startFrame,
      endFrame,
      durationFrames,
      startSec: Number((startFrame / fps).toFixed(2)),
      endSec: Number((endFrame / fps).toFixed(2)),
      captionZone,
    });

    if (!captionsDisabled && captionZone !== 'suppressed' && s.narration) {
      const chunks = chunkWords(s.narration);
      const cWeights = chunks.map((c) => Math.max(1, c.split(/\s+/).length));
      const cSum = cWeights.reduce((a, b) => a + b, 0);
      let cCur = startFrame;
      for (let j = 0; j < chunks.length; j++) {
        const cLen = j === chunks.length - 1 ? endFrame - cCur : Math.max(4, Math.round((cWeights[j] / cSum) * durationFrames));
        const cEnd = Math.min(endFrame, cCur + cLen);
        captions.push({ text: chunks[j], startFrame: cCur, endFrame: cEnd, zone: captionZone, shotId: s.id });
        cCur = cEnd;
      }
    }
  }

  const cutFrames = shots.slice(1).map((s) => s.startFrame);
  const shotDursSec = shots.map((s) => s.durationFrames / fps);
  const beatTotals = {};
  for (const s of shots) beatTotals[s.beat] = (beatTotals[s.beat] || 0) + s.durationFrames;
  const beatSharesPct = {};
  for (const [b, f] of Object.entries(beatTotals)) {
    beatSharesPct[b] = Number(((f / totalFrames) * 100).toFixed(1));
  }

  const timeline = {
    meta: {
      title: config.title,
      theme: config.theme,
      preset: presetNorm,
      width,
      height,
      fps,
      totalFrames,
      durationSec: totalDurationSec,
      voiceStartFrame: 0,
      bgmStartFrame: Math.max(0, Math.round((config.bgm_delay_s || 0) * fps)),
      voiceDurationSec,
      totalWords,
      effectiveWpm: Number(((totalWords / Math.max(1, totalDurationSec)) * 60).toFixed(1)),
      totalCuts: cutFrames.length,
      cutsPer10s: Number(((cutFrames.length / Math.max(1, totalDurationSec)) * 10).toFixed(2)),
      cutsFirst5s: cutFrames.filter((f) => f <= 5 * fps).length,
      minShotSec: Number(Math.min(...shotDursSec).toFixed(2)),
      medianShotSec: Number(median(shotDursSec).toFixed(2)),
      sub1sCuts: shotDursSec.filter((d) => d < 1.0).length,
      beatSharesPct,
      ctaMode: config.cta_mode,
      timingSource,
      captionSource: captionsDisabled ? 'none' : 'auto_chunks',
      faceObjectPosition: {
        split: config.face_split_pos,
        full: config.face_full_pos,
        cta: config.face_cta_pos,
      },
      volumes: {
        voice: config.voice_volume,
        bgm: config.bgm_volume,
        sfx: config.sfx_volume,
      },
      ...(config.hook_overlay
        ? {
            hookOverlay: {
              text: String(config.hook_overlay),
              ...(config.hook_overlay_kicker ? { kicker: String(config.hook_overlay_kicker) } : {}),
              ...(config.hook_overlay_s ? { durationSec: Number(config.hook_overlay_s) } : {}),
            },
          }
        : {}),
      ...(config.stakes_badge
        ? {
            stakesBadge: {
              text: String(config.stakes_badge),
              ...(config.stakes_badge_accent ? { accent: String(config.stakes_badge_accent) } : {}),
            },
          }
        : {}),
      ...(String(config.show_safe_zone_guides || '').toLowerCase() === 'true'
        ? { showSafeZoneGuides: true }
        : {}),
      ...(String(config.seamless_loop_transition || '').toLowerCase() === 'true'
        ? { seamlessLoopTransition: true }
        : {}),
      media: {
        voice: available[config.voice_file] || null,
        bgm: activeBgmFile ? available[activeBgmFile] || null : null,
        face: available[config.face_file] || null,
        screen: available[config.screen_file] || null,
        faceFile: config.face_file,
        screenFile: config.screen_file,
        available,
        durationsSec,
        sfxAvailable,
        hasBundledFontsCss,
      },
    },
    shots,
    captions,
  };

  fs.mkdirSync(generatedDir, { recursive: true });
  const outPath = outArg ? path.resolve(rootDir, outArg) : path.join(generatedDir, 'timeline.json');
  fs.mkdirSync(path.dirname(outPath), { recursive: true });
  fs.writeFileSync(outPath, JSON.stringify(timeline, null, 2), 'utf8');

  console.log(
    `[prepare] ${path.relative(rootDir, outPath)} | preset=${presetNorm} | ${width}x${height} @ ${fps}fps | ${totalDurationSec}s (${totalFrames}f) | ${totalWords}w (${timeline.meta.effectiveWpm} WPM) | ${cutFrames.length} cuts`,
  );
}

main();
