import test from 'node:test';
import assert from 'node:assert/strict';
import {
  TALLY_SAMPLES, SWEEP_POINTS, tokenName, tokens, computeFacts, series,
  manuscriptDigest, inject, problems, manuscriptProblems, stampProblems,
} from '../../tools/facts.mjs';

test('token names and computed facts cover the manuscript contract', () => {
  assert.equal(tokenName('hullPeakAt'), 'HULL_PEAK_AT');
  assert.equal(TALLY_SAMPLES, 400);
  assert.equal(SWEEP_POINTS, 1001);
  const facts = computeFacts();
  const map = tokens(facts);
  assert.ok(Object.keys(map).length > 40);
  assert.equal(map.FIXTURE_CASES, facts.fixtureCases);
  assert.equal(map.A_MODULE_COUNT, '24');
  assert.equal(map.CUBE_CORNERS, '4');
  // The paper uses the tagged software's citation even on an unreleased build.
  assert.equal(map.VERSION, '0.5.1');
  assert.equal(map.VERSION_DOI, '10.5281/zenodo.24511763');
  assert.equal(map.CONCEPT_DOI, '10.5281/zenodo.24508082');
  assert.ok(Object.values(map).every(v => typeof v === 'string' && v.length > 0));
});

test('series returns deterministic numeric sweep data', () => {
  const s = series();
  assert.equal(s.jitterbug.points.length, SWEEP_POINTS);
  assert.equal(s.jitterbug.stations.length, 3);
  assert.ok(s.jitterbug.peak.v > 0);
  assert.ok(s.jitterbug.shapes.length >= 4);
});

test('manuscript digest is a stable sha256 over the declared sources', () => {
  const first = manuscriptDigest();
  const second = manuscriptDigest();
  assert.match(first.digest, /^[0-9a-f]{64}$/);
  assert.equal(first.digest, second.digest);
  assert.ok(first.files >= 20);
});

test('inject and problems enforce marker freshness and typed-number rules', () => {
  const facts = { X: '42' };
  assert.equal(inject('value <!-- n:X -->1<!-- /n -->', facts), 'value <!-- n:X -->42<!-- /n -->');
  assert.equal(inject('unknown <!-- n:Y -->7<!-- /n -->', facts), 'unknown <!-- n:Y -->7<!-- /n -->');
  assert.deepEqual(problems('doc.md', 'value <!-- n:X -->42<!-- /n -->', facts), []);
  const stale = problems('doc.md', 'value <!-- n:X -->1<!-- /n -->', facts);
  assert.ok(stale.some(p => p.includes('reads 1, computes 42')));
  const unknown = problems('doc.md', '<!-- n:Y -->7<!-- /n -->', facts);
  assert.ok(unknown.some(p => p.includes('unknown fact')));
  const typed = problems('doc.md', 'A typed 17 and 3.50 result', facts);
  assert.ok(typed.some(p => p.includes('3.50')));
});

test('current manuscript and render stamp satisfy their gates', () => {
  assert.deepEqual(manuscriptProblems(), []);
  assert.deepEqual(stampProblems(), []);
});
