#!/bin/bash
cd /home/elpear/yste/logs/perf
ev=cycles,r08,r04,r03,r16,r17
t=/home/elpear/liboqs/build/tests
state() { echo "$1 $(date +%T) $(vcgencmd measure_temp) $(vcgencmd measure_clock arm) $(vcgencmd get_throttled)" >> hotState2.txt; }

taskset -c 0-2 stress-ng --cpu 3 --cpu-method int64 --timeout 1800s &
state start
taskset -c 3 stress-ng --cpu 1 --cpu-method int64 --timeout 1200s
state warm
perf stat -r 5 -e $ev -o kemHot2.txt taskset -c 3 $t/speed_kem ML-KEM-768 > kemSpeedHot2.txt
state afterKem
perf stat -r 5 -e $ev -o dsaHot2.txt taskset -c 3 $t/speed_sig ML-DSA-65 > dsaSpeedHot2.txt
state afterDsa
perf stat -r 5 -e $ev -o slhHot2.txt taskset -c 3 $t/speed_sig SLH_DSA_PURE_SHAKE_128F > slhSpeedHot2.txt
state afterSlh
pkill stress-ng
echo done >> hotState2.txt
