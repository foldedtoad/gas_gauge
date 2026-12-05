# gas_gauge
Simple Gas Gauge Project Using ESP32-S3 and GC9A01 Round Display.

## Overview

<img src="docs/images/gauge.jpg" title="gas gauge">

## Hardware Assumptions 
* ESP32-S3 Zero  (Waveshare)
* Round TFT Display 240x240 - GC9A01
* Standard Bread-board
*  wiring and connectors  (wire-wrap used in photo)

## Software Assumptions
* Developing on Ubuntu V26.04 (V24.04 may be ok, but untested)
* ESP Dev Kit
* mpremote installed

## Build and Install Step
```
cd ~/
git clone https://github.com/foldedtoad/gas_gauge.git
git clone https://github.com/lvgl-micropython/lvgl_micropython
tools/build.sh
tools/deploy_mp.sh
tools/deploy_app.sh
```

You may have to put the ESP32-S3 into boot mode: press & hold reset, next press boot, finally release reset.
