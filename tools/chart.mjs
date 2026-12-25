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
  new Uint8Array(W.memory.buffer,W.recipe.value,8).set([film,0,0,100,0,0,5,1]);
  assert.equal(W.develop(p,32,8,0),32+(8<<16));
  return samples.map((_,i)=>'#'+Buffer.from(pixels.subarray(8*i,8*i+3)).toString('hex'));
}
const rows = [samples,...profiles.map((_,i)=>grade(i+1))];
assert.equal(new Set(rows.map(row=>row.join())).size,8);
const svg = [
  '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 524" width="1120" height="524">',
  '<title>MooChrome — input and seven WebAssembly outputs on a synthetic chart</title>',
  '<rect width="1120" height="524" fill="#161b19"/>',
  '<g font-family="system-ui,sans-serif" fill="#f3f1e6">',
  '<text x="32" y="49" font-size="30" font-weight="650">MooChrome</text>',
  '<text x="1088" y="46" text-anchor="end" fill="#bcc8bd" font-size="15" letter-spacing="2">X100T  /  SYNTHETIC COLOR STUDY</text>'
];
for (let row=0;row<rows.length;row++) {
  const y = 79 + 48*row + (row?10:0);
  const name = row ? profiles[row-1].name : 'INPUT';
  svg.push('<text x="32" y="'+(y+27)+'" font-size="17" fill="'+(row?'#f3f1e6':'#efc177')+'">'+name+'</text>');
  rows[row].forEach((color,col)=>svg.push('<rect x="'+(241+53*col)+'" y="'+y+'" width="50" height="44" fill="'+color+'"/>'));
}
svg.push('<text x="32" y="503" font-size="15" fill="#bcc8bd">Neutral base  /  Strength 100%  /  Contrast 0  /  Grain 0</text>','</g>','</svg>');
writeFileSync(file('docs/looks.svg'),svg.join('\n')+'\n');
