// SPDX-License-Identifier: GPL-2.0-or-later
// Browser interface. Scratch storage is outside the stack, owned by the WebAssembly instance.
#include "custom.h"
XcRecipe recipe,loaded;
XcBank banks[3];
static Byte sat(int x){return x<0?0:x>255?255:x;}
Word develop(Byte *pixels,Word w,Word h,Word crop){
    if(!pixels||w<16||h<8||w>4896||h>3264||(w&1)||!xc_valid(&recipe))return 0;
    XcRecipe local=recipe;
    if(!crop)local.ratio=ORIGINAL;
    for(Word i=0;i<w*h;i+=2){
        Byte *p=pixels+4*i;
        int a=p[0]+p[4],b=p[1]+p[5],c=p[2]+p[6];
        Byte *q=pixels+2*i;
        q[0]=(306*p[0]+601*p[1]+117*p[2]+512)>>10;
        q[1]=(306*p[4]+601*p[5]+117*p[6]+512)>>10;
        q[2]=sat(128+((-173*a-339*b+512*c+1024)>>11));
        q[3]=sat(128+((512*a-429*b-83*c+1024)>>11));
    }
    Word size=xc_process(&local,pixels,w*h*2,w,h,w*2);
    for(Word j=(size&65535)*(size>>16);j;j-=2){
        Byte *q=pixels+(j-2)*2;
        int y0=q[0],y1=q[1],u=q[2]-128,v=q[3]-128;
        for(int k=0;k<2;k++){
            Byte *d=pixels+4*(j-2+k);
            int y=k?y1:y0;
            d[0]=sat(y+((1436*v+512)>>10));
            d[1]=sat(y+((-352*u-731*v+512)>>10));
            d[2]=sat(y+((1815*u+512)>>10));d[3]=255;
        }
    }
    return size;
}
