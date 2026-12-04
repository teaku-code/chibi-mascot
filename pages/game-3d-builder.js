const KH=3/80, KB=1/40;
const hp=(x,y)=>[x*KH,1.5+(-20-y)*KH];   // hệ toạ độ đầu
const bp=(x,y)=>[x*KB,.5+(20-y)*KB];     // hệ toạ độ thân
const pts=(s,f)=>s.trim().split(/\s+/).map(q=>{const [x,y]=q.split(',').map(Number);return f(x,y)});
const mirror=s=>s.trim().split(/\s+/).map(q=>{const [x,y]=q.split(',');return (-x)+','+y}).join(' ');
const mats={};
const mat=c=>mats[c]||(mats[c]=new T3.MeshLambertMaterial({color:c,flatShading:true}));
const black=new T3.MeshBasicMaterial({color:0x111111,side:T3.BackSide});
const OUT=.045;
const hull=(geo)=>{geo.computeBoundingBox();const b=geo.boundingBox,c=new T3.Vector3(),s=new T3.Vector3();b.getCenter(c);b.getSize(s);
 const g=geo.clone();g.translate(-c.x,-c.y,-c.z);g.scale((s.x+2*OUT)/Math.max(s.x,.001),(s.y+2*OUT)/Math.max(s.y,.001),(s.z+2*OUT)/Math.max(s.z,.001));g.translate(c.x,c.y,c.z);return new T3.Mesh(g,black)};
const add=(grp,geo,col,outline=true)=>{const m=new T3.Mesh(geo,mat(col));grp.add(m);if(outline)grp.add(hull(geo));return m};
const shapeOf=p=>{const s=new T3.Shape();p.forEach(([x,y],i)=>i?s.lineTo(x,y):s.moveTo(x,y));s.closePath();return s};
const ext=(grp,s,f,z0,z1,col,outline=true)=>{const g=new T3.ExtrudeGeometry(shapeOf(pts(s,f)),{depth:z1-z0,bevelEnabled:false});g.translate(0,0,z0);return add(grp,g,col,outline)};
// mắt: đường cong bo tròn giống bản 2D
const lensShape=(sx)=>{const P=(x,y)=>hp(x*sx,y);const s=new T3.Shape();s.moveTo(...P(-8,-45));
 s.bezierCurveTo(...P(-9,-56),...P(-14,-67),...P(-26,-69));s.bezierCurveTo(...P(-36,-70),...P(-42,-62),...P(-41,-54));
 s.bezierCurveTo(...P(-40,-46),...P(-33,-42),...P(-24,-42));s.bezierCurveTo(...P(-17,-42),...P(-8,-41),...P(-8,-45));return s};
const ZF=1.5; // mặt trước của đầu
const addEyes=grp=>{for(const sx of [1,-1]){const sh=lensShape(sx);
  const w=new T3.Mesh(new T3.ExtrudeGeometry(sh,{depth:.04,bevelEnabled:false}),new T3.MeshBasicMaterial({color:0xffffff}));w.position.z=ZF+.03;grp.add(w);
  const g2=new T3.ExtrudeGeometry(sh,{depth:.02,bevelEnabled:false});g2.computeBoundingBox();const c=new T3.Vector3();g2.boundingBox.getCenter(c);g2.translate(-c.x,-c.y,0);g2.scale(1.22,1.2,1);g2.translate(c.x,c.y,0);
  const o=new T3.Mesh(g2,new T3.MeshBasicMaterial({color:0x111111}));o.position.z=ZF+.015;grp.add(o)}};
const flat=(grp,s,col,z=ZF+.02,f=hp,d=.03)=>{const g=new T3.ExtrudeGeometry(shapeOf(pts(s,f)),{depth:d,bevelEnabled:false});const m=new T3.Mesh(g,new T3.MeshBasicMaterial({color:col}));m.position.z=z;grp.add(m);return m};
const seg=(grp,a,b,th,col,z0,z1)=>{const [x1,y1]=hp(...a),[x2,y2]=hp(...b);const L=Math.hypot(x2-x1,y2-y1);const g=new T3.BoxGeometry(L+th*.6,th,z1-z0);const m=add(grp,g,col);m.position.set((x1+x2)/2,(y1+y2)/2,(z0+z1)/2);m.rotation.z=Math.atan2(y2-y1,x2-x1);
 grp.children[grp.children.length-1].position.copy(m.position);grp.children[grp.children.length-1].rotation.copy(m.rotation)};
const SKIN='#f3cfa3';
const FACE='-38,-96 38,-96 52,-80 54,-48 40,-24 0,-18 -40,-24 -54,-48 -52,-80';
const MOUTH='-10,-35 10,-35 5,-26 -5,-26';
const BLUSH=['-44,-38 -32,-38 -34,-32 -46,-32','44,-38 32,-38 34,-32 46,-32'];

const CH=[
{k:'xich',role:'can-chien',name:'Xích Ảnh',col:'#d0142f',hand:'#2a2a33',shoe:'#2a2a33',sole:'#c3c7d4',noMouth:1,
 build(h,b){
  ext(h,'-56,-58 -70,-94 -46,-92 -44,-122 -20,-104 0,-132 18,-106 42,-122 44,-92 70,-94 56,-58',hp,-1.8,1.0,'#eceef4');
  ext(h,'-55,-66 -57,-98 -30,-108 0,-112 30,-108 57,-98 55,-66 46,-84 36,-72 24,-88 12,-74 0,-90 -12,-74 -24,-88 -36,-72 -46,-84',hp,.9,1.75,'#f7f8fb');
  ext(h,'-57,-38 -24,-40 0,-35 24,-40 57,-38 58,-24 44,-14 -44,-14 -58,-24',hp,-1.72,1.78,'#d0142f');
  ext(h,'42,-34 49,-27 42,-20 35,-27',hp,1.78,1.9,'#f5b915');
  for(const s of ['-40,-27 -14,-30 -14,-28 -40,-25','-24,-20 4,-22 4,-20 -24,-18'])flat(h,s,'#8e0b20',1.79);
  // vạt khăn bay ra sau
  const sc=new T3.Group();ext(sc,'0,0 -84,-30 -68,-6 -96,2 -10,24',bp,-.04,.04,'#a80f28');sc.position.set(-.1,1.15,-1.5);sc.rotation.y=-Math.PI/2*.85;sc.rotation.z=-.1;h.add(sc);
  ext(b,'-30,-18 30,-18 56,30 30,24 0,34 -30,24 -56,30',bp,-.78,-.62,'#8e0b20');
  ext(b,'-32,-22 32,-22 44,20 -44,20',bp,-.7,.7,'#d0142f');
  ext(b,'-10,-22 10,-22 12,20 -12,20',bp,.7,.76,'#2a2a33');ext(b,'-12,4 12,4 12,11 -12,11',bp,.76,.82,'#c3c7d4');}},
{k:'lam',role:'xa-thu',name:'Thanh Lam',col:'#18a39a',hand:SKIN,shoe:'#1d2b4f',sole:'#ff6f91',blush:1,
 build(h,b){
  ext(h,'-58,-90 -40,-108 0,-114 40,-108 58,-90 62,-30 50,-12 40,-24 -40,-24 -50,-12 -62,-30',hp,-1.8,1.0,'#24407f');
  const pig='-56,-92 -82,-102 -92,-74 -86,-44 -76,-54 -70,-38 -60,-64';ext(h,pig,hp,-.7,.5,'#24407f');ext(h,mirror(pig),hp,-.7,.5,'#24407f');
  ext(h,'-56,-64 -58,-98 -30,-110 0,-114 30,-110 58,-98 56,-64 48,-82 30,-72 16,-92 -10,-74 -26,-92 -40,-72 -48,-84',hp,.9,1.75,'#24407f');
  ext(h,'-64,-98 -54,-98 -54,-86 -64,-86',hp,-.3,.3,'#ff6f91');ext(h,'54,-98 64,-98 64,-86 54,-86',hp,-.3,.3,'#ff6f91');
  for(const [dx,dy] of [[0,-10],[10,0],[0,10],[-10,0]])ext(h,`${36+dx-4},${-104+dy} ${36+dx+4},${-104+dy-4} ${36+dx+4},${-104+dy+4}`.replace(/(\S+),(\S+) (\S+),(\S+) (\S+),(\S+)/,`${36+dx},${-104+dy-6} ${36+dx+6},${-104+dy} ${36+dx},${-104+dy+6} ${36+dx-6},${-104+dy}`),hp,1.76,1.86,'#ff9ab5');
  ext(h,'33,-107 39,-107 39,-101 33,-101',hp,1.84,1.92,'#f5b915');
  ext(b,'-28,-22 28,-22 50,20 -50,20',bp,-.7,.7,'#18a39a');ext(b,'-12,-22 12,-22 0,-6',bp,.7,.76,'#ffffff');ext(b,'-37,4 37,4 38,11 -38,11',bp,-.74,.74,'#ff6f91');}},
{k:'lien',role:'xa-thu',name:'Hồng Liên',col:'#c8102e',hand:SKIN,shoe:'#f7f7f2',sole:'#8a5230',blush:1,
 build(h,b){
  ext(h,'-20,-108 -14,-130 14,-130 20,-108',hp,-.9,.3,'#ff7aa8');ext(h,'-22,-120 22,-120 20,-113 -20,-113',hp,-.95,.35,'#d0142f');
  ext(h,'-60,-88 -40,-108 0,-114 40,-108 60,-88 62,-40 48,-34 -48,-34 -62,-40',hp,-1.8,1.0,'#ff7aa8');
  ext(h,'-56,-70 -58,-98 -30,-110 0,-114 30,-110 58,-98 56,-70 48,-88 22,-98 0,-96 -22,-98 -48,-88',hp,.9,1.75,'#ff7aa8');
  ext(h,'-4,-104 6,-100 0,-84 -8,-62 -14,-66 -12,-84',hp,1.55,1.85,'#ff7aa8');
  ext(b,'-30,-22 30,-22 34,4 -34,4',bp,-.66,.66,'#f7f7f2');
  ext(b,'-36,0 36,0 50,20 -50,20',bp,-.76,.76,'#23284a');
  ext(b,'-30,-20 -10,-14 -12,2 -32,-2',bp,.66,.74,'#1c1c24');ext(b,'-12,-22 2,-22 16,4 6,4',bp,.66,.72,'#f7f7f2');}},
{k:'thach',role:'can-chien',name:'Hắc Thạch',col:'#2f9e5b',hand:SKIN,shoe:'#f2f2f2',sole:'#2f9e5b',
 build(h,b){
  ext(h,'-58,-58 -72,-100 -48,-96 -40,-128 -16,-108 4,-136 20,-108 46,-126 46,-96 72,-98 58,-58',hp,-1.8,1.0,'#26262e');
  ext(h,'-55,-66 -57,-98 -30,-108 0,-112 30,-108 57,-98 55,-66 42,-82 28,-70 14,-90 -2,-74 -18,-92 -32,-72 -44,-86',hp,.9,1.75,'#26262e');
  const P=[[-60,-66],[-58,-108],[0,-124],[58,-108],[60,-66]];for(let i=0;i<4;i++)seg(h,P[i],P[i+1],.14,'#3b3b45',-.12,.12);
  ext(h,'-74,-80 -54,-80 -54,-44 -74,-44',hp,-.5,.5,'#2f9e5b');ext(h,'54,-80 74,-80 74,-44 54,-44',hp,-.5,.5,'#2f9e5b');
  const band=flat(h,'-10,-5 10,-5 10,5 -10,5','#f0c49a',ZF+.02,(x,y)=>hp(x,y),.04);band.position.set(36*KH,-(-30+20)*KH*0+(1.5+10*KH)-1.5+0,ZF+.02);
  band.geometry.translate(-0,0,0);band.position.set(0,0,ZF+.02);band.geometry=new T3.ExtrudeGeometry(shapeOf(pts('26,-34 44,-40 46,-32 28,-26',hp)),{depth:.04,bevelEnabled:false});
  ext(b,'-40,-30 40,-30 46,-6 0,4 -46,-6',bp,-.82,-.6,'#1f7442');
  ext(b,'-32,-22 32,-22 40,20 -40,20',bp,-.7,.7,'#2f9e5b');ext(b,'-1.5,-6 1.5,-6 1.5,20 -1.5,20',bp,.7,.75,'#111111');ext(b,'-12,-22 12,-22 0,-6',bp,.7,.76,'#26262e');}}];

const makeChar=c=>{const root=new T3.Group(),head=new T3.Group(),body=new T3.Group();
 ext(head,FACE,hp,-ZF,ZF,SKIN);addEyes(head);
 if(c.blush)for(const s of BLUSH)flat(head,s,'#ff9aa8');
 if(!c.noMouth)flat(head,MOUTH,'#8c1d22');
 c.build(head,body);
 const FOOT='-30,14 -4,14 -2,40 -60,40 -64,30 -50,20',SOLE='-63,33 -2,33 -2,40 -60,40';
 const feet=[];for(const s of [1,-1]){const f=new T3.Group(),inner=new T3.Group();ext(inner,s>0?FOOT:mirror(FOOT),bp,-.45,.6,c.shoe);ext(inner,s>0?SOLE:mirror(SOLE),bp,-.47,.62,c.sole);const cx=-.8*s,cy=.3;inner.position.set(-cx,-cy,0);f.add(inner);f.position.set(cx,cy,0);f.userData.base=f.position.clone();root.add(f);feet.push(f)}
 const hands=[];for(const s of [-1,1]){const g=new T3.IcosahedronGeometry(.42,0);const hg=new T3.Group();add(hg,g,c.hand);hg.position.set(s*1.5,.85,.9);root.add(hg);hands.push(hg)}
 root.add(body);root.add(head);
 
 root.userData={head,body,hands,feet,c};return root};

