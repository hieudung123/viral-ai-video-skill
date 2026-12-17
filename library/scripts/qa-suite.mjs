import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const libRoot = path.resolve(__dirname, '..');
const tscJs = path.join(libRoot, 'node_modules', 'typescript', 'bin', 'tsc');

const CHECKS = [
  { name: 'tsc --noEmit', cmd: process.execPath, args: [tscJs, '--noEmit'] },
  { name: 'audit:all (6/6 --strict)', cmd: process.execPath, args: [path.join(libRoot, 'scripts', 'audit-all.mjs')] },
  { name: 'apply:cuts smoke (idempotent)', cmd: process.execPath, args: [path.join(libRoot, 'scripts', 'apply-cut-plan-smoke.mjs')] },
  { name: 'plan:sfx smoke (idempotent)', cmd: process.execPath, args: [path.join(libRoot, 'scripts', 'plan-sfx-smoke.mjs')] },
  { name: 'e2e:smoke (9:16 3s MP4)', cmd: process.execPath, args: [path.join(libRoot, 'scripts', 'e2e-smoke.mjs')] },
  { name: 'e2e:smoke:long (16:9 3s MP4)', cmd: process.execPath, args: [path.join(libRoot, 'scripts', 'e2e-long-smoke.mjs')] },
  { name: 'showcase:smoke (9:16 + 16:9)', cmd: process.execPath, args: [path.join(libRoot, 'scripts', 'showcase-smoke.mjs')] },
  { name: 'savings-receipt:smoke (9:16+16:9)', cmd: process.execPath, args: [path.join(libRoot, 'scripts', 'savings-receipt-smoke.mjs')] },
];

function main() {
  const results = [];
  let failed = false;

  for (const check of CHECKS) {
    console.log(`\n=== [qa:suite] Running: ${check.name} ===`);
    const t0 = Date.now();
    const res = spawnSync(check.cmd, check.args, {
      cwd: libRoot,
      stdio: 'inherit',
      shell: false,
    });
    const sec = ((Date.now() - t0) / 1000).toFixed(1);
    const ok = res.status === 0;
    results.push({ name: check.name, ok, sec, code: res.status ?? 1 });
    if (!ok) {
      failed = true;
      break;
    }
  }

  console.log('\n=== [qa:suite] Summary ===');
  console.log(`${'Check'.padEnd(32)} | ${'Status'.padEnd(6)} | Time`);
  console.log(`${'-'.repeat(32)}-+-${'-'.repeat(6)}-+-${'-'.repeat(8)}`);
  for (const r of results) {
    console.log(`${r.name.padEnd(32)} | ${(r.ok ? 'PASS' : 'FAIL').padEnd(6)} | ${r.sec}s`);
  }

  if (failed) {
    console.error('\n[qa:suite] FAILED — see failing step above.');
    process.exit(1);
  }
  console.log(`\n[qa:suite] ALL ${results.length}/${CHECKS.length} CHECKS PASSED.`);
}

main();
