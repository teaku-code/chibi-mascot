import json,os
HERE=os.path.dirname(os.path.abspath(__file__))
D=json.load(open(os.path.join(HERE,'data.json')))
NAMES={'wall':'Tường','roof':'Mái','win':'Cửa sổ sáng','sky0':'Trời cao','sky1':'Chân trời','smoke':'Khói'}
def sw(pal): return ''.join(f'<li><i style="background:{pal[k]}"></i>{v}<code>{pal[k]}</code></li>' for k,v in NAMES.items() if k in pal)
scenes=''.join(f'<figure class="sc"><div class="art">{svg}</div><figcaption><b>{name}</b><ul class="sw">{sw(D["pal"][k])}</ul></figcaption></figure>' for k,(name,svg) in D['scenes'].items())
parts=''.join(f'<figure class="pt"><div class="pa">{svg}</div><figcaption><b>{t}</b><span>{d}</span></figcaption></figure>' for t,d,svg in D['parts'])
html=f'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Phong cách bối cảnh</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;700;800&display=swap" rel="stylesheet">
<style>
/* VOICE: gọn, như sổ tay phong cách của một studio nhỏ
   IDEA: phong cảnh phẳng hình học làm nền, nhân vật viền đen đứng nổi lên trên
   PICTURE: bốn cảnh lớn, mỗi cảnh mang màu một nhân vật
   COLOUR and TYPE: nền tối trung tính để tranh nổi; Baloo 2
   LAYOUT: tiêu đề, quy tắc, bốn cảnh kèm bảng màu, các chi tiết dựng */
:root{{color-scheme:light dark;--bg:light-dark(#f6f3ef,#121114);--card:light-dark(#fff,#1d1b20);--ink:light-dark(#17151a,#f1eef4);--mut:light-dark(#5e5862,#b3acb8);--line:light-dark(#e4ddd6,#302c34)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Baloo 2",system-ui,sans-serif}}
.wrap{{max-width:1180px;margin:0 auto;padding:clamp(24px,4vw,52px) max(4vw,16px)}}
h1{{font-size:clamp(34px,5vw,52px);line-height:1.05;margin:0 0 8px;text-wrap:balance}}
h2{{font-size:26px;margin:40px 0 12px}}
p{{color:var(--mut);max-width:68ch;margin:.3em 0}}
.rules{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;padding:0;margin:16px 0 0;list-style:none;counter-reset:r}}
.rules li{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 14px;counter-increment:r}}
.rules li::before{{content:counter(r);display:inline-grid;place-items:center;width:26px;height:26px;border-radius:7px;background:var(--ink);color:var(--bg);font-weight:800;margin-right:8px;font-size:14px}}
.rules b{{font-size:17px}}.rules span{{display:block;color:var(--mut);margin-top:4px}}
.sc{{margin:0 0 22px}}.art svg{{display:block;width:100%;height:auto;border-radius:16px}}
.sc figcaption{{display:flex;flex-wrap:wrap;gap:6px 18px;align-items:center;margin-top:8px}}.sc figcaption b{{font-size:19px;margin-right:6px}}
.sw{{display:flex;flex-wrap:wrap;gap:6px 14px;list-style:none;padding:0;margin:0;font-size:14px;color:var(--mut)}}
.sw li{{display:flex;align-items:center;gap:6px}}.sw i{{width:18px;height:18px;border-radius:5px;border:1px solid var(--line)}}.sw code{{font-size:12px;opacity:.85}}
.parts{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}}
.pt{{margin:0;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px}}
.pa{{background:#d6dee8;border-radius:10px;padding:10px;height:190px;display:grid;place-items:center}}.pa svg{{max-height:170px;max-width:100%}}
.pt b{{display:block;margin-top:6px}}.pt span{{color:var(--mut);font-size:14px}}
</style></head><body><main class="wrap">
<h1>Phong cách bối cảnh: phẳng, hình học, có nét riêng</h1>
<p>Phong cảnh vẽ phẳng bằng các mảng hình học, nhiều lớp núi đồi, ánh sáng chia mặt rõ ràng. Nhân vật giữ viền đen dày nên luôn nổi lên trên nền. Phần riêng của đội nằm ở mái nhà chibi to hất góc, họa tiết bát giác và màu chủ theo từng nhân vật.</p>
<h2>Quy tắc</h2>
<ol class="rules">
<li><b>Nền không viền</b><span>Núi, đồi, nhà, cây là mảng màu phẳng, không viền đen. Chỉ nhân vật có viền 5–6px, nên nhân vật tách hẳn khỏi nền.</span></li>
<li><b>Mỗi vật hai mặt</b><span>Mặt trái sáng, mặt phải tối, đường chia lệch từ đỉnh xuống. Cùng hướng sáng với bóng phẳng trên nhân vật.</span></li>
<li><b>Ba đến năm lớp xa gần</b><span>Núi xa sáng nhất, đồi giữa đậm dần, tiền cảnh gần như đen. Chỉ trời và quầng sáng được chuyển màu.</span></li>
<li><b>Mái nhà chibi</b><span>Mái to, cao gần bằng thân nhà, dốc thẳng, hai đầu hiên hất lên, có dải viền hiên tối.</span></li>
<li><b>Cửa sổ sáng đèn</b><span>Cửa sổ là ô vuông màu sáng chia bốn ô bằng hai thanh mảnh, có quầng sáng nhẹ. Là điểm sáng nhất trên mỗi công trình.</span></li>
<li><b>Họa tiết bát giác</b><span>Mặt trời, mặt trăng, khói, tán cây đều là khối bát giác, giống võ đài và bàn tay nhân vật.</span></li>
<li><b>Mỗi cảnh một màu chủ</b><span>Cả cảnh nhuộm theo màu nhân vật chính: ngọc cho Thanh Lam, đỏ cho Xích Ảnh, hồng tím cho Hồng Liên, xanh rêu và lửa xanh lá cho Hắc Thạch.</span></li>
<li><b>Nhân vật ở tiền cảnh</b><span>Đặt nhân vật lệch sang một bên ở lớp gần nhất, có bóng bầu dục mờ dưới chân, không che công trình chính.</span></li>
</ol>
<h2>Bốn cảnh mẫu</h2>
{scenes}
<h2>Chi tiết dựng</h2>
<p>Các khối ghép thành cảnh, vẽ riêng để tái sử dụng.</p>
<div class="parts">{parts}</div>
</main></body></html>'''
open(os.path.join(HERE,'..','..','..','..','pages','boi-canh.html'),'w').write(html)
print(len(html))
