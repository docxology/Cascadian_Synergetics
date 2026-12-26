import test from 'node:test';
import assert from 'node:assert/strict';
import { blobId, readLock, checkLocal } from '../../tools/vendor.mjs';

test('blobId is the git blob sha1 of the bytes', () => {
  assert.equal(blobId(Buffer.from('hello\n')), 'ce013625030ba8dba906f756967f9e9ca394464a');
  assert.equal(blobId(Buffer.from('')), 'e69de29bb2d1d6434b8b29ae775ad8c2e48c5391');
  assert.notEqual(blobId(Buffer.from('a')), blobId(Buffer.from('b')));
});

test('lock names real upstream sources and every locked blob matches the checkout', () => {
  const lock = readLock();
  assert.ok(Array.isArray(lock.sources));
  assert.ok(lock.sources.length >= 2);
  for (const source of lock.sources) {
    assert.match(source.name, /^[a-z]+$/);
    assert.match(source.repository, /^https:\/\/github\.com\//);
    assert.match(source.commit, /^[0-9a-f]{40}$/);
    assert.ok(source.files.length > 0);
  }
  const results = checkLocal(lock);
  assert.ok(results.length > 0);
  const bad = results.filter(r => !r.ok);
  assert.deepEqual(bad, []);
});

test('checkLocal reports both mismatched hashes and missing files', () => {
  const lock = { sources: [{ name: 'x', repository: 'https://github.com/o/x', commit: 'a'.repeat(40), files: [
    { to: 'package.json', path: 'package.json', blob: '0'.repeat(40) },
    { to: 'does-not-exist.yes', path: 'missing', blob: '1'.repeat(40) },
  ] }] };
  const results = checkLocal(lock);
  assert.equal(results.length, 2);
  assert.ok(results[0].msg.includes('lock says'));
  assert.ok(results[1].msg.includes('missing'));
  assert.ok(results.every(r => r.ok === false));
});
