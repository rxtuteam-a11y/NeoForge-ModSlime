# Tự thêm / gỡ mod cho server ModSlime

Làm được trên điện thoại hay máy tính, chỉ cần đăng nhập GitHub. **Tắt server trước khi thêm hay gỡ mod.**
Mod mới có hiệu lực từ lần bật server tiếp theo.

## Cách nhanh nhất: ngay trên trang web

Mở https://rxtuteam-a11y.github.io/NeoForge-ModSlime/, vào mục **Mod**: dán link Modrinth rồi bấm **Thêm mod**,
hoặc bấm **Gỡ** ở mod muốn bỏ. Trang tự báo kết quả sau khoảng 5 đến 8 phút. Hai cách dưới đây làm trực tiếp trên GitHub.

## Cách 1: mod có trên Modrinth (làm trên GitHub)

1. Mở https://github.com/rxtuteam-a11y/NeoForge-ModSlime/actions/workflows/quan-ly-mod.yml
2. Bấm **Run workflow** (trên điện thoại: bấm nút ⋯ hoặc chuyển sang "Desktop site" nếu không thấy nút).
3. Chọn:
   - **Hành động** `them`, rồi ở ô **Mod** dán link Modrinth (ví dụ `https://modrinth.com/mod/chunky`) hoặc tên ngắn (`chunky`).
     Nhiều mod thì cách nhau bằng dấu phẩy.
   - **Hành động** `go` để gỡ: ở ô **Mod** ghi một phần tên file (ví dụ `creatorsword`).
   - **Hành động** `danh_sach` để xem tên tất cả các mod đang có.
4. Bấm **Run workflow** màu xanh. Chờ khoảng 5–8 phút rồi bấm vào lượt chạy để xem kết quả:
   - ✅ Chạy thử server ổn: thay đổi đã được lưu, gói mod cho người chơi tự làm lại sau khoảng 3 phút.
   - ❌ Lỗi: **không có gì bị thay đổi**. Phần tóm tắt ghi mod nào gây lỗi (thường là thiếu mod phụ thuộc hoặc mod chỉ dành cho máy người chơi).

Công cụ tự làm những việc sau:
- Chỉ lấy bản **NeoForge 1.21.1**.
- Tự tải kèm các thư viện bắt buộc.
- Tự xếp mod vào đúng thư mục: chạy cả server lẫn người chơi, chỉ server, hoặc chỉ máy người chơi.

## Cách 2: mod chỉ có trên CurseForge (hoặc file .jar bạn có sẵn)

CurseForge chặn tải tự động, nên bạn tải file về rồi upload lên:

1. Trên CurseForge, mở tab **Files**, tải file `.jar` có ghi **NeoForge** và **1.21.1**.
   Đọc phần "Relations / Dependencies" xem mod cần những mod nào khác, rồi tải luôn các mod đó.
2. Mở https://github.com/rxtuteam-a11y/NeoForge-ModSlime/tree/main/server-mods
3. Bấm **Add file → Upload files**, kéo file `.jar` vào, bấm **Commit changes**.
   - Mod chỉ để làm đẹp hoặc tăng FPS ở máy người chơi (shader, minimap, Sodium...): upload vào `server-mods/chi-may-choi`.
   - Mod chỉ tối ưu server: upload vào `server-mods/chi-server`.
   - Gói súng TaCZ (file `.zip`, không phải `.jar`): upload vào `server-mods/goi-sung`. Gói làm cho 1.20.1 cần chuyển đổi trước.
4. GitHub tự chạy thử server và làm lại gói cho người chơi. Xem kết quả ở tab **Actions → Quản lý mod**.
   Nếu kết quả báo ❌, hãy xoá file vừa upload (bước dưới), vì lần bật tới server sẽ gặp đúng lỗi đó.

**Gỡ bằng tay:** mở file `.jar` trong thư mục `server-mods`, bấm nút ⋯ → **Delete file** → **Commit changes**.

## Sau khi đổi mod

- Người chơi tải lại gói mod (link không đổi):
  https://github.com/rxtuteam-a11y/NeoForge-ModSlime/releases/download/client-pack-latest/ModSlime-Client-Full.zip
  Giải nén và **thay hẳn** thư mục `mods` cũ.
- **Gỡ một mod lớn** thì khối, vật phẩm và quái của mod đó trong world sẽ mất vĩnh viễn. Thêm mod thì không sao.
- Mod mới chỉ tạo công trình hay quặng ở **vùng chưa ai đi tới**.

## Lỗi "Bad credentials" trên trang web

Token GitHub lưu trong trình duyệt đã hết hạn hoặc bị xoá. Mỗi trình duyệt lưu token riêng, nên khi mở trang
trong Messenger, Zalo hay Chrome là các nơi khác nhau. Cách sửa:

1. Tạo token mới tại https://github.com/settings/personal-access-tokens/new (cách tạo xem HUONG-DAN.md, mục "GitHub token").
2. Trên trang web, vào mục **Cài đặt**, dán token mới, bấm Lưu.

Nên mở trang bằng Chrome/Safari thay vì trình duyệt trong Messenger, để token không bị mất.
