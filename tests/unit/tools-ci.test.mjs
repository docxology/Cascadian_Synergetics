import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import test from 'node:test';
import { fileURLToPath } from 'node:url';

const cli = fileURLToPath(new URL('../../tools/ci.mjs', import.meta.url));

test('clean-commit CI rejects missing or blank options before invoking Git', () => {
  for (const [option, args] of [
    ['--rev', ['--rev']],
    ['--rev', ['--rev', '']],
    ['--rev', ['--rev', '--receipt-dir', 'receipts']],
    ['--receipt-dir', ['--receipt-dir']],
    ['--receipt-dir', ['--receipt-dir', '  ']],
  ]) {
    const result = spawnSync(process.execPath, [cli, ...args], {
      encoding: 'utf8',
      env: { ...process.env, PATH: '' },
    });
    const context = JSON.stringify(args);
    assert.ifError(result.error);
    assert.equal(result.status, 2, context);
    assert.equal(result.stdout, '', context);
    assert.ok(result.stderr.includes(option), context);
    assert.match(result.stderr, /Usage: node tools\/ci\.mjs/, context);
  }
});
