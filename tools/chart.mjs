// SPDX-License-Identifier: GPL-2.0-or-later
// Rebuild the README comparison from the embedded module, with no external images.
import {readFileSync, writeFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const file = path => new URL('../' + path, import.meta.url);
const html = readFileSync(file('index.html'), 'utf8');
const source = html.match(/const colors=\[(.+?)\]/)[1].split(',').map(c=>c.slice(1,-1));
const samples = [0,1,8,6,11,3,13,5,2,7,4,9,17,19,22,23].map(i=>source[i]);
const profiles = JSON.parse(readFileSync(file('src/profiles.json'), 'utf8'));
const encoded = html.match(/atob\('([A-Za-z0-9+/=]+)'\)/)[1];
const {instance} = await WebAssembly.instantiate(Buffer.from(encoded,'base64'));
const W = instance.exports, p = W.__heap_base.value;
W.memory.grow(1);
const pixels = new Uint8Array(W.memory.buffer, p, 32*8*4);
function grade(film) {
  for (let i=0; i<32*8; i++) {
    const color = samples[(i%32)>>1];
    assert.match(color,/^#[0-9a-f]{6}$/);
    pixels.set([...Buffer.from(color.slice(1),'hex'),255],i*4);
  }
  new Uint8Array(W.memory.buffer,W.recipe.value,8).set([film,0,0,100,0,0,5,2]);
  assert.equal(W.develop(p,32,8,0),32+(8<<16));
  return samples.map((_,i)=>'#'+Buffer.from(pixels.subarray(8*i,8*i+3)).toString('hex'));
}
const rows = [samples,...profiles.map((_,i)=>grade(i+1))];
assert.equal(new Set(rows.map(row=>row.join())).size,14);
// Keep profile order aligned with the selector. Abbreviate long names for phones.
const labels = ['INPUT', 'REALA ACE', 'Classic Neg.', 'Nostalgic Neg.', '800T', 'GR Positive', 'GR Negative', '5207',
  'ETERNA', 'Bleach Bypass', 'ACROS', 'Portra 400', 'Ektar 100', 'Gold 200'];
assert.equal(labels.length,rows.length);
const svg = [
  '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 810" width="1120" height="810">',
  '<title>MooChrome — synthetic input and thirteen v1.0.3 WebAssembly outputs</title>',
  '<desc>Sixteen matching samples per row. Strength 100%, contrast 0, grain 0.</desc>',
  '<rect width="1120" height="810" fill="#000"/>',
  '<g font-family="Helvetica Neue,Arial,sans-serif" font-size="26" font-weight="bold">'
];
for (let row=0;row<rows.length;row++) {
  const y = 28 + 53*row + (row?16:0);
  const ink = row ? '#f8f7ef' : '#ff995f';
  svg.push('<text x="30" y="'+(y+33)+'" fill="'+ink+'">'+labels[row]+'</text>');
  rows[row].forEach((color,col)=>svg.push('<rect x="'+(230+54*col)+'" y="'+y+'" width="51" height="49" fill="'+color+'"/>'));
}
svg.push('</g>','</svg>');
writeFileSync(file('docs/looks.svg'),svg.join('\n')+'\n');
