// SPDX-License-Identifier: GPL-2.0-or-later
// Pure memory processing. No camera addresses, loader, firmware or file I/O.
#include "custom.h"
#include "color_table.h"

Word xc_window(const XcRecipe *r,Word w,Word h,Word mode){
    if(!xc_valid(r)||mode>XC_REVIEW)return 0;
    // View and half-press both derive their window afresh. Playback already has cropped pixels.
    return photo_size(w,h,(mode==XC_REVIEW||!r->mask)?ORIGINAL:r->ratio);
}
static int clip8(int n){return n<0?0:n>255?255:n;}
static int q10(int x){return (x+512)>>10;}
static int dot(const short *p,int r,int g,int b){
    return clip8(q10(p[0]*r+p[1]*g+p[2]*b));
}
static int mix(int a,int b,int k){return (a*(100-k)+b*k+50)/100;}
static void transform(Byte *p,const short *m,const short *c,const XcRecipe *r,Word *seed){
    int u=p[2]-128,v=p[3]-128;
    int du=q10(1436*v),dg=q10(-352*u-731*v),db=q10(1815*u);
    int sumU=0,sumV=0;
    for(int j=0;j<2;j++){
        int y=p[j],a=clip8(y+du),b=clip8(y+dg),d=clip8(y+db);
        int R=dot(m,a,b,d),G=dot(m+3,a,b,d),B=dot(m+6,a,b,d);
        int l=q10(306*R+601*G+117*B);
        sumU+=-173*R-339*G+512*B;
        sumV+=512*R-429*G-83*B;
        if(r->film>=8 && r->film<=10)l=xc_tone[r->film-8][l];
        l=mix(y,l,r->strength);
        l+=((l-128)*(r->contrast-5))/32;
        if(r->grain){
            *seed=*seed*1664525u+1013904223u;
            l+=(((int)(*seed>>24)-128)*r->grain)/64;
        }
        p[j]=(Byte)clip8(l);
    }
    int cb=(sumU+1024)>>11,cr=(sumV+1024)>>11;
    // ACROS uses a monochrome baseline in camera. Desaturate before blending.
    if(r->film==10)cb=cr=0;
    p[2]=(Byte)mix(p[2],clip8(128+q10(c[0]*cb+c[1]*cr)),r->strength);
    p[3]=(Byte)mix(p[3],clip8(128+q10(c[2]*cb+c[3]*cr)),r->strength);
}
Word xc_process(const XcRecipe *r,Byte *data,Word cap,Word w,Word h,Word pitch){
    if(!xc_valid(r))return 0;
    XcRecipe active=*r;
    Word id=active.film-1+(active.version==2?7:0);
    const short *m=xc_colors[id],*c=m+9;
    Word dim=photo_apply(data,cap,w,h,pitch,active.ratio);
    if(!dim)return 0;
    Word bytes=(dim&65535u)*(dim>>16)*2,seed=111;
    for(Word j=0;j<bytes;j+=4)transform(data+j,m,c,&active,&seed);
    return dim;
}
