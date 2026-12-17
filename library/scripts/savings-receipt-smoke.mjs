import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync, spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const libRoot = path.resolve(__dirname, '..');
const remotionCli = path.join(libRoot, 'node_modules', '@remotion', 'cli', 'remotion-cli.js');

function assertIncludes(fileRel, tokens) {
  const full = path.join(libRoot, fileRel);
  const text = fs.readFileSync(full, 'utf8');
  for (const tok of tokens) {
    if (!text.includes(tok)) {
      throw new Error(`Missing expected token "${tok}" in ${fileRel}`);
    }
  }
}

function assertNoLeaks(fileRel) {
  const full = path.join(libRoot, fileRel);
  const text = fs.readFileSync(full, 'utf8').toLowerCase();
  const forbidden = ['100' + 'x', 'fpt ' + 'shop', 'ai-shorts-' + 'reverse'];
  for (const term of forbidden) {
    if (text.includes(term)) {
      throw new Error(`Forbidden workspace/brand token "${term}" detected in ${fileRel}`);
    }
  }
}

function renderAndVerifyStill(compId, frame, outPath, expectedW, expectedH) {
  const res = spawnSync(
    process.execPath,
    [remotionCli, 'still', 'src/index.ts', compId, outPath, `--frame=${frame}`, '--timeout=120000', '--overwrite'],
    { cwd: libRoot, stdio: 'inherit', shell: false },
  );
  if (res.status !== 0) {
    throw new Error(`remotion still failed for ${compId} @ frame ${frame} (exit=${res.status})`);
  }
  const stat = fs.statSync(outPath);
  if (stat.size < 10_000) {
    throw new Error(`Rendered still ${outPath} is unexpectedly small (${stat.size} bytes)`);
  }

  const probeJson = execFileSync(
    'ffprobe',
    ['-v', 'error', '-show_entries', 'stream=width,height', '-of', 'json', outPath],
    { encoding: 'utf8' },
  );
  const parsed = JSON.parse(probeJson);
  const stream = (parsed.streams || [])[0];
  if (!stream || stream.width !== expectedW || stream.height !== expectedH) {
    throw new Error(`Expected ${expectedW}x${expectedH} for ${compId}, got ${JSON.stringify(stream)}`);
  }
  return stat.size;
}

function main() {
  console.log('[savings-receipt:smoke] 1/3 Verifying PricingSavingsReceipt registration & leak hygiene...');
  assertIncludes('src/components/index.ts', ['PricingSavingsReceipt']);
  assertIncludes('src/core/types.ts', ["'SAVINGS_RECEIPT'"]);
  assertIncludes('src/presets/BasePresetRenderer.tsx', ["case 'SAVINGS_RECEIPT':", 'PricingSavingsReceipt']);
  assertIncludes('src/presets/ShowcaseReel.tsx', ['PricingSavingsReceipt']);
  assertIncludes('src/presets/ShowcaseReel16x9.tsx', ['PricingSavingsReceipt']);
  assertIncludes('README.md', ['PricingSavingsReceipt', 'SAVINGS_RECEIPT']);
  assertNoLeaks('src/components/PricingSavingsReceipt.tsx');

  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'viral-ai-savings-receipt-'));
  try {
    console.log('[savings-receipt:smoke] 2/3 Rendering 9:16 PricingSavingsReceipt frame (ShowcaseReel f490)...');
    const s916 = renderAndVerifyStill(
      'ShowcaseReel',
      490,
      path.join(tmpDir, 'savings_receipt_9x16.png'),
      1080,
      1920,
    );

    console.log('[savings-receipt:smoke] 3/3 Rendering 16:9 PricingSavingsReceipt dark-mode frame (ShowcaseReel16x9 f310)...');
    const s169 = renderAndVerifyStill(
      'ShowcaseReel16x9',
      310,
      path.join(tmpDir, 'savings_receipt_16x9.png'),
      1920,
      1080,
    );

    console.log(
      `[savings-receipt:smoke] PASS: 9:16 (${(s916 / 1024).toFixed(1)} KB, 1080x1920) + 16:9 (${(s169 / 1024).toFixed(1)} KB, 1920x1080) verified.`,
    );
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
}

main();
