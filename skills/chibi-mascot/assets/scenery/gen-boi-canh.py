# Bối cảnh 2D phẳng hình học (theo ảnh mẫu) + nét riêng của đội chibi
import re,math,random,json,os
OUT='/home/user/boi-canh/out2';os.makedirs(OUT,exist_ok=True)
def pts(p): return ' '.join(f'{x:.1f},{y:.1f}' for x,y in p)
def F(p,c,op=1): return f'<polygon points="{pts(p)}" fill="{c}"'+(f' opacity="{op}"' if op!=1 else '')+'/>'
def octp(cx,cy,r,rot=22.5): return [(cx+r*math.cos(math.radians(rot+45*i)),cy+r*math.sin(math.radians(rot+45*i))) for i in range(8)]
EYE='M-8,-45 C-9,-56 -14,-67 -26,-69 C-36,-70 -42,-62 -41,-54 C-40,-46 -33,-42 -24,-42 C-17,-42 -8,-41 -8,-45Z'
def G(b,x=0,y=0,s=1,sx=None): return f'<g transform="translate({x:.1f},{y:.1f}) scale({s if sx is None else sx},{s})">{b}</g>'

def eyes(c,x,y,s=1):  # cửa sổ ô vuông sáng đèn, chia bốn ô bằng hai thanh mảnh
    w,h=56*s,36*s;fr=c['wallD']
    o=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{w*1.1:.1f}" ry="{h*1.1:.1f}" fill="{c["win"]}" opacity=".16"/>'
    o+=F([(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)],c['win'])
    o+=F([(x-1.5*s,y-h/2),(x+1.5*s,y-h/2),(x+1.5*s,y+h/2),(x-1.5*s,y+h/2)],fr)+F([(x-w/2,y-1.5*s),(x+w/2,y-1.5*s),(x+w/2,y+1.5*s),(x-w/2,y+1.5*s)],fr)
    return o
def smoke(c,x,y,s=1,n=3):
    o='';r=10
    for i in range(n):
        o+=F(octp(x+i*6*s,y-i*34*s-r*s,r*s),c['smoke'],.85-i*.12);y-=0;r*=1.45
    return o
def roof_chibi(c,w,h,y0,col,dark,top=None):
    t=top or w*.25
    p=[(-w-14,y0+6),(-w+2,y0-12),(-t,y0-h),(t,y0-h),(w-2,y0-12),(w+14,y0+6)]
    return F(p,col)+F([(0,y0-h),(t,y0-h),(w-2,y0-12),(w+14,y0+6),(0,y0+6)],dark,1)+F([(-w-12,y0+6),(w+12,y0+6),(w,y0-6),(-w,y0-6)],c['trim'])
def house(c,x,y,s=1):
    o=F([(-62,0),(62,0),(62,-84),(-62,-84)],c['wall'])+F([(0,0),(62,0),(62,-84),(0,-84)],c['wallD'])
    o+=F([(-14,0),(14,0),(14,-38),(-14,-38)],c['door'])
    o+=eyes(c,0,-58,1.1)
    o+=F([(44,-120),(62,-120),(62,-176),(44,-176)],c['roofD'])+smoke(c,53,-182,1)
    o+=roof_chibi(c,96,96,-84,c['roof'],c['roofD'],30)
    return G(o,x,y,s)
def dojo(c,x,y,s=1):
    o=F([(-90,0),(90,0),(90,-80),(-90,-80)],c['wall'])+F([(0,0),(90,0),(90,-80),(0,-80)],c['wallD'])
    o+=F([(-22,0),(22,0),(22,-48),(-22,-48)],c['door'])+eyes(c,-48,-44,.75)+eyes(c,48,-44,.75)
    o+=roof_chibi(c,118,70,-80,c['roof'],c['roofD'],80)+F([(-56,-150),(56,-150),(56,-170),(-56,-170)],c['wallD'])
    o+=roof_chibi(c,84,80,-170,c['roof'],c['roofD'],34)
    return G(o,x,y,s)
def tower(c,x,y,s=1):
    o=''
    for a,b in ((-44,-32),(32,44)): o+=F([(a,0),(b,0),(b*.7,-130),(a*.7,-130)],c['roofD'])
    o+=F([(-40,-20),(-34,-26),(36,-104),(30,-98)],c['roofD'])+F([(40,-20),(34,-26),(-36,-104),(-30,-98)],c['roofD'])
    o+=F([(-50,-130),(50,-130),(50,-180),(-50,-180)],c['wall'])+F([(0,-130),(50,-130),(50,-180),(0,-180)],c['wallD'])
    o+=eyes(c,0,-150,.8)
    o+=F([(-70,-174),(70,-174),(0,-262)],c['roof'])+F([(0,-262),(70,-174),(0,-174)],c['roofD'])+F([(-2,-262),(2,-262),(2,-290),(-2,-290)],c['roofD'])+F([(2,-290),(26,-284),(2,-276)],c['flag'])
    return G(o,x,y,s)
def forge(c,x,y,s=1):
    o=F([(-80,0),(80,0),(80,-80),(-80,-80)],c['wall'])+F([(0,0),(80,0),(80,-80),(0,-80)],c['wallD'])
    o+=F([(-30,0),(30,0),(30,-46),(18,-58),(-18,-58),(-30,-46)],c['door'])+f'<ellipse cx="0" cy="-20" rx="70" ry="44" fill="{c["fire"]}" opacity=".22"/>'+F([(-20,0),(20,0),(20,-30),(-20,-30)],c['fire'])
    o+=F([(42,-100),(66,-100),(66,-190),(42,-190)],c['roofD'])+smoke(c,54,-196,1.2,4)
    o+=roof_chibi(c,104,70,-80,c['roof'],c['roofD'],44)
    return G(o,x,y,s)
def pine(c,x,y,h,w=None,dark=None):
    w=w or h*.16;col=dark or c['tree']
    return F([(x-w,y),(x,y-h),(x+w,y)],col)+F([(x,y-h),(x+w,y),(x+w*.15,y)],c['treeD'] if dark is None else dark,.0 if dark else 1)
def sakura(c,x,y,s=1):
    o=F([(-8,0),(8,0),(6,-40),(22,-64),(14,-68),(2,-54),(-6,-74),(-14,-72),(-6,-40)],c['trunk'])
    for cx,cy,r in ((-30,-84,30),(22,-92,34),(-4,-118,32),(40,-62,22),(-46,-60,20)):o+=F(octp(cx,cy,r,0),c['bloom'])
    o+=F([(0,-150),(36,-126),(56,-92),(62,-62),(10,-66)],c['bloomD'],.55)
    return G(o,x,y,s)
def bamboo(c,x,y,h,s=1):
    o=F([(-6,0),(6,0),(6,-h),(-6,-h)],c['tree'])+F([(0,0),(6,0),(6,-h),(0,-h)],c['treeD'])
    for yy in range(50,h,56): o+=F([(-7,-yy),(7,-yy),(7,-yy-5),(-7,-yy-5)],c['treeD'])
    o+=F([(6,-h+30),(46,-h+12),(8,-h+42)],c['tree'])+F([(-6,-h+70),(-44,-h+60),(-8,-h+82)],c['tree'])
    return G(o,x,y,s)
def mountain(x,b,w,p,lit,dark):
    return F([(x-w,b),(x,p),(x+w*.3,b)],lit)+F([(x,p),(x+w,b),(x+w*.3,b)],dark)
def char(k,x,y,s=1):
    t=open(f''+os.path.join(os.path.dirname(os.path.abspath(__file__)),'../characters/')+'{k}.svg').read()
    inner=re.sub(r'^<svg[^>]*>|</svg>\s*$','',t.strip())
    inner=re.sub(r'id="([^"]+)"',lambda m:f'id="{k}{x:.0f}-{m.group(1)}"',inner);inner=re.sub(r'href="#([^"]+)"',lambda m:f'href="#{k}{x:.0f}-{m.group(1)}"',inner)
    return G(f'<ellipse cx="0" cy="40" rx="58" ry="9" fill="#000" opacity=".25"/>'+inner,x,y,s)

W,H=1600,900
def scene(c,uid,builds,ch):
    random.seed(uid)
    o=f'<defs><linearGradient id="sky{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["sky0"]}"/><stop offset="1" stop-color="{c["sky1"]}"/></linearGradient><radialGradient id="gl{uid}"><stop offset="0" stop-color="{c["glow"]}" stop-opacity=".45"/><stop offset="1" stop-color="{c["glow"]}" stop-opacity="0"/></radialGradient></defs>'
    o+=f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#sky{uid})"/>'
    if c.get('stars'):
        for i in range(90):
            x,y=random.uniform(0,W),random.uniform(0,520);r=random.choice([1.2,1.6,2.2,3])
            o+=F([(x,y-r),(x+r,y),(x,y+r),(x-r,y)],'#fff',random.uniform(.4,.9))
    mx,my,mr=c['orb']
    o+=f'<circle cx="{mx}" cy="{my}" r="{mr*4}" fill="url(#gl{uid})"/>'
    if c.get('moon'): o+=f'<mask id="mk{uid}"><rect x="0" y="0" width="{W}" height="{H}" fill="#fff"/>{F(octp(mx+mr*.45,my-mr*.3,mr*.88),"#000")}</mask><g mask="url(#mk{uid})">{F(octp(mx,my,mr),c["orbC"])}</g>'
    else: o+=F(octp(mx,my,mr),c['orbC'])
    for cl in c.get('clouds',[]):
        x,y,s=cl;o+=G(F([(-90,0),(90,0),(76,-22),(40,-30),(20,-54),(-20,-58),(-44,-40),(-76,-30)],c['cloud']),x,y,s)
    for x,b,w,p in ((300,620,420,300),(820,640,380,360),(1350,620,460,280)): o+=mountain(x,b,w,p,*c['far'])
    for x,b,w,p in ((120,660,300,470),(1050,660,330,450),(1550,660,260,500)): o+=mountain(x,b,w,p,*c['mid'])
    # đồi giữa: chỗ đặt nhà
    o+=F([(0,660),(W,660),(W,H),(0,H)],c['hill'][0])+F([(560,660),(W,660),(W,760),(980,760)],c['hill'][1])+F([(0,700),(420,660),(560,660),(260,760),(0,780)],c['hill'][1],.6)
    for b in builds: o+=b(c)
    # tiền cảnh: đồi tối chéo + cây nhọn
    o+=F([(0,760),(700,860),(W,780),(W,H),(0,H)],c['front'][0])+F([(0,760),(700,860),(420,H),(0,H)],c['front'][1])+F([(1100,820),(W,780),(W,H),(1250,H)],c['front'][1],.7)
    for x,h in c.get('spikes',[]): o+=F([(x-h*.1,H+10),(x,H-h),(x+h*.1,H+10)],c['spike'])
    for k,x,y,s in ch: o+=char(k,x,y,s)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img">{o}</svg>'

PAL={
 'lam':dict(name='Đêm ngọc · Thanh Lam',sky0='#061a2b',sky1='#26c6e0',glow='#7fe7ff',stars=1,moon=1,orb=(260,190,54),orbC='#ffffff',moonCut='#0b2d44',
   far=('#2a8ed0','#2276b8'),mid=('#1d5f97','#174c7c'),hill=('#16385a','#102b47'),front=('#0f2238','#0a1828'),spike='#08121e',
   wall='#143a5e',wallD='#10304e',roof='#0d2741',roofD='#091d31',trim='#0a1e33',door='#0b1d30',win='#fff3c4',smoke='#8fe6ff',tree='#0f2a44',treeD='#0a1f33',flag='#ff6f9c',
   spikes=[(80,300),(170,380),(260,220),(1340,260),(1450,340),(1540,240)]),
 'xich':dict(name='Hoàng hôn đỏ · Xích Ảnh',sky0='#3d0f2e',sky1='#ff8a4c',glow='#ffd27a',orb=(1180,470,92),orbC='#ffd27a',clouds=[(380,240,1.3),(980,170,1)],cloud='#ff9a6a',
   far=('#c2455a','#a33450'),mid=('#8e2440','#741c36'),hill=('#5a1430','#470f27'),front=('#3a0c22','#2a0819'),spike='#1f0612',
   wall='#5a1430',wallD='#4a0f27',roof='#d0142f',roofD='#9e0f24',trim='#3a0a1a',door='#2a0715',win='#ffe08a',smoke='#ffb38a',tree='#4a1028',treeD='#380b1e',flag='#f5b915',
   spikes=[(70,280),(200,200),(1420,300),(1520,220)]),
 'lien':dict(name='Bình minh hồng · Hồng Liên',sky0='#7b6fd0',sky1='#ffd0dc',glow='#ffffff',orb=(1260,250,60),orbC='#fff6ec',clouds=[(300,200,1.1),(820,280,.8),(1450,150,.7)],cloud='#ffe6ee',
   far=('#c9b4f0','#b39ce4'),mid=('#a88ad8','#9273c8'),hill=('#8f6bbd','#7a58a8'),front=('#62428e','#513576'),spike='#432c63',
   wall='#f7f2fb',wallD='#ddd0ec',roof='#ff6f9c',roofD='#e0558a',trim='#7a3a66',door='#6b4f8e',win='#fff7d6',smoke='#ffffff',tree='#7a58a8',treeD='#664694',trunk='#6b4060',bloom='#ffb3cb',bloomD='#ff6f9c',flag='#d0142f',
   spikes=[]),
 'thach':dict(name='Rừng đá chạng vạng · Hắc Thạch',sky0='#121a1c',sky1='#6f8f86',glow='#3ddc84',stars=1,orb=(300,230,44),orbC='#e8f5ee',moon=1,moonCut='#24322f',
   far=('#5d7470','#4b605c'),mid=('#3c4f4b','#30413e'),hill=('#2b3a37','#22302d'),front=('#1a2422','#121b19'),spike='#0c1312',
   wall='#2f3a3c',wallD='#263032',roof='#2a2a33',roofD='#1c1c23',trim='#111116',door='#17171c',win='#d8ffe6',smoke='#b9c7c2',fire='#3ddc84',tree='#2f9e5b',treeD='#1f7442',flag='#3ddc84',
   spikes=[(90,320),(1500,300)]),
}
SC={
 'lam':scene(PAL['lam'],'lam',[lambda c:house(c,640,660,1.15),lambda c:house(c,960,660,.8),lambda c:pine(c,500,662,150)+pine(c,1110,662,190)+pine(c,1180,662,130)],[('lam',1240,800,.78)]),
 'xich':scene(PAL['xich'],'xich',[lambda c:dojo(c,760,660,1.25),lambda c:house(c,1120,660,.75),lambda c:pine(c,480,662,170)+pine(c,1300,662,150)],[('xich',330,800,.78)]),
 'lien':scene(PAL['lien'],'lien',[lambda c:tower(c,1000,660,1.05),lambda c:house(c,560,660,.9),lambda c:sakura(c,760,662,1.3)+sakura(c,1260,662,1)+sakura(c,380,662,.9)],[('lien',250,800,.78)]),
 'thach':scene(PAL['thach'],'thach',[lambda c:forge(c,740,660,1.25),lambda c:bamboo(c,420,662,300)+bamboo(c,460,662,240)+bamboo(c,1120,662,320)+bamboo(c,1165,662,250),lambda c:house(c,1000,660,.7)],[('thach',1330,800,.78)]),
}
for k,v in SC.items(): open(f'{OUT}/canh-{k}.svg','w').write(v)
# bảng chi tiết dựng: mỗi thành phần trên nền trơn của bảng màu Thanh Lam
c=PAL['lam']
def card(body,vb): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img">{body}</svg>'
PARTS=[('Nhà chibi','Mái to hơn thân, hai đầu hất lên; cửa sổ vuông sáng đèn; khói bát giác.',card(house(PAL['lam'],0,0,1),'-130 -290 260 310')),
 ('Võ đường','Mái hai tầng, tầng trên nhỏ hơn; hai cửa sổ sáng hai bên cửa chính.',card(dojo(PAL['xich'],0,0,1),'-150 -270 300 290')),
 ('Tháp cung','Chân bắt chéo, chòi có một cửa sổ sáng, mái nhọn cắm cờ.',card(tower(PAL['lien'],0,0,1),'-90 -300 180 310')),
 ('Lò rèn','Mái thấp rộng, cửa lò phát sáng xanh lá, khói bốc cao.',card(forge(PAL['thach'],0,0,1),'-130 -350 260 360')),
 ('Cây nhọn','Tam giác cao mảnh, nửa phải tối hơn.',card(pine(PAL['lam'],0,0,200),'-60 -210 120 220')),
 ('Anh đào','Tán là các khối bát giác chồng nhau.',card(sakura(PAL['lien'],0,0,1.2),'-100 -200 200 210')),
 ('Tre','Thân thẳng, đốt là vạch tối, lá tam giác.',card(bamboo(PAL['thach'],0,0,240),'-60 -250 120 260')),
 ('Núi chia mặt','Mặt trái sáng, mặt phải tối, đường chia lệch từ đỉnh xuống.',card(mountain(0,0,150,-170,*PAL['lam']['far']),'-160 -180 320 190'))]
json.dump({'scenes':{k:(PAL[k]['name'],v) for k,v in SC.items()},'parts':PARTS,'pal':{k:{kk:vv for kk,vv in v.items() if isinstance(vv,str) and vv.startswith('#')} for k,v in PAL.items()}},open(OUT+'/data.json','w'))
print('ok')
