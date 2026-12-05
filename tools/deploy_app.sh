#
pushd .
cd app
mpremote connect /dev/ttyACM0 cp main.py gauge.py gauge_dial.rgb565 gauge_needle.png :
mpremote connect /dev/ttyACM0 reset
popd 
