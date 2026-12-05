# gauge.py - fuel gauge for a 240x240 round display (lvgl_micropython, LVGL 9)
#
# Files needed on the board's filesystem (same folder as this file):
#   gauge_dial.rgb565  - 240x240 dial, raw RGB565 (no decoding, 113 KB)
#   gauge_needle.png   - 25x120 needle with transparency (PNG, decoded by LVGL)

import lvgl as lv

_DIAL_W = 240
_DIAL_H = 240
_NEEDLE_X = 108   # needle image position, so its pivot sits on the screen centre
_NEEDLE_Y = 24
_PIVOT_X = 12     # pivot (hub centre) inside the needle image
_PIVOT_Y = 96
_ANGLE_E = -900   # LVGL rotation is in 0.1 degree steps, clockwise
_ANGLE_F = 900


def _read(path):
    # Allocate the exact size once and read into it. f.read() grows its
    # buffer step by step and briefly needs about twice the memory.
    import os, gc
    gc.collect()
    buf = bytearray(os.stat(path)[6])
    with open(path, 'rb') as f:
        f.readinto(buf)
    return buf


class FuelGauge:
    def __init__(self, parent=None, path=''):
        if parent is None:
            parent = lv.screen_active()
        parent.set_style_bg_color(lv.color_hex(0x000000), 0)

        # Keep references to the bytes: LVGL reads them directly, so they
        # must not be garbage-collected while the images are on screen.
        self._dial_data = _read(path + 'gauge_dial.rgb565')
        self._dial_dsc = lv.image_dsc_t({
            'header': {
                'magic': lv.IMAGE_HEADER_MAGIC,
                'cf': lv.COLOR_FORMAT.RGB565,
                'w': _DIAL_W,
                'h': _DIAL_H,
                'stride': _DIAL_W * 2,
            },
            'data_size': len(self._dial_data),
            'data': self._dial_data,
        })

        self._needle_data = _read(path + 'gauge_needle.png')
        self._needle_dsc = lv.image_dsc_t({
            'data_size': len(self._needle_data),
            'data': self._needle_data,
        })

        self.dial = lv.image(parent)
        self.dial.set_src(self._dial_dsc)
        self.dial.set_pos(0, 0)

        self.needle = lv.image(parent)
        self.needle.set_src(self._needle_dsc)
        self.needle.set_pos(_NEEDLE_X, _NEEDLE_Y)
        self.needle.set_pivot(_PIVOT_X, _PIVOT_Y)

        self.set_level(0.0)

    def set_level(self, level):
        """level: 0.0 = Empty ... 1.0 = Full"""
        level = min(max(level, 0.0), 1.0)
        self.needle.set_rotation(int(_ANGLE_E + (_ANGLE_F - _ANGLE_E) * level))
