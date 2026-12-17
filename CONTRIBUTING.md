# Contributing to Viral AI Video Skill

Thank you for helping make **Viral AI Video Skill** faster, clearer, and more reliable for solo general-audience AI creators.

---

## 1. Quick Environment Verification

Before opening a pull request, run the 1-command cold-start health checker from the repository root:

```powershell
python scripts/doctor.py --strict
```

If `library/node_modules` is not installed yet:

```powershell
Set-Location library
npm install --no-audit --no-fund
```

---

## 2. Required Automated Checks Before Submitting a PR

Every contribution must pass all three quality gates with exit code `0`:

1. **Python CLI Regression Suite:**
   ```powershell
   python -m unittest discover -s scripts -p "test_*.py" -v
   ```
2. **Remotion Library QA Suite (`tsc --noEmit`, `audit:all`, `apply:cuts`, `plan:sfx`, `9:16` & `16:9` smoke renders):**
   ```powershell
   Set-Location library
   npm run qa:suite
   ```
3. **Launch Readiness Smoke Check:**
   ```powershell
   python scripts/full_check.py library/examples/long_deep_tutorial.md --strict
   ```

---

## 3. Strict Editorial, Privacy & Zero-Leak Standards

1. **100% Original & Anonymized Copy:** Never include third-party creator names, channel handles, copyrighted brand logos, or scraped video IDs anywhere in `SKILL.md`, `README.md`, `references/`, `scripts/`, or `library/`. Use anonymized editorial archetypes and generic tool descriptions.
2. **Zero Hardcoded Local Paths:** All CLI scripts and examples must use relative paths or CLI flags — never machine-specific user directories.
3. **Zero External Dependencies in `scripts/`:** Core Python CLIs should run on Python `3.10+` standard library (with `ffmpeg` / `numpy` / `faster-whisper` cleanly optional where noted).
4. **Keep `SKILL.md` Lean:** Follow the Open Agent Skills progressive-disclosure pattern — place deep reference tables inside `references/` and link to them cleanly from `SKILL.md` and `README.md`.
5. **No Rendered Media Bloat:** Never commit `.mp4`, `.wav`, `node_modules/`, `.venv/`, or temporary `out/` artifacts (enforced by `.gitignore`).
