import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const libRoot = path.resolve(__dirname, '..');
const remotionCli = path.join(libRoot, 'node_modules', '@remotion', 'cli', 'remotion-cli.js');

function assertIncludes(fileRel, tokens) {
  const full = path.join(libRoot, fileRel);
  const text = fs.readFileSync(full, 'utf8');
  for (const tok of tokens) {
    if (!text.includes(tok)) {
      throw new Error(`Missing expected symbol "${tok}" in ${fileRel}`);
    }
  }
}

function renderStill(compId, frame, outPath) {
  const res = spawnSync(
    process.execPath,
    [remotionCli, 'still', 'src/index.ts', compId, outPath, `--frame=${frame}`, '--overwrite'],
    { cwd: libRoot, stdio: 'inherit', shell: false },
  );
  if (res.status !== 0) {
    throw new Error(`remotion still failed for ${compId} (exit=${res.status})`);
  }
  const stat = fs.statSync(outPath);
  if (stat.size < 10_000) {
    throw new Error(`Rendered still ${outPath} is unexpectedly small (${stat.size} bytes)`);
  }
  return stat.size;
}

function main() {
  console.log('[showcase:smoke] 1/3 Verifying exports & Root registrations...');
  assertIncludes('src/components/index.ts', ['ResourceDropCard', 'PlatformSafeZoneOverlay']);
  assertIncludes('src/presets/index.ts', ['ShowcaseReel', 'ShowcaseReel16x9']);
  assertIncludes('src/Root.tsx', ['id="ShowcaseReel"', 'id="ShowcaseReel16x9"']);
  assertIncludes('src/presets/BasePresetRenderer.tsx', ["case 'RESOURCE_DROP':", "case 'PLATFORM_SAFE_ZONE':"]);

  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'viral-ai-showcase-smoke-'));
  try {
    console.log('[showcase:smoke] 2/3 Rendering ShowcaseReel (9:16) still...');
    const s916 = renderStill('ShowcaseReel', 42, path.join(tmpDir, 'showcase_9x16.png'));

    console.log('[showcase:smoke] 3/3 Rendering ShowcaseReel16x9 (16:9) still...');
    const s169 = renderStill('ShowcaseReel16x9', 24, path.join(tmpDir, 'showcase_16x9.png'));

    console.log(
      `[showcase:smoke] PASS: ShowcaseReel (9:16 ${(s916 / 1024).toFixed(1)} KB) + ShowcaseReel16x9 (16:9 ${(s169 / 1024).toFixed(1)} KB) + ResourceDropCard + PlatformSafeZoneOverlay verified.`,
    );
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
}

main();
