import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const libRoot = path.resolve(__dirname, '..');

function runPlanSfx(args) {
  const script = path.join(libRoot, 'scripts', 'plan-sfx.mjs');
  const res = spawnSync(process.execPath, [script, ...args], {
    cwd: libRoot,
    encoding: 'utf8',
    shell: false,
  });
  if (res.status !== 0) {
    throw new Error(`plan-sfx.mjs failed (${res.status}): ${res.stderr || res.stdout}`);
  }
  return res.stdout;
}

function main() {
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'viral-ai-sfx-smoke-'));
  try {
    const baseTimelinePath = path.join(libRoot, 'src', 'generated', 'timeline.json');
    const base = JSON.parse(fs.readFileSync(baseTimelinePath, 'utf8').replace(/^\uFEFF/, ''));

    // 1. Dry-voice mode preservation (bgm=null, volumes.bgm=0 -> 0 planned cues without --force-sfx)
    const dryVoiceIn = path.join(tmpDir, 'dry_voice.json');
    const dryVoiceOut = path.join(tmpDir, 'dry_voice_out.json');
    const dryTimeline = structuredClone(base);
    dryTimeline.meta.media.bgm = null;
    dryTimeline.meta.volumes.bgm = 0;
    dryTimeline.sfxCues = [];
    fs.writeFileSync(dryVoiceIn, JSON.stringify(dryTimeline, null, 2), 'utf8');

    const dryJson = JSON.parse(
      runPlanSfx(['--timeline', dryVoiceIn, '--out', dryVoiceOut, '--json']),
    );
    if (!dryJson.skippedDryVoice || dryJson.plannedCount !== 0) {
      throw new Error(`Expected dry-voice skip with 0 cues, got ${JSON.stringify(dryJson)}`);
    }

    // 2. --dry-run must NOT create output file
    const dryRunOut = path.join(tmpDir, 'should_not_exist.json');
    runPlanSfx(['--timeline', dryVoiceIn, '--out', dryRunOut, '--force-sfx', '--dry-run']);
    if (fs.existsSync(dryRunOut)) {
      throw new Error('--dry-run unexpectedly created output file.');
    }

    // 3. Full active placement + strict <= -12 dB headroom + non-stacking gap + idempotency
    const activeIn = path.join(tmpDir, 'active_in.json');
    const activeOut = path.join(tmpDir, 'active_out.json');
    const activeTl = structuredClone(base);
    activeTl.meta.hookOverlay = { kicker: '3-LAYER HOOK', text: 'Replace $60/mo apps', durationSec: 3.5 };
    activeTl.meta.stakesBadge = { text: '$0 BUDGET · 60S TEST', accent: '#3B82F6' };
    activeTl.meta.punchInMarkers = [
      { frame: 40, timeSec: 1.33, pauseMs: 320, triggerType: 'beat_pause', zoom: '1.12x', cueText: 'Stop' },
    ];
    fs.writeFileSync(activeIn, JSON.stringify(activeTl, null, 2), 'utf8');

    runPlanSfx(['--timeline', activeIn, '--out', activeOut, '--force-sfx']);
    const pass1Raw = fs.readFileSync(activeOut, 'utf8');
    runPlanSfx(['--timeline', activeOut, '--out', activeOut, '--force-sfx']);
    const pass2Raw = fs.readFileSync(activeOut, 'utf8');

    if (pass1Raw !== pass2Raw) {
      throw new Error('plan-sfx.mjs is NOT idempotent across repeated runs!');
    }

    const planned = JSON.parse(pass2Raw);
    const cues = planned.sfxCues || [];
    const baseSfxVol = planned.meta.volumes?.sfx ?? 0.35;

    if (cues.length < 4) {
      throw new Error(`Expected >= 4 planned SFX cues, got ${cues.length}`);
    }
    for (let i = 0; i < cues.length; i++) {
      const effLinear = baseSfxVol * (cues[i].gain ?? 1.0);
      if (effLinear > 0.252) {
        throw new Error(`SFX cue ${cues[i].id} exceeds -12 dB headroom (effective linear=${effLinear})`);
      }
      if (i > 0 && Math.abs(cues[i].frame - cues[i - 1].frame) < 8) {
        throw new Error(`SFX cues ${cues[i - 1].id} and ${cues[i].id} violate 8-frame min gap`);
      }
    }

    console.log(
      `[plan:sfx:smoke] PASS: dry-voice preserved, ${cues.length} cues <= -12 dB headroom, >=8f gap, byte-identical idempotency.`,
    );
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
}

main();
