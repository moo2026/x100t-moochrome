// SPDX-License-Identifier: GPL-2.0-or-later
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';

const read = name => readFileSync(new URL('../' + name, import.meta.url), 'utf8');
const html = read('index.html');
const encoded = html.match(/atob\('([A-Za-z0-9+/=]+)'\)/)[1];
const {instance} = await WebAssembly.instantiate(Buffer.from(encoded, 'base64'));
const W = instance.exports;
const bank = W.banks.value, other = bank + 268;
const r = W.recipe.value, loaded = W.loaded.value, ptr = W.__heap_base.value;
const bytes = (start, length) => new Uint8Array(W.memory.buffer, start, length);
const dims = n => [n & 65535, n >>> 16];
const settings = (film, ratio, mask = 1) => bytes(r,8).set([film,ratio,mask,100,0,0,5,1]);
const sizes = [[4896,3264,1808,2080],[3456,2304,1280,1472],[2496,1664,920,1064]];
const ratios = [[3,2],[65,24],[4,3],[5,4],[17,6],[47,20],[7,6]];
for (const [w,h,wide,cinema] of sizes) {
  assert.deepEqual(dims(W.photo_size(w,h,1)), [w,wide]);
  assert.deepEqual(dims(W.photo_size(w,h,5)), [w,cinema]);
  for (const [id,[a,b]] of ratios.entries()) {
    const expected = w*b > h*a ? [Math.round(h*a/b/16)*16,h] : [w,Math.round(w*b/a/8)*8];
    assert.deepEqual(dims(W.photo_size(w,h,id)), expected);
    for (const mask of [0,1]) {
      settings(1,id,mask);
      for (const state of [0,1,0,2,1,0])
        assert.deepEqual(dims(W.xc_window(r,w,h,state)), mask && state!==2 ? expected : [w,h]);
    }
  }
}
assert.equal(W.photo_size(4895,3264,1),0);
assert.equal(W.photo_size(4896,3264,7),0);
console.log('PASS 21 crop sizes and 252 view, meter and review checks');

W.xc_reset(bank);
for (let i=1; i<=32; ++i) {
  settings(i%7+1,i%7);
  assert.equal(W.xc_put(bank,i,r),1);
}
for (let i=1; i<=32; ++i) {
  assert.equal(W.xc_get(bank,i,loaded),1);
  assert.equal(bytes(loaded,8)[0],i%7+1);
}
for (const slot of [0,33]) assert.equal(W.xc_put(bank,slot,r),0);
bytes(other,268).set(bytes(bank,268));
assert.equal(W.xc_put(other,32,0),1);
assert.equal(W.xc_get(other,32,loaded),0);
assert.equal(W.xc_choose(bank,other),2);
bytes(other,268)[20] ^= 1;
assert.equal(W.xc_choose(bank,other),1);
bytes(bank,268)[15] ^= 1;
assert.equal(W.xc_choose(bank,other),0);
console.log('PASS 32 slots, deletion, bounds, checksum rejection and fallback');

const w=144, h=96, image=Buffer.from(Array.from({length:w*h*4},(_,i)=>(i*31+(i>>5))&255));
W.memory.grow(1);
function processChart(film,mask,version=1) {
  bytes(ptr,image.length).set(image);
  settings(film,1,mask);
  bytes(r,8)[7]=version;
  const size = dims(W.develop(ptr,w,h,1));
  assert.deepEqual(size,[144,56]);
  return Buffer.from(bytes(ptr,144*56*4));
}
const looks = new Set();
for (let film=1;film<=7;film++) {
  const a=processChart(film,1);
  assert.deepEqual(a,processChart(film,0));
  looks.add(a.toString('base64'));
}
assert.equal(looks.size,7);
// Golden outputs from the previous release (4ff79b3), using the input above.
const golden=['2a0c70970c6d6221','45dcec5a008c0336','dd7c34a0bf5ee95f','74687413d40030da',
  '1977bfb03cd5bae0','bf87508541df069a','b979df53673c0548'];
const modern=new Set();
W.xc_reset(bank);
for(let film=1;film<=13;film++){
  const output=processChart(film,1,2);
  assert.deepEqual(processChart(film,0,2),output);
  modern.add(output.toString('base64'));
  if(film<=7){
    const old=processChart(film,1);
    assert.equal(createHash('sha256').update(old).digest('hex').slice(0,16),golden[film-1]);
    assert.equal(output.equals(old),film===1);
  }
  if(film===10)for(let j=0;j<output.length;j+=4){
    assert.equal(output[j],output[j+1]);assert.equal(output[j],output[j+2]);
  }
  settings(film,0);bytes(r,8)[7]=2;
  const gray=bytes(ptr,32*8*4);
  for(let i=0;i<256;i++)gray.set([i,i,i,255],i*4);
  assert.equal(W.develop(ptr,32,8,0),32+(8<<16));
  for(let j=0;j<gray.length;j+=4){
    assert.equal(gray[j],gray[j+1]);assert.equal(gray[j],gray[j+2]);
    if(j)assert.ok(gray[j]>=gray[j-4]);
  }
  assert.equal(W.xc_put(bank,film,r),1);
  assert.equal(W.xc_get(bank,film,loaded),1);
  assert.deepEqual(bytes(loaded,8),bytes(r,8));
}
assert.equal(modern.size,13);
for(const [version,film] of [[0,1],[1,8],[1,13],[2,0],[2,14],[3,1]]){
  settings(film,0);bytes(r,8)[7]=version;
  assert.equal(W.develop(ptr,w,h,0),0);
  assert.equal(W.xc_put(bank,1,r),0);
}
console.log('PASS 7 legacy pixel hashes, 13 distinct modern looks, neutral ramps, monochrome and version guards');

// Legacy XC01 with seven slots saved by the 4ff79b3 workbench.
const legacy=Buffer.alloc(268);
legacy.write('XC01');legacy.writeUInt32LE(7,4);
for(let i=0;i<7;i++)legacy.set([1+i,1,1,100,0,0,5,1],8+i*8);
legacy.set([190, 62, 106, 246],264);
bytes(bank,268).set(legacy);
assert.equal(W.xc_check(bank),1);
assert.equal(W.xc_get(bank,7,loaded),1);
assert.equal(bytes(loaded,8)[7],1);
settings(13,1);bytes(r,8)[7]=2;
assert.equal(W.xc_put(bank,32,r),1);
assert.equal(Buffer.from(bytes(bank,4)).toString(),'XC02');
assert.equal(W.xc_get(bank,7,loaded),1);
assert.equal(bytes(loaded,8)[7],1);
assert.equal(W.xc_get(bank,32,loaded),1);
assert.equal(bytes(loaded,8)[7],2);
console.log('PASS XC01 import and mixed-version XC02 storage');

const rows = file => read('data/'+file+'.csv').trim().split(/\r?\n/).slice(1).map(s=>s.split(','));
const batches = rows('batches'), labels = rows('looks');
const sum = (list,i) => list.reduce((n,row)=>n+Number(row[i]),0);
assert.equal(sum(batches,4),34);
assert.equal(sum(batches,6),26);
for (const [batch,ratio,x,y,count,match,comments] of batches) {
  assert.equal(match,count);
  assert.equal(+comments,batch==='C'?+count:0);
  assert.deepEqual(dims(W.photo_size(4896,3264,{'3:2':0,'65:24':1,'2.35:1':5}[ratio])), [+x,+y]);
}
assert.equal(sum(labels,4),sum(batches,6));
assert.equal(new Set(labels.map(l=>l[2])).size,14);
assert.ok(labels.every(l=>l[0]==='C' && l[3]==='Manual'));
for(const group of ['base','extended']) assert.equal(sum(labels.filter(l=>l[1]===group),4),13);
console.log('PASS aggregate consistency only (no camera files included)');
