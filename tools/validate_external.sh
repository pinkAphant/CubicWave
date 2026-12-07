#!/usr/bin/env bash
# tools/validate_external.sh — independent external validation of out/*.glb.
#
# Validator : official Khronos glTF-Validator (Dart compiled to JS).
# Package   : gltf-validator (npm) — https://www.npmjs.com/package/gltf-validator
# Version   : 2.0.0-dev.3.10 (pinned below; latest release at time of setup).
#
# Authenticity verification performed before install:
#   - `npm view gltf-validator repository` -> git+https://github.com/KhronosGroup/glTF-Validator.git
#   - `npm view gltf-validator version`    -> 2.0.0-dev.3.10
#   - GitHub releases page confirms v2.0.0-dev.3.10 as an official release
#     (GPG-signed tag by maintainer lexaknyazev):
#     https://github.com/KhronosGroup/glTF-Validator/releases
#
# What this script does:
#   1. Installs gltf-validator@2.0.0-dev.3.10 into ./node_modules if missing.
#      `--no-save` keeps the repo free of package.json; node_modules/ and
#      package-lock.json are gitignored.
#   2. Validates EVERY out/*.glb with validator.validateBytes (maxIssues=1000,
#      nothing muted) and emits the complete JSON report per file.
#   3. Writes the complete output to out/validation_report.txt and echoes it.
#
# Exit codes: 0 = all files valid (0 errors); 1 = at least one validation
#             error; 2 = tool failure (crash / unreadable input).
#
# Requirements: node + npm on PATH. Read-only for out/*.glb.

set -euo pipefail
cd "$(dirname "$0")/.."

PKG="gltf-validator@2.0.0-dev.3.10"

if [ ! -d node_modules/gltf-validator ]; then
  echo "Installing ${PKG} locally (node_modules/ is gitignored)..." 1>&2
  npm install --no-save "${PKG}" 1>&2
fi

REPORT_OUT="${REPORT_OUT-out/validation_report.txt}"

run_validator() {
  node <<'EOF'
'use strict';
// Driver for tools/validate_external.sh (embedded; run from repo root).
// Validates every out/*.glb with the official Khronos glTF-Validator JS build
// and prints the complete report. Read-only with respect to out/*.glb.
const fs = require('fs');
const path = require('path');
const validator = require('gltf-validator');

const PINNED = '2.0.0-dev.3.10';
// In this build `version` is exported as a function; call it when needed and
// fall back to the installed package.json.
const runtimeVersion = typeof validator.version === 'function'
  ? String(validator.version())
  : (typeof validator.version === 'string'
      ? validator.version
      : require('gltf-validator/package.json').version);
const OUT_DIR = process.env.GLTF_DIR || 'out';
const SEP = '='.repeat(78);
const SEVERITY = ['Error', 'Warning', 'Information', 'Hint'];

const files = fs.readdirSync(OUT_DIR)
  .filter((f) => f.toLowerCase().endsWith('.glb'))
  .sort();

const lines = [];
const emit = (s) => lines.push(s);

(async () => {
  emit('Khronos glTF-Validator — external validation of out/*.glb');
  emit(`Package: gltf-validator (npm) | Validator version: ${runtimeVersion}`);
  if (runtimeVersion !== PINNED) {
    emit(`WARNING: installed validator version ${runtimeVersion} differs from the version pinned in tools/validate_external.sh (${PINNED}); this report reflects the INSTALLED version.`);
  }
  emit(`Node: ${process.version} | Run: ${new Date().toISOString()}`);
  emit(`Files found: ${files.length}`);
  emit('');

  const results = [];
  let toolFailures = 0;

  for (const f of files) {
    const rel = path.join(OUT_DIR, f);
    emit(SEP);
    emit(`FILE: ${rel}`);
    emit(SEP);
    try {
      const data = new Uint8Array(fs.readFileSync(rel));
      const report = await validator.validateBytes(data, { uri: rel, maxIssues: 1000 });
      const issues = report.issues || {};
      const msgs = Array.isArray(issues.messages) ? issues.messages : [];
      const countBySeverity = (n) => msgs.filter((m) => m.severity === n).length;
      const counts = {
        Error: issues.numErrors ?? countBySeverity(0),
        Warning: issues.numWarnings ?? countBySeverity(1),
        Information: issues.numInfos ?? countBySeverity(2),
        Hint: issues.numHints ?? countBySeverity(3),
      };
      const verdict = counts.Error === 0 ? 'VALID (no errors)' : 'INVALID (errors found)';
      emit(`Verdict: ${verdict} — ${counts.Error} error(s), ${counts.Warning} warning(s), ${counts.Information} information, ${counts.Hint} hint(s)`);
      if (issues.truncated) {
        emit('WARNING: issue list truncated at maxIssues=1000; not every issue is listed.');
      }
      emit('');
      emit('Complete validator report (JSON):');
      emit(JSON.stringify(report, null, 2));
      emit('');
      results.push({ file: rel, counts, truncated: !!issues.truncated });
    } catch (err) {
      toolFailures += 1;
      emit('VALIDATION CRASHED (validator could not process the file):');
      emit(String(err && err.stack ? err.stack : err));
      emit('');
      results.push({ file: rel, crashed: true, counts: { Error: 0, Warning: 0, Information: 0, Hint: 0 } });
    }
  }

  emit(SEP);
  emit('SUMMARY');
  emit(SEP);
  emit(`Validator: gltf-validator (npm) ${runtimeVersion} — Khronos glTF-Validator (github.com/KhronosGroup/glTF-Validator)`);
  let totalErrors = 0;
  for (const r of results) {
    const c = r.counts;
    totalErrors += c.Error;
    const verdict = r.crashed ? 'CRASHED' : (c.Error === 0 ? 'VALID' : 'INVALID');
    emit(`${r.file}: ${verdict} — ${c.Error} error(s), ${c.Warning} warning(s), ${c.Information} information, ${c.Hint} hint(s)${r.truncated ? ' [issue list truncated]' : ''}`);
  }
  emit('');
  emit(`Total: ${results.length} file(s), ${totalErrors} error(s), ${toolFailures} tool failure(s).`);
  emit('Overall: ' + (toolFailures > 0
    ? 'TOOL FAILURE — see crashed file(s) above.'
    : (totalErrors === 0 ? 'ALL FILES VALID (no errors).' : 'AT LEAST ONE FILE HAS ERRORS.')));

  const text = lines.join('\n') + '\n';
  const code = toolFailures > 0 ? 2 : (totalErrors > 0 ? 1 : 0);
  process.stdout.write(text, () => process.exit(code));
})().catch((e) => {
  const errText = lines.join('\n') + `\nFATAL: ${e && e.stack ? e.stack : String(e)}\n`;
  process.stdout.write(errText, () => process.exit(2));
});
EOF
}

if [ -n "$REPORT_OUT" ]; then
  run_validator 2>&1 | tee "$REPORT_OUT"
else
  run_validator 2>&1
fi
