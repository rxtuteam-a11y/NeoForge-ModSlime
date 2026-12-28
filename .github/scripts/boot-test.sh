#!/usr/bin/env bash
# Chạy thử server với bộ mod hiện tại (mods/ đã chuẩn bị sẵn, libraries/ có sẵn).
# Khởi động -> chờ "Done" -> chạy thêm 2 phút -> tắt. Thoát mã 0 nếu khởi động và tắt êm, không crash.
set -uo pipefail
mkfifo /tmp/boot-in
(sleep 100000 > /tmp/boot-in) & HOLD=$!
java @user_jvm_args.txt @libraries/net/neoforged/neoforge/21.1.267/unix_args.txt nogui < /tmp/boot-in > server.out 2>&1 &
PID=$!
exec 3>/tmp/boot-in
ok=0
for i in $(seq 1 900); do
  if grep -q 'Done (' server.out; then ok=1; break; fi
  kill -0 $PID 2>/dev/null || break
  sleep 1
done
echo "Khởi động: $([ $ok = 1 ] && echo "XONG sau ${i}s" || echo "THẤT BẠI")"
if [ $ok = 1 ]; then
  echo "time add 6000" >&3; sleep 120
  echo "stop" >&3
  for i in $(seq 1 300); do kill -0 $PID 2>/dev/null || break; sleep 1; done
  kill -0 $PID 2>/dev/null && { echo "TREO khi tắt"; kill -9 $PID; }
fi
kill $HOLD 2>/dev/null || true
crash=0
grep -qE 'Encountered an unexpected exception|Exception in server tick loop|Mod loading has failed|Failed to start the minecraft server' server.out && crash=1
ls crash-reports/*.txt >/dev/null 2>&1 && crash=1
if [ $crash = 1 ] || [ $ok = 0 ]; then
  echo "===== LỖI ====="
  grep -n -B2 -A40 'Encountered an unexpected exception|Exception in server tick loop|Mod loading has failed|Failed to create mod instance|Missing or unsupported mandatory dependencies' -E server.out | head -150
  for f in crash-reports/*.txt; do [ -f "$f" ] && { echo "### $f"; head -n 80 "$f"; }; done
  echo "===== Cuối log ====="
  tail -40 server.out
  exit 1
fi
grep -q 'All dimensions are saved' server.out && echo "Tắt: êm, world lưu đủ"
echo "Số cảnh báo lag (Can't keep up): $(grep -c "Can't keep up" server.out)"
exit 0
