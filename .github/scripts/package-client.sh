#!/usr/bin/env bash
# Đóng gói MỘT file cho người chơi: mod của server (server-mods/*.jar)
# + mod chỉ dành cho máy chơi (server-mods/chi-may-choi/*.jar: Sodium, hiệu ứng, tối ưu đồ hoạ...).
# Phát hành qua GitHub Release client-pack-latest (link tải cố định trên trang web).
# Dùng: package-client.sh xem       -> chỉ liệt kê mod sẽ đóng gói
#       package-client.sh dong_goi  -> đóng gói thật
set -euo pipefail
MODE="${1:-xem}"
WORK=/tmp/client-pack
rm -rf "$WORK" && mkdir -p "$WORK/final/mods"
shopt -s nullglob
cp -f server-mods/*.jar server-mods/chi-may-choi/*.jar "$WORK/final/mods/"
# Gói súng TaCZ (.zip) nằm ở thư mục tacz/ của game, không phải mods/
packs=(server-mods/goi-sung/*.zip)
if [ ${#packs[@]} -gt 0 ]; then mkdir -p "$WORK/final/tacz"; cp -f "${packs[@]}" "$WORK/final/tacz/"; fi
n_mods=$(find "$WORK/final/mods" -name '*.jar' | wc -l)
echo "Tổng số mod trong gói máy chơi: $n_mods"
ls "$WORK/final/mods"
[ "$MODE" = "xem" ] && exit 0

cat > "$WORK/final/DOC-TRUOC-KHI-CAI.txt" <<TXT
GÓI MOD CHO NGƯỜI CHƠI MODSLIME (SUPER FUTURE MECHANIC)
==================================================
Minecraft Java 1.21.1, NeoForge 21.1.267 (hoặc mới hơn trong dòng 21.1), Java 21.

CÁCH CÀI:
1. Tạo một instance NeoForge 1.21.1 trong launcher bạn dùng (TLauncher, CurseForge, Prism...).
2. Xoá (hoặc đổi tên) thư mục "mods" cũ của instance, rồi chép thư mục "mods" trong file zip này vào.
3. Chép thêm thư mục "tacz" (gói súng) vào cùng chỗ với thư mục "mods". Thiếu bước này sẽ không thấy súng Create Armorer.
4. Mở game, vào Multiplayer, kết nối tới địa chỉ server (xem trên trang web ModSlime).
Gói này gồm $n_mods mod. Cấu hình mod sẽ tự tạo khi mở game lần đầu.
TXT
( cd "$WORK/final" && zip -rq -1 /tmp/ModSlime-Client-Full.zip . )
ls -lh /tmp/ModSlime-Client-Full.zip
