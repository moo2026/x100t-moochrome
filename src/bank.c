// SPDX-License-Identifier: GPL-2.0-or-later
// Callers own both snapshots. Commit the next generation to the inactive file.
#include "custom.h"
static Word read32(const Byte *p){
    return p[0]|((Word)p[1]<<8)|((Word)p[2]<<16)|((Word)p[3]<<24);
}
static void write32(Byte *p,Word x){
    for(Word i=0;i<4;i++)p[i]=(Byte)(x>>(8*i));
}
static Word crc(const XcBank *b){
    Word c=~0u;
    const Byte *p=(const Byte *)b;
    for(Word j=0;j<sizeof(*b)-4;j++){
        c^=p[j];
        for(int i=0;i<8;i++)c=(c>>1)^((0u-(c&1u))&0xedb88320u);
    }
    return ~c;
}
int xc_valid(const XcRecipe *r){
    return r && r->version==1 && r->film>=1 && r->film<=7 && r->ratio<=SEVEN_SIX
        && r->mask<2 && r->strength<=100 && r->grain<=8 && r->quality<=2 && r->contrast<=10;
}
void xc_reset(XcBank *b){
    if(!b)return;
    for(Word i=0;i<sizeof(*b);i++)((Byte *)b)[i]=0;
    write32(b->magic,0x31304358u);
    write32(b->crc,crc(b));
}
int xc_check(const XcBank *b){
    if(!b||read32(b->magic)!=0x31304358u||read32(b->crc)!=crc(b))return 0;
    for(int i=0;i<32;i++){
        const XcRecipe *r=b->slot+i;
        if(r->film){if(!xc_valid(r))return 0;}
        else for(Word j=0;j<sizeof(*r);j++)if(((const Byte *)r)[j])return 0;
    }
    return 1;
}
int xc_choose(const XcBank *a,const XcBank *b){
    int left=xc_check(a),right=xc_check(b);
    if(!left)return right?2:0;
    if(!right)return 1;
    Word gap=read32(b->generation)-read32(a->generation);
    return gap&&gap<0x80000000u?2:1;
}
int xc_put(XcBank *b,Word slot,const XcRecipe *r){
    if(!slot||slot>32||!xc_check(b)||(r&&!xc_valid(r)))return 0;
    XcRecipe *to=b->slot+slot-1;
    if(r)*to=*r;
    else for(Word j=0;j<sizeof(*to);j++)((Byte *)to)[j]=0;
    write32(b->generation,read32(b->generation)+1);
    write32(b->crc,crc(b));
    return 1;
}
int xc_get(const XcBank *b,Word slot,XcRecipe *r){
    if(!slot||slot>32||!r||!xc_check(b)||!b->slot[slot-1].film)return 0;
    *r=b->slot[slot-1];return 1;
}
