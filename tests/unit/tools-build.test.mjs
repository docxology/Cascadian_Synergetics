import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { PAGES, SPLICES, LINKS, splice, splicedPaths, standalone } from '../../tools/build.mjs';

const ROOT = join(import.meta.dirname, '../..');

test('page, splice and link registries are complete', () => {
  assert.deepEqual(PAGES.map(p => p.out), ['storybook/index.html', 'field-station/index.html']);
  assert.deepEqual(Object.keys(SPLICES), ['src/storybook.html', 'src/field-station.html']);
  for (const paths of Object.values(SPLICES)) {
    assert.ok(paths.includes('vendor/quadcraft/quadray.js'));
    assert.ok(paths.includes('lib/grove-geometry.js'));
  }
  assert.equal(Object.keys(LINKS).length, 2);
  for (const local of Object.values(LINKS)) assert.match(local, /^\.\.\/.+\/$/);
});

test('splice replaces marked blocks and rejects missing final newline', () => {
  const source = 'before /* ==== splice a.js ==== */\nold/* ==== end splice a.js ==== */ after';
  const out = splice(source, () => 'new line\n');
  assert.match(out, /\/\* ==== splice a\.js ==== \*\/\nnew line\n\/\* ==== end splice a\.js ==== \*\//);
  assert.equal(splicedPaths(out).join(), 'a.js');
  assert.throws(() => splice(source, () => 'no newline'), /must end with a newline/);
});

test('spliced paths match the declared sources on disk', () => {
  for (const [src, wanted] of Object.entries(SPLICES)) {
    const source = readFileSync(join(ROOT, src), 'utf8');
    assert.deepEqual(splicedPaths(source), wanted, src);
  }
});

test('standalone rewrites hosted links and wraps a document skeleton', () => {
  const source = `<style>body{margin:0}</style>\n<title>T</title><a href="${Object.keys(LINKS)[0]}">go</a><script>1</script>`;
  const page = standalone(source);
  assert.match(page, /^<!doctype html>\n<html lang="en">\n<head>/);
  assert.match(page, /<body>/);
  assert.ok(page.includes(Object.values(LINKS)[0]));
  assert.ok(!page.includes(Object.keys(LINKS)[0]));
  assert.ok(page.endsWith('</html>\n'));
  assert.throws(() => standalone('<div>no style</div>'), /Expected the page to open with its <style> block/);
});
