# main.py - ESP32-S3 + GC9A01 (240x240) fuel gauge demo for lvgl_micropython
#
# Pins set for your wiring (SCK 9, MOSI 11, CS 6, DC 7, RST 5).
#
# ESCAPE HATCH: hold the BOOT button during the first 2 seconds after reset
# (press it just AFTER releasing RESET) and the gauge won't start, leaving a
# normal >>> prompt. Ctrl-C in Thonny's Shell also stops it at any time.

import machine

# lvgl_micropython can't survive a soft reboot (Thonny Stop/Run, Ctrl-D) once
# the SPI bus has been created: its pointer goes stale. We note in RTC memory
# (which survives a soft reboot) when the bus is in use; if a soft reboot
# happens after that, we do a clean hard reset instead.
_rtc = machine.RTC()
if machine.reset_cause() != machine.SOFT_RESET:
    _rtc.memory(b'')                  # real reset: everything is clean
elif _rtc.memory() == b'bus':
    _rtc.memory(b'')
    print('Soft reboot after display use: doing a hard reset')
    machine.reset()

import time

_boot_btn = machine.Pin(0, machine.Pin.IN, machine.Pin.PULL_UP)
print('Gauge starts in 2 s - hold BOOT or press Ctrl-C to skip')
_skip = False
for _ in range(20):
    if _boot_btn.value() == 0:
        _skip = True
        break
    time.sleep_ms(100)

if _skip:
    print('BOOT held: gauge not started')
else:
    from micropython import const
    import lcd_bus

    _WIDTH = const(240)
    _HEIGHT = const(240)

    _HOST = const(1)       # SPI2 (host 0 is reserved for flash)
    _SCK = const(9)
    _MOSI = const(11)
    _LCD_CS = const(6)
    _DC = const(7)
    _RST = const(5)
    _BL = None             # backlight tied to 3.3 V
    _LCD_FREQ = const(20000000)   # try 40000000 once everything works

    _rtc.memory(b'bus')               # from here on, a soft reboot needs a hard reset
    spi_bus = machine.SPI.Bus(host=_HOST, sck=_SCK, mosi=_MOSI)

    display_bus = lcd_bus.SPIBus(
        spi_bus=spi_bus,
        freq=_LCD_FREQ,
        dc=_DC,
        cs=_LCD_CS,
    )

    import lvgl as lv  # NOQA
    import gc9a01      # NOQA

    display = gc9a01.GC9A01(
        data_bus=display_bus,
        display_width=_WIDTH,
        display_height=_HEIGHT,
        reset_pin=_RST,
        reset_state=gc9a01.STATE_LOW,   # RST is active-low on these modules
        backlight_pin=_BL,
        color_space=lv.COLOR_FORMAT.RGB565,
        color_byte_order=gc9a01.BYTE_ORDER_BGR,  # if red and blue are swapped, use BYTE_ORDER_RGB
        rgb565_byte_swap=True,
    )

    display.set_power(True)
    display.init()
    print('display ok')

    from gauge import FuelGauge  # NOQA
    gauge = FuelGauge()
    print('gauge ok - sweeping (Ctrl-C to stop)')

    # LVGL is driven from this loop (no background TaskHandler), so Ctrl-C
    # always stops the program and gives you a >>> prompt.
    _last = time.ticks_ms()

    def run_lvgl(ms):
        """Let LVGL redraw for `ms` milliseconds."""
        global _last
        end = time.ticks_add(time.ticks_ms(), ms)
        while True:
            now = time.ticks_ms()
            lv.tick_inc(time.ticks_diff(now, _last))
            _last = now
            lv.task_handler()
            if time.ticks_diff(end, now) <= 0:
                break
            time.sleep_ms(5)

    try:
        # Demo: sweep Empty -> Full -> Empty. Replace with your fuel sensor reading.
        while True:
            for i in range(101):
                gauge.set_level(i / 100)
                run_lvgl(30)
            for i in range(100, -1, -1):
                gauge.set_level(i / 100)
                run_lvgl(30)
    except KeyboardInterrupt:
        print('Gauge stopped (Ctrl-C). Press RESET to start it again.')
