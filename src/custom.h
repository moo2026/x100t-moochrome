// SPDX-License-Identifier: GPL-2.0-or-later
#ifndef XC_CUSTOM_H
#define XC_CUSTOM_H
#include <stdint.h>
#include "photo.h"
// XC02 stores version 1 (v0.9.8) or 2 (v1.0.3). XC01 contains only version 1. The ratio uses photo.h, never the upstream menu index.
typedef uint8_t Byte;
typedef uint32_t Word;
typedef struct {
    Byte film, ratio, mask, strength, grain, quality, contrast, version;
} XcRecipe; // film 1..7 or 1..13 in DISPLAY order, contrast 0..10 centred on 5
typedef struct {Byte magic[4],generation[4];XcRecipe slot[32];Byte crc[4];} XcBank;
_Static_assert(sizeof(XcBank)==268, "recipe bank size");
enum XcMode { XC_VIEW, XC_METER, XC_REVIEW };
int xc_valid(const XcRecipe *r);
Word xc_window(const XcRecipe *r,Word w,Word h,Word mode);
Word xc_process(const XcRecipe *r,Byte *data,Word cap,Word w,Word h,Word pitch);
int xc_check(const XcBank *b);
int xc_choose(const XcBank *a,const XcBank *b);
int xc_put(XcBank *b,Word slot,const XcRecipe *r);
int xc_get(const XcBank *b,Word slot,XcRecipe *r);
void xc_reset(XcBank *b);
#endif
