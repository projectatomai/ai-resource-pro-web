import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { installOutro } from './outro-adapter.js';
test('browser adapter embeds the unmodified production animation',()=>{
  const raw=readFileSync(new URL('./outro-logo.js',import.meta.url),'utf8');
  const adapter=readFileSync(new URL('./outro-adapter.js',import.meta.url),'utf8');
  assert.equal(adapter,'export function installOutro(THREE, tl, DURATION) {\n'+raw+'\n}\n');
  assert.equal(typeof installOutro,'function');
  assert.ok(raw.includes('tl.eventCallback("onUpdate", draw)'));
  assert.ok(raw.includes('THREE.ExtrudeGeometry'));
});
