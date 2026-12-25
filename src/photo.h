// SPDX-License-Identifier: GPL-2.0-or-later
#ifndef PHOTO_CORE_H
#define PHOTO_CORE_H
#include <stdint.h>
enum aspect { ORIGINAL, XPAN, FOUR_THREE, FIVE_FOUR, SEVENTEEN_SIX, CINEMA, SEVEN_SIX };
/* Packed w | h<<16. Zero means invalid input. */
uint32_t photo_size(unsigned w,unsigned h,unsigned aspect);
/* Full-range Y0 Y1 Cb Cr. In-place compact output, no padding. */
uint32_t photo_apply(uint8_t *pixels,unsigned capacity,unsigned width,unsigned height,
                     unsigned pitch,unsigned aspect);
#endif
