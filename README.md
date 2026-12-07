# Chibi mascot: đội 4 nhân vật

Bộ nhân vật mascot chibi góc cạnh: đầu 3B, thân 1B, bàn chân 0,5B, chỉ có bàn tay, mắt trắng bo tròn, không mũi, viền đen dày.

| Nhân vật | Chiêu đặc biệt |
|---|---|
| Xích Ảnh | Xích Ảnh Trảm |
| Thanh Lam | Phong Vũ Phiến |
| Hồng Liên | Xuyên Tâm Tiễn |
| Hắc Thạch | Địa Chấn Chuỳ |

## Thư mục
- `characters/`: 4 nhân vật dạng SVG.
- `skills/chibi-mascot/`: skill cho Claude (`SKILL.md` cùng `assets/`). Nén thư mục này thành zip rồi tải lên mục Skills trong cài đặt claude.ai, hoặc chép vào `~/.claude/skills/` khi dùng Claude Code.
- `pages/`: các trang HTML độc lập, mở thẳng bằng trình duyệt.
  - `doi-hinh.html`: đội hình 4 nhân vật.
  - `xich-anh.html`: trang riêng của Xích Ảnh.
  - `khi-vuong.html`: bản nháp đầu tiên.
  - `xich-anh-da-bay.html`, `xich-anh-tram.html`, `doi-hinh-don.html`: hoạt cảnh chiêu thức.
  - `dong-tac.html`: 6 động tác cơ bản.
  - `nhan-vat-3d.html`: xem nhân vật 3D.
  - `boi-canh.html`: phong cách bối cảnh 2D phẳng hình học, bốn cảnh theo màu từng nhân vật, quy tắc và chi tiết dựng.
  - `game-3d.html`: game Đấu Trường Hư Không: loạn chiến 4 nhân vật trên võ đài bát giác lơ lửng, rơi khỏi đài là bị loại, sàn vỡ dần, 3 phút một trận (chiêu đặc biệt, đánh thường bằng vũ khí, máy điều khiển 3 đối thủ).
  - `skill-page.html`: trang sao chép skill.

Các trang 3D tải Three.js r128 từ cdnjs, nên cần có mạng.
