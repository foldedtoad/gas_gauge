#
cd lvgl_micropython
python3 make.py esp32 BOARD=ESP32_GENERIC_S3 BOARD_VARIANT=SPIRAM_OCT DISPLAY=gc9a01 --flash-size=4 deploy PORT=/dev/ttyACM0
