#
# All files in gauge/app/*.py should be loader on esp32-s3 board
#
mpremote connect /dev/ttyACM0 reset; sleep 2; mpremote connect /dev/ttyACM0 run main.py