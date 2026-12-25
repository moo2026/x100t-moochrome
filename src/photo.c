// SPDX-License-Identifier: GPL-2.0-or-later
#include "photo.h"

/* Only used once per frame. For these ratios n <= 636480 and 1 <= d <= 65. */
static unsigned ratio_div(unsigned n, unsigned d){
    unsigned q=0;
    for(int bit=19;bit>=0;--bit){
        if(n>=(d<<bit)){
            n-=d<<bit;
            q|=1u<<bit;
        }
    }
    return q;
}
/* M78 shape alignment, with bounded 32-bit intermediates for this ratio set.
   Equivalent to the upstream bounds for the three 3:2 primary frame sizes. */
uint32_t photo_size(unsigned w,unsigned h,unsigned ratio){
    static const uint8_t sizes[][2]={{0,0},{65,24},{4,3},{5,4},{17,6},{47,20},{7,6}};
    if(ratio>SEVEN_SIX || w<16 || w>4896 || (w&1) || h<8 || h>4896) return 0;
    unsigned a=sizes[ratio][0], b=sizes[ratio][1], x=w, y=h;
    if(ratio!=ORIGINAL){
        if(w*b>h*a){
            x=((ratio_div(h*a*2,b)+16)/32)*16;
            if(x>w) x=w&~15u;
        }else{
            y=((ratio_div(w*b*2,a)+8)/16)*8;
            if(y>h) y=h&~7u;
        }
    }
    return x&&y ? x|(y<<16) : 0;
}

uint32_t photo_apply(uint8_t *p,unsigned cap,unsigned w,unsigned h,unsigned pitch,unsigned ratio){
    uint32_t size=photo_size(w,h,ratio);
    if(!size || !p || pitch<w*2 || pitch>65536 ||
       (h-1)*pitch+w*2>cap || (uintptr_t)p>UINTPTR_MAX-cap) return 0;
    unsigned x=size&65535u,y=size>>16,left=((w-x)/2)&~1u,top=(h-y)/2;
    // The compact destination never starts after the source. Copy forward.
    for(unsigned row=0;row<y;++row){
        const uint8_t *src=p+(top+row)*pitch+2*left;
        uint8_t *dst=p+row*x*2;
        for(unsigned i=0;i<x*2;i++)dst[i]=src[i];
    }
    return size;
}
