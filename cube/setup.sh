# يجهّز محرّك عالم المكعبات: Embree + OIDN + bpy، ويبني الرندر والمكتبة
set -e; mkdir -p /root/cube/dl /root/cube/src; cp -r "$(dirname "$0")"/* /root/cube/; cd /root/cube/dl
curl -sL https://github.com/RenderKit/embree/releases/download/v4.4.0/embree-4.4.0.x86_64.linux.tar.gz | tar xz
curl -sL https://github.com/RenderKit/oidn/releases/download/v2.3.3/oidn-2.3.3.x86_64.linux.tar.gz | tar xz
python3 -c "import bpy" 2>/dev/null || pip install bpy==5.3.1 --break-system-packages
cd .. && python3 lib.py | tail -1 && bash build.sh && mv -f rt.new rt 2>/dev/null; ls -la rt lib.bin
