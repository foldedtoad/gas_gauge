#
#sudo apt install build-essential cmake ninja-build python3 python3-venv libusb-1.0-0-dev
#git clone https://github.com/lvgl-micropython/lvgl_micropython
#
cd lvgl_micropython
/home/robin/.espressif/python_env/idf5.5_py3.14_env/bin/python -m esptool --chip esp32s3 -p /dev/ttyACM0 -b 460800 --before default_reset --after hard_reset write_flash --flash_mode dio --flash_size 4MB --flash_freq 80m --erase-all 0x0 /home/robin/micropython_projects/gauge/lvgl_micropython/build/lvgl_micropy_ESP32_GENERIC_S3-SPIRAM_OCT-4.bin

