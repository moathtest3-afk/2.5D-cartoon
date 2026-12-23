D=/root/cube/dl; O=$D/oidn-2.3.3.x86_64.linux
g++ -O3 -march=native -ffast-math -fno-finite-math-only -std=c++17 -include functional /root/cube/src/rt.cpp -o /root/cube/rt.new -I$D/include -I$O/include -L$D/lib -L$O/lib -lembree4 -lOpenImageDenoise -Wl,-rpath,$D/lib:$O/lib -lpthread 2>&1 | grep -E "error|undefined" | head -20

[ -f /root/cube/rt.new ] && mv /root/cube/rt.new /root/cube/rt
