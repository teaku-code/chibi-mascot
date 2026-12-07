---
name: chibi-mascot
description: Vẽ nhân vật mascot chibi góc cạnh theo phong cách riêng của người dùng (đầu 3B, thân 1B, bàn chân 0,5B, chỉ có bàn tay, mắt tròng trắng bo tròn cố định, không mũi, viền đen dày), quản lý đội hình 4 nhân vật đã chốt (Xích Ảnh, Thanh Lam, Hồng Liên, Hắc Thạch) và hoạt cảnh chiêu thức đặc biệt của họ (Xích Ảnh Trảm, Phong Vũ Phiến, Xuyên Tâm Tiễn, Địa Chấn Chuỳ). Dùng khi người dùng muốn tạo nhân vật mới theo phong cách này, vẽ thêm tư thế, sticker hay chiêu thức, sửa nhân vật, nhắc tên bất kỳ nhân vật hoặc chiêu nào ở trên, hay nói "vẽ mascot", "nhân vật chibi", "theo phong cách trước đó".
---

# Mascot chibi góc cạnh

Phong cách và đội hình nhân vật do người dùng chốt qua nhiều vòng góp ý. Giữ đúng mọi quy tắc dưới đây trừ khi người dùng yêu cầu đổi.

## Nguyên tắc bắt buộc

- Chỉ vẽ **nhân vật gốc**. Không tái tạo nhân vật có bản quyền (ví dụ Songoku của Dragon Ball, Doraemon, Người Nhện…), kể cả khi đổi tên hay đổi vài chi tiết. Có thể mượn một *đặc điểm chung* (bàn tay tròn kiểu quả bóng, mắt tròng trắng lớn kiểu mặt nạ), nhưng không mượn ngoại hình nhận diện được của một nhân vật cụ thể. Khi bị yêu cầu, từ chối ngắn gọn và đề xuất nhân vật gốc cùng phong cách.
- Vẽ bằng SVG tay (polygon, path), không dùng ảnh ngoài.

## Quy tắc phong cách

Đơn vị **B = 40px** trong hệ toạ độ nhân vật (gốc (0,0) ở giữa, chỗ đầu nối thân).

| Phần | Chiều cao | Vùng y |
|---|---|---|
| Đầu | **3B** (120px) | -140 → -20 |
| Thân | **1B** (40px) | -20 → 20 |
| Bàn chân | **0,5B** (20px) | 20 → 40 |

- **Đầu** được vẽ trong khung 2B (y -100 → -20) rồi phóng: `translate(0,-20) scale(1.5) translate(0,20)`. Tóc dựng được phép vượt lên trên khung.
- **Không có đùi**: bàn chân là hai khối giày góc cạnh bè ra hai bên, gắn ngay dưới thân, có đế màu riêng; tổng bề ngang chân (~120px) rộng hơn thân (~60–90px).
- **Không có cánh tay**: chỉ có hai bàn tay bát giác (r≈16) không ngón, đặt sát hông (±52, 8) hoặc lơ lửng khi giơ lên (±104, -30..-40), ra ngoài tai.
- **Mắt**: tròng trắng lớn không con ngươi, viền đen 5px, **bo góc mềm** (`stroke-linejoin="round"`), hơi xếch ra ngoài. **Không đổi theo biểu cảm** — dùng đúng path:
  `M-8,-45 C-9,-56 -14,-67 -26,-69 C-36,-70 -42,-62 -41,-54 C-40,-46 -33,-42 -24,-42 C-17,-42 -8,-41 -8,-45Z` và bản lật `scale(-1,1)`.
- **Không có mũi.**
- **Miệng** (nếu không bị che) là thứ duy nhất đổi theo cảm xúc: cười (`grin`), há (`open`), chữ o (`o`), phẳng (`flat`). Cảm xúc còn lại thể hiện bằng đạo cụ: bóng thoại "?"/"!", tim, giọt mồ hôi, "zzz", dấu gân giận, vạch cổ vũ.
- **Khối góc cạnh**: mọi hình (tóc, mặt, giày, áo, vũ khí) là đa giác cạnh thẳng, `stroke-linejoin="miter"`. Viền đen `#111`, 5–6px.
- **Đổ bóng phẳng**: một mảng tối (đen opacity .12–.25 hoặc màu bóng riêng) ở phía phải mỗi khối, một mảng sáng trắng opacity .2–.35 ở góc trên trái.
- Mặt da `#f3cfa3`, bóng da `#d9a77a`. Má hồng (`#ff7a8f`, opacity .55) cho nhân vật nữ.

## Đội hình đã chốt

File `assets/team-template.html` chứa cấu hình đầy đủ của cả 4 (mảng `C` trong script). SVG tư thế chính từng người ở `assets/characters/<k>.svg`.

### Xích Ảnh (`xich`): nam, kiếm sĩ áo choàng đỏ
- Tóc trắng `#f7f8fb` dựng nhọn, bóng bạc `#c3c7d4`.
- Cổ áo choàng đỏ `#d0142f` kéo cao **che nửa dưới mặt** → không có miệng, cảm xúc chỉ bằng đạo cụ. Ghim vàng `#f5b915` hình thoi, vạt khăn đỏ thẫm `#8e0b20`/`#a80f28` bay sang phải.
- Thân đỏ, giữa áo than chì `#2a2a33`, đai bạc. Găng tay và giày than chì, đế bạc.
- Vũ khí: kiếm thẳng lưỡi bạc, chắn vàng, chuôi đỏ thẫm.

### Thanh Lam (`lam`): nữ, vũ công quạt
- Tóc xanh than `#24407f` (bóng `#172c5c`), hai bím góc cạnh hai bên, nơ hồng `#ff6f91`, hoa hồng nhạt `#ff9ab5` nhuỵ vàng cài bên phải.
- Áo xanh ngọc `#18a39a` xoè như váy, cổ áo trắng chữ V, đai hồng. Giày xanh đậm `#1d2b4f`, đế hồng.
- Vũ khí: quạt giấy hồng.

### Hồng Liên (`lien`): nữ, cung thủ kiểu Nhật
- Tóc **hồng `#ff7aa8` ngắn ngang vai** (bóng `#e0558a`), búi nhỏ trên đỉnh buộc dây đỏ `#d0142f`, phần trước vuốt ngược và **chỉ để một chỏm tóc mái** rủ chéo xuống giữa trán. Không kẹp sao.
- Áo trắng `#f7f7f2` cổ chéo kiểu kimono, tấm che ngực đen bên trái, quần váy xếp ly màu chàm `#23284a`. Tất trắng, đế dép gỗ `#8a5230`.
- Vũ khí: cung dài sơn `#8a3a1f`, tay cầm quấn trắng lệch về phía dưới (phần trên dài hơn).

### Hắc Thạch (`thach`): nam, thợ rèn búa
- Tóc đen `#26262e` dựng tua tủa, bóng `#44444f`. Tai nghe: quai xám, chụp tai xanh lá `#2f9e5b`. Băng cá nhân trên má phải.
- Áo khoác xanh lá `#2f9e5b` (bóng `#1f7442`), mũ trùm phía sau vai, khoá kéo giữa. Giày trắng `#f2f2f2`, đế xanh lá.
- Vũ khí: búa đá đầu xám `#8c94a6`, cán gỗ.

## Cách làm việc

1. **Nhân vật mới**: copy `assets/team-template.html`, thêm một object vào mảng `C` theo mẫu: `k`, `name`, `role`, `col`, `desc`, màu (`hair`, `hs`, `top`, `ts`, `mid`, `belt`, `shoe`, `sole`, `hand`), `blush`, `back(h)` (tóc sau, vẽ trước mặt), `front(h)` (tóc mái và phụ kiện, vẽ sau mắt), tuỳ chọn `behind` (vẽ sau thân), `bodyCustom` (thay thân mặc định), `noMouth`, `weapon` (gốc toạ độ là chỗ bàn tay cầm), `wpn`, `sw` (bảng màu). Tóc sau không được che phần thân: giữ đáy tóc ở y ≥ -24 trong vùng |x| < 42 (toạ độ đầu).
2. **Tư thế có sẵn**: `main` (tay hai bên hông), `weapon` (tay phải giơ vũ khí tại (104,-30)), `cheer` (hai tay giơ cao). Sticker = `main` + miệng + đạo cụ. Thêm tư thế mới bằng cách đặt lại vị trí hai bàn tay; không bao giờ thêm cánh tay.
3. **Sửa nhân vật**: chỉ đổi đúng phần được yêu cầu, giữ nguyên tỉ lệ và các quy tắc ở trên. Khi người dùng đổi ý về một chi tiết, ghi lại chi tiết mới vào phần "Đội hình đã chốt".
4. **Kiểm tra trước khi giao**: chụp màn hình bằng Playwright, xem tóc có đè mắt hoặc che thân không, vật dụng có đè lên đầu không, nhãn có bị che không.
5. **Trang trình bày**: dải dàn hàng cả đội ở đầu, mỗi nhân vật một phần gồm mô tả, lưới 3 cột (3 tư thế + 3 sticker) và bảng màu kèm mã hex. Font Baloo 2 (hỗ trợ tiếng Việt).

## Kỹ năng đặc biệt (chiêu thức) đã chốt

Mỗi nhân vật có một chiêu đặc trưng. Hoạt cảnh mẫu ở `assets/animations/`. Mọi hoạt cảnh dùng chung một bộ máy: mảng khung hình chính (t, x, y, góc xoay, co giãn sx/sy, vị trí hai bàn tay, góc vũ khí, miệng), nội suy có easing, vẽ lại mỗi khung bằng `requestAnimationFrame`. Luôn có nút Dừng/Phát, chọn tốc độ (kể cả rất chậm), thanh tua, và tôn trọng `prefers-reduced-motion`. Không bao giờ thêm cánh tay hay đùi: chỉ bàn tay, bàn chân, vũ khí và hiệu ứng chuyển động.

### Xích Ảnh: **Xích Ảnh Trảm** (`xich-anh-tram.html`, lặp 3,2 giây)
1. Hạ thấp người, nghiêng về trước, kiếm kéo ra sau lưng.
2. Lướt qua cây tre cực nhanh, để lại **chuỗi 5 bóng đỏ** (hình bóng tô đỏ đặc bằng filter feFlood `#d0142f`, mờ dần). Đây là dấu hiệu nhận diện của chiêu.
3. Ngay sau khi lướt qua: **ba tia chớp đỏ ngắn** hiện **lần lượt** rồi **biến mất ngay** (chéo lên, chéo xuống, ngang; mỗi tia ~0,05 chu kỳ). Tia chớp: gấp khúc ngẫu nhiên 6 đoạn + 1 nhánh rẽ, lõi trắng, thân đỏ `#ff2a46`, viền đen, quầng đỏ mờ; nhấp nháy đổi hình mỗi khung; vài tia lửa hình thoi ở đầu tia. Vẽ đè lên trên nhân vật.
4. Dừng sau mục tiêu, kiếm chĩa về trước. Cây tre vẫn nguyên.
5. Thu kiếm (tia "cạch" vàng) → đúng lúc đó nửa trên cây tre mới trượt theo vết chém và đổ.
6. Lá đỏ rơi, chữ **XÍCH ẢNH TRẢM** đỏ viền đen hiện lớn. Nhảy về chỗ cũ, tre mọc lại.
- Bối cảnh: hoàng hôn cam đỏ, mặt trời bát giác, núi xa, sàn gỗ đỏ thẫm.
- Khi cầm kiếm ở tư thế nghỉ, lưỡi kiếm chéo xuống ra sau (góc 250°) để không xuyên qua sàn.

### Xích Ảnh: chiêu phụ **Đá bay** (`xich-anh-da-bay.html`, lặp 2,6 giây)
Lấy đà → bật nhảy → lộn một vòng → bàn chân phải phóng ra (to lên 1,35 lần, vệt đá viền đỏ) đá vào cọc gỗ (tia va chạm vàng, cọc rung) → tiếp đất nén người → nhảy lùi về.

### Thanh Lam: **Phong Vũ Phiến** (trong `chieu-thuc-doi.html`, trang gộp cả 4 chiêu, lặp 2,8 giây)
Nhún, bật nhảy xoay một vòng (vòng xoáy xanh ngọc), quạt mở dần → tiếp đất, giơ quạt lên rồi vung mạnh xuống → ba luồng gió hình trăng khuyết xanh nhạt `#bff3ee` bay ra, cuốn cánh hoa hồng `#ff9ab5` → bù nhìn rơm nghiêng ngả. Nền xanh ngọc nhạt.

### Hồng Liên: **Xuyên Tâm Tiễn** (trong `chieu-thuc-doi.html`, lặp 2,6 giây)
Đưa cung ra trước (bàn tay trái giữ cung), bàn tay phải kéo dây căng dần (dây cung uốn theo tay) → giữ một nhịp → buông: mũi tên (thân gỗ, đầu bạc, lông đỏ) lao thẳng có vệt đỏ, cắm vào hồng tâm bia bát giác đỏ trắng → bia rung, tia sáng vàng, người giật lùi nhẹ → hạ cung. Nền hồng nhạt.

### Hắc Thạch: **Địa Chấn Chuỳ** (trong `chieu-thuc-doi.html`, lặp 2,6 giây)
Nhún sâu → nhảy cao, giơ búa quá đầu (vạch tụ lực xanh lá) → nện thẳng xuống đất: sàn nứt, ba vòng sóng chấn động vàng lan ra, đá xám văng theo đường parabol, tia va chạm vàng, **cả khung hình rung lắc** → nhấc búa, lùi về. Nền xanh lá nhạt, sàn đất.

## Động tác cơ bản chung (cả 4 nhân vật)

Trang mẫu `assets/animations/dong-tac-co-ban.html`: chọn một động tác, cả 4 nhân vật thực hiện đồng bộ trong lưới 2x2, mỗi ô một bao cát (khối bát giác đỏ `#c94a3a`, hai đai than chì, gốc xoay ở chân, rung khi trúng đòn). Đòn tay không, không vũ khí. Bàn chân được tách riêng khỏi thân để đá: chân trái tâm (-32,28), chân phải tâm (32,28), có dịch chuyển, xoay và phóng to; chân đá vẽ đè lên thân. Nhân vật đứng ở x = -60, bao cát ở x = 160, mặt trước bao ở x ≈ 124.

| Động tác | Thời lượng | Diễn biến |
|---|---|---|
| **Đấm thẳng** | 1,4 giây | Kéo tay phải ra sau, nghiêng người lui → lao lên, nghiêng về trước, bàn tay phải phóng thẳng vào bao cát, to 1,4 lần, có 2 bóng mờ phía sau → giữ → thu về |
| **Đấm móc lên** | 1,8 giây | Hạ thấp người (nén) → bật lên, bàn tay phải đi từ dưới lên đánh phần trên bao cát, hai chân co lại → rơi xuống, tiếp đất nén người |
| **Đá bay** | 2,2 giây | Nhún → bật nhảy về trước, tay vung → ngả người ra sau 22°, bàn chân phải phóng ra (to 1,35 lần) đạp vào mặt bao cát → tiếp đất → nhảy lùi về |
| **Đá xoay** | 2,0 giây | Nhún → bật lên xoay trọn 360°, bàn chân phải duỗi ra quét vòng tròn, đập vào bao cát ở cuối vòng → tiếp đất |
| **Lộn ngược** | 1,8 giây | Nhún sâu → bật lộn ra sau một vòng trên không, co hai chân → tiếp đất nén người → bước lên chỗ cũ. Không có va chạm |
| **Đỡ đòn** | 1,6 giây | Thủ thế, hai bàn tay đưa chéo lên trước mặt → bị đẩy lùi, tia đỡ đòn xanh nhạt `#9fd8ff` loé lên, miệng chữ o → trở lại tư thế. Ẩn bao cát |

Hiệu ứng chung: tia va chạm vàng tại điểm trúng, vạch tốc độ khi di chuyển nhanh, bụi tung hai bên khi tiếp đất, bóng dưới sàn nhỏ lại khi nhảy cao, miệng đổi theo pha (phẳng khi gồng, há khi ra đòn). Điều khiển: nút chọn động tác, Dừng/Phát, tốc độ 1x/0,4x/0,15x, thanh tua, ô "Tự chuyển động tác" để tập lần lượt cả 6.

## Bối cảnh 2D (`assets/scenery/`)

Phong cảnh phẳng hình học, nhân vật nổi lên trên nhờ viền đen. Trang mẫu: `pages/boi-canh.html`; bốn cảnh `canh-lam.svg`, `canh-xich.svg`, `canh-lien.svg`, `canh-thach.svg` (1600×900); mã sinh `gen-boi-canh.py` (cảnh và bảng màu `PAL`) và `gen-trang.py` (trang).

- **Nền không viền**: núi, đồi, nhà, cây là mảng màu phẳng. Chỉ nhân vật có viền đen 5–6px.
- **Mỗi khối hai mặt**: trái sáng, phải tối, đường chia lệch từ đỉnh xuống (cùng hướng sáng với bóng phẳng của nhân vật).
- **3–5 lớp xa gần**: núi xa sáng nhất, đồi giữa đậm dần, tiền cảnh gần như đen, cây nhọn tối ở tiền cảnh. Chỉ trời và quầng sáng được chuyển màu; sao là hình thoi nhỏ.
- **Mái nhà chibi**: mái to, cao gần bằng thân nhà, dốc thẳng, hai đầu hiên hất lên, dải viền hiên tối; ống khói nhả khói bát giác.
- **Cửa sổ**: ô vuông màu sáng chia bốn ô bằng hai thanh mảnh, quầng sáng nhẹ. Không dùng cửa sổ hình mắt (người dùng đã bỏ).
- **Họa tiết bát giác**: mặt trời, mặt trăng (khuyết bằng mask), khói, tán anh đào.
- **Mỗi cảnh một màu chủ theo nhân vật**: Thanh Lam đêm ngọc (`#061a2b`→`#26c6e0`, cửa sổ `#fff3c4`), Xích Ảnh hoàng hôn đỏ (`#3d0f2e`→`#ff8a4c`, mái `#d0142f`), Hồng Liên bình minh hồng tím (`#7b6fd0`→`#ffd0dc`, mái `#ff6f9c`, anh đào `#ffb3cb`), Hắc Thạch rừng đá chạng vạng (`#121a1c`→`#6f8f86`, lửa lò `#3ddc84`, tre `#2f9e5b`).
- **Công trình theo nhân vật**: nhà chibi (chung), võ đường mái hai tầng (Xích Ảnh), tháp cung chân bắt chéo cắm cờ (Hồng Liên), lò rèn ống khói đá lửa xanh lá (Hắc Thạch). Cây: cây nhọn, anh đào bát giác, tre.
- **Nhân vật** đặt lệch một bên ở tiền cảnh, có bóng bầu dục mờ dưới chân, không che công trình chính.

## Bản 3D và game (`assets/3d/`)
- `nhan-vat-3d.html`: xem 4 nhân vật dạng 3D (Three.js r128), xoay nhiều góc, ảnh quay vòng 5 góc. Hình 2D được đùn khối (`ExtrudeGeometry`), viền đen bằng vỏ lật mặt (`BackSide`), vật liệu `MeshLambertMaterial` `flatShading`. Mặt quay về `+z`, sàn ở y=0.
- `vo-duong-3d.html`: mini game **Đấu Trường Hư Không** (tên file giữ từ bản Võ đường 3D; nhân vật thu nhỏ còn 70% bằng hằng số `PS`, giữ nguyên kiểu dáng).
  - Phím: mũi tên di chuyển; Space đánh thường bằng vũ khí; W nhảy (mũi tên + W: lộn nhào cao theo hướng); S giữ để hạ người (mũi tên + S: cúi lộn lăn sát đất); F chiêu đặc biệt (khi thanh năng lượng đầy); K đá (trên không thành đá bay); U đấm móc; I đá xoay; O lộn ngược; L giữ để đỡ; Shift lướt; Q/E xoay máy quay (hoặc quay người 45° ở chế độ bám lưng); C đổi chế độ máy quay; R đấu lại khi kết thúc. Phím trống: A, D, J, H (dự kiến dùng cho tổ hợp phím ra chiêu).
  - Điều hướng đòn: giữ mũi tên khi ra đòn thì quay ngay về hướng đó; không giữ thì tự ngắm đối thủ gần nhất phía trước.
  - Đánh thường theo vũ khí: Xích Ảnh chém kiếm (chém qua lại), Thanh Lam vung quạt bắn luồng gió nhỏ, Hồng Liên bắn tên (dừng ở mục tiêu đầu tiên), Hắc Thạch nện búa tạo vòng chấn động nhỏ.
  - Vai trò (`role` trong CH, bảng `ROLE`): `xa-thu` (Thanh Lam, Hồng Liên) tầm đánh thường 16 B; `can-chien` (Xích Ảnh, Hắc Thạch) 7 B. Nhân vật mới chỉ cần ghi role.
  - Nhảy: thường ~4 B, từ tư thế hạ người ~6 B, lộn nhào ~4,8 B (trọng lực 30).
- Chiêu đặc biệt trong game: Xích Ảnh Trảm (lướt để lại bóng đỏ, tia chớp lần lượt, tra kiếm "cạch"), Phong Vũ Phiến (nhảy xoay, ba luồng gió trăng khuyết kèm cánh hoa), Xuyên Tâm Tiễn (đứng nghiêng kéo cung, mũi tên xuyên thấu), Địa Chấn Chuỳ (nhảy cao nện búa, ba vòng sóng vàng, đá văng). Khi tung chiêu, máy quay lướt sang góc chéo.
  - **Đấu Trường Hư Không** (thay hẳn bản đồ phiêu lưu; ý tưởng gốc, không mô phỏng võ đài của tác phẩm nào): loạn chiến 4 người.
    - Võ đài bát giác lơ lửng, bán kính đỉnh `AR`=20 B, gồm 17 ô sàn: ô giữa (bán kính 7,5, không bao giờ vỡ), vòng 1 (8 ô tới 14 B), vòng 2 (8 ô tới 20 B, viền vàng). Hàm `octR`, `tileAt`, `onPlat`, `crackTile`.
    - Cảnh nền: khoảng không tím đậm `#140b24`, sao, mây tinh vân, mặt trời bát giác xa, 28 tảng đá trôi.
    - Người chơi chọn 1 nhân vật; 3 nhân vật còn lại do máy điều khiển (`aiStep`), ai cũng đánh tất cả. Mọi đấu sĩ dùng chung hệ động tác qua biến `P` (`setP`).
    - Chỉ bị loại khi rơi khỏi đài (y < −16). Mỗi người 100 máu; trúng đòn mất `pow×7` máu, lực văng tăng khi máu thấp (tối đa ×3,6). Đỡ (L) trước mặt: sát thương ×0,25, lực văng ×0,35.
    - Tự đi/lộn/lướt không rơi khỏi mép; chỉ bị đánh văng hoặc ô sàn sập mới rơi.
    - Sàn vỡ: các mốc 40/70/100/130/155 giây mỗi lần 3 ô nứt (nhấp nháy đỏ ~2,2 giây) rồi rơi, vòng 2 trước; Địa Chấn Chuỳ làm nứt ô nơi búa nện.
    - Đồng hồ 3:00; hết giờ ai còn trên đài và nhiều máu nhất thắng. Hạ đối thủ (người đánh cuối trong 5 giây) +100 điểm.
    - Máy điều khiển: xạ thủ giữ cự ly ~9 B, cận chiến áp sát ~2,3 B, đi vòng quanh mục tiêu; né đạn bằng nhảy hoặc lăn, đỡ đòn cận chiến, tung chiêu khi đủ năng lượng (hồi chậm hơn người chơi), tránh mép và ô đang nứt.
    - Máy quay 5 chế độ (phím C hoặc hàng nút, nhớ bằng localStorage `vd3d-cam`): Ngang tầm mắt (mặc định, sau vai phải), Sau lưng, Mắt nhân vật (ẩn thân), Trên cao, Toàn cảnh. Ba chế độ đầu điều khiển kiểu xe tăng: ←/→ xoay người, ↑ tiến, ↓ lùi.
    - Nhân vật thon: `SLIM=[.8,.88]` (bề ngang, bề dày), giữ chiều cao.
    - HUD: đồng hồ, bảng máu 4 đấu sĩ ("Bị loại"), thanh máu nổi trên đầu đối thủ, vòng màu dưới chân từng người.
