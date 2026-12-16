import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const rootDir = path.resolve(__dirname, '..');

const args = process.argv.slice(2);
const videoArg = args.find((a) => !a.startsWith('--')) || 'out/short.mp4';
const outArg = args.find((a) => a.startsWith('--out='))?.slice('--out='.length) || 'out/qa_contact_sheet.jpg';
const videoPath = path.resolve(rootDir, videoArg);
const sheetPath = path.resolve(rootDir, outArg);

if (!fs.existsSync(videoPath)) {
  console.error(`[qa:sheet] Video not found: ${videoPath}. Run 'npm run render' first.`);
  process.exit(1);
}

fs.mkdirSync(path.dirname(sheetPath), { recursive: true });
execFileSync(
  'ffmpeg',
  ['-y', '-v', 'error', '-i', videoPath, '-vf', 'fps=0.25,scale=360:-1,tile=4x3', sheetPath],
  { stdio: 'inherit' },
);
console.log(`[qa:sheet] Generated ${path.relative(rootDir, sheetPath)}`);
