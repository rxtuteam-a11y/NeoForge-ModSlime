# NeoForge ModSlime: Super Future Mechanic

Minecraft Java 1.21.1, NeoForge 21.1.267, Java 21. Danh sách mod: `docs/mods.json` hoặc mục **Mod** trên trang web.

## Bật server

Trang web: **https://rxtuteam-a11y.github.io/NeoForge-ModSlime/**

- **Bật server**: GitHub dựng một máy Linux (4 CPU, 16 GB RAM), lấy world mới nhất, nạp mod rồi mở game. Mất vài phút, trang tự cập nhật từng bước.
- **Tắt server**: lưu world, đẩy lên GitHub (và Google Drive nếu đã kết nối). Máy còn mở khoảng 3 phút, trong lúc đó bấm **Bật lại ngay** sẽ nhanh hơn.
- **Khởi động lại**: lưu world rồi bật lại ngay trên máy đang chạy. Dùng sau khi sửa Luật chơi.
- **Tự lưu** mỗi 10 phút. GitHub giữ 5 phiên gần nhất (Actions, **Dọn lịch sử world** để chạy tay).
- Mỗi phiên tối đa khoảng 5 giờ 40 phút. Gần hết giờ, server tự báo người chơi, lưu và tắt.
- **Huỷ phiên** chỉ dùng khi server bị treo, có thể mất tối đa 10 phút chưa lưu.

## Quyền điều khiển

Ai mở trang cũng xem được trạng thái và log. Muốn bật, tắt, gõ lệnh thì cần GitHub token:

1. Mở https://github.com/settings/personal-access-tokens/new
2. Only select repositories, chọn `NeoForge-ModSlime`.
3. Permissions: **Actions: Read and write**, **Contents: Read-only**. Muốn sửa Playit và Drive trên trang web thì thêm **Secrets** và **Variables: Read and write**.
4. Generate, chép token, dán vào **Cài đặt** trên trang web.

Cho người khác bật server: **Cài đặt**, **Tạo link**. Nên dùng token riêng có ngày hết hạn; xoá token đó trên GitHub để thu hồi.

## Quyền trong game

Server mới chưa có ai là OP. Vào mục **Người chơi** trên trang web, gõ tên rồi bấm **Cho OP**, hoặc gõ `op Tên` trong Console.

## World: làm mới, lấy lại, dời spawn

Mục **World** trên trang web:

- **Tạo world mới** (server phải tắt): chọn kiểu điểm spawn, có thể nhập seed. Mất khoảng 5 phút. Mod, OP và danh sách cấm giữ nguyên.
- **Lấy lại world trước**: world vừa bị thay luôn được cất ở nhánh `world-truoc` (chỉ 1 bản gần nhất). Bấm lần nữa là đổi ngược lại.
- **Dời điểm spawn** (server đang chạy): đặt spawn tại chỗ một người chơi đang đứng, không mất gì.

## Kết nối (đã cài sẵn, chỉ làm lại khi đổi tài khoản)

- **Playit.gg**: secret `PLAYIT_SECRET` (SECRET_KEY của agent), biến `MC_ADDRESS` (địa chỉ tunnel Minecraft Java, trỏ về `127.0.0.1:25565`).
- **Google Drive**: secret `RCLONE_CONFIG` (nội dung `rclone.conf`), biến `GDRIVE_BACKUP_PATH` (mặc định `gdrive:ModSlime-Backups`).

## Người chơi cài mod

Tải https://github.com/rxtuteam-a11y/NeoForge-ModSlime/releases/download/client-pack-latest/ModSlime-Client-Full.zip,
giải nén, **thay hẳn** thư mục `mods` cũ của bản NeoForge 1.21.1 (21.1.267 trở lên), rồi chép thư mục `tacz` vào cạnh thư mục `mods`.

Thêm hoặc gỡ mod: xem `HUONG-DAN-MOD.md`.

## Các thư mục mod

- `server-mods/`: mod chạy ở cả server và máy người chơi.
- `server-mods/chi-may-choi/`: chỉ máy người chơi (Sodium, Iris...).
- `server-mods/chi-server/`: chỉ server.
- `server-mods/goi-sung/`: gói súng TaCZ (file .zip), được chép vào thư mục `tacz` của server và của người chơi.
- `fix-mod-server/`: bản vá nhỏ chống crash của Improved Mobs, tự build khi bật server.
