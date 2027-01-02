#!/usr/bin/env bash
# Tạo world mới trong ./world rồi đặt điểm spawn ở chỗ đẹp. Cần mods/, libraries/ có sẵn.
# KIEU: lang (gần làng) | dong_bang | rung | hoa_anh_dao | ngau_nhien. SEED: để trống = ngẫu nhiên.
# Kết quả ghi vào /tmp/world-info.json. Thoát mã khác 0 nếu server không khởi động hoặc không lưu đủ.
set -uo pipefail
KIEU="${KIEU:-lang}"; SEED="${SEED:-}"
[[ "$SEED" =~ ^[-A-Za-z0-9\ _]{0,40}$ ]] || { echo "::error::Seed chỉ gồm chữ không dấu, số, dấu cách, - và _"; exit 1; }
rm -rf world server.out crash-reports /tmp/nw-in
sed -i "s/^level-seed=.*/level-seed=$SEED/" server.properties
mkfifo /tmp/nw-in
(sleep 100000 > /tmp/nw-in) & HOLD=$!
java @user_jvm_args.txt @libraries/net/neoforged/neoforge/21.1.267/unix_args.txt nogui < /tmp/nw-in > server.out 2>&1 &
PID=$!
exec 3>/tmp/nw-in
trap 'kill $HOLD 2>/dev/null; kill -9 $PID 2>/dev/null' EXIT
# cho <giây> <mẫu>: chờ tới khi phần log mới (sau dòng $MARK) có mẫu, in dòng khớp cuối
MARK=0
cho() { local i; for i in $(seq 1 "$1"); do
  tail -n +$((MARK + 1)) server.out | grep -E "$2" | tail -1 | grep . && return 0
  kill -0 $PID 2>/dev/null || return 1; sleep 1; done; return 1; }
gui() { MARK=$(wc -l < server.out); echo "$1" >&3; }

cho 900 'Done \(' || { echo "::error::Server không khởi động được"; tail -60 server.out; exit 1; }
gui "seed"; SEED_THAT=$(cho 20 'Seed: \[' | sed -E 's/.*Seed: \[(-?[0-9]+)\].*/\1/')

tim() { # in "x z" của nơi gần nhất, rỗng nếu không thấy
  gui "locate $1"
  cho 240 'The nearest .* is at \[|Could not find|Unknown|Incorrect|no structure|There is no' | sed -nE 's/.* is at \[(-?[0-9]+), [^,]+, (-?[0-9]+)\].*/\1 \2/p'; }
case "$KIEU" in
  lang) XZ=$(tim "structure #minecraft:village");;
  dong_bang) XZ=$(tim "biome minecraft:plains");;
  rung) XZ=$(tim "biome minecraft:forest");;
  hoa_anh_dao) XZ=$(tim "biome minecraft:cherry_grove");;
  *) XZ="";;
esac
if [ -z "$XZ" ] && [ "$KIEU" != ngau_nhien ]; then
  echo "::warning::Không tìm thấy kiểu '$KIEU' gần đây, dùng đồng bằng."; XZ=$(tim "biome minecraft:plains"); fi

SPAWN=""
if [ -n "$XZ" ]; then
  read -r X Z <<< "$XZ"; echo "Nơi chọn: $X $Z"
  gui "forceload add $((X - 48)) $((Z - 48)) $((X + 48)) $((Z + 48))"
  cho 240 'force loaded' || echo "::warning::Chưa nạp xong vùng spawn"
  sleep 15
  MARK=$(wc -l < server.out)
  echo "execute positioned $X 0 $Z positioned over motion_blocking_no_leaves run setworldspawn ~ ~ ~" >&3
  # Xa trước, gần sau: lệnh thành công cuối cùng là chỗ gần nhất có nền cỏ khô ráo (không rơi vào nước hay mái nhà)
  for d in 44 36 28 20 12; do for p in "$d 0" "-$d 0" "0 $d" "0 -$d" "$d $d" "-$d -$d" "$d -$d" "-$d $d"; do
    read -r a b <<< "$p"
    echo "execute positioned $((X + a)) 0 $((Z + b)) positioned over motion_blocking_no_leaves if block ~ ~-1 ~ minecraft:grass_block run setworldspawn ~ ~ ~" >&3
  done; done
  echo "forceload remove all" >&3
  cho 60 'no longer .*force|Unmarked|No chunks' >/dev/null
  SPAWN=$(tail -n +$((MARK + 1)) server.out | grep -E 'Set the world spawn point to' | tail -1 | sed -E 's/.*point to (-?[0-9]+), (-?[0-9]+), (-?[0-9]+).*/\1 \2 \3/')
  echo "Số chỗ cỏ đạt yêu cầu: $(( $(tail -n +$((MARK + 1)) server.out | grep -c 'Set the world spawn point to') - 1 ))"
  [ -n "$SPAWN" ] || { echo "::error::Không đặt được điểm spawn"; tail -60 server.out; exit 1; }
fi
gui "save-all flush"; cho 120 'Saved the game' >/dev/null
echo "stop" >&3
for i in $(seq 1 300); do grep -q 'All dimensions are saved' server.out && break; kill -0 $PID 2>/dev/null || break; sleep 1; done
for i in $(seq 1 30); do kill -0 $PID 2>/dev/null || break; sleep 1; done
grep -q 'All dimensions are saved' server.out && [ -s world/level.dat ] && ! ls crash-reports/*.txt >/dev/null 2>&1 \
  || { echo "::error::World mới chưa lưu đủ"; tail -60 server.out; exit 1; }
rm -f world/session.lock
export SPAWN SEED_THAT KIEU
python3 - <<'PY'
import json, os, time
json.dump({"kieu": os.environ["KIEU"], "seed": os.environ["SEED_THAT"], "spawn": os.environ["SPAWN"],
           "luc": int(time.time())}, open("/tmp/world-info.json", "w"))
PY
echo "World mới:"; cat /tmp/world-info.json; echo; du -sh world
