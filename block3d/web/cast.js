// الطاقم المشترك + أمزجة الإضاءة للشخصيات (تطابق خبز المشاهد)
import {MOOD} from './eng.js';
export const SK={a:'#edb990',b:'#d99b6c',c:'#f3c9a4',d:'#c4875a'};

const c=(o)=>o;
export const CAST={
 yusuf:{k:.80,hk:1.10,head:['h_boy'],wear:['stripes'],c:{skin:SK.a,main:'#e8a02c',second:'#3a4a6a',trim:'#fff4dc',pants:'#3c5a86',shoe:'#d8483a',hair:'#3a2216'},face:{iris:'#6a4220',brow:'#2e1a10',lidC:'#dba47a',freck:1}},
 noor:{f:1,k:.62,hk:1.24,head:['h_girl','h_girl_t'],wear:['dressS'],bare:0,c:{skin:SK.c,main:'#e87a9a',second:'#e87a9a',trim:'#fff0d8',pants:'#f0d8e0',shoe:'#fff',hair:'#5a321c'},face:{iris:'#4a6a3a',lash:1,blush:1,brow:'#4a2816',eyeS:1.08}},
 mom:{f:1,head:['h_mom'],wear:['coat','coatS'],c:{skin:SK.a,main:'#c8402f',second:'#2c3450',coat:'#b8452f',coat2:'#8a2f22',trim:'#f4e4c8',pants:'#2c3450',shoe:'#4a2a1c',hair:'#4a2616',btn:'#e8c060'},face:{iris:'#5a3a1c',lash:1,blush:1,lip:'#a8323a',brow:'#3a1e10',mascara:1}},
 dad:{head:['h_short','stache'],c:{skin:SK.b,main:'#4a7a5a',second:'#2c3440',pants:'#3a3f4c',shoe:'#3a2a20',hair:'#2a1a12'},face:{iris:'#4a2e18'}},
 um:{f:1,k:.94,head:['scarf','glasses'],wear:['robeS'],c:{skin:SK.b,main:'#5a4a7a',second:'#5a4a7a',coat:'#d8c8a0',trim:'#c8b0e0',pants:'#3a3050',shoe:'#4a3428'},face:{iris:'#4a3420',wrink:1,brow:'#a89a90'}},
 tea:{head:['h_bald','glasses','stache'],wear:['tiebow'],c:{skin:SK.c,main:'#b8c8d8',second:'#4a5468',pants:'#4a5468',shoe:'#2a2420',hair:'#8a8078',tie:'#c8402f'},face:{iris:'#3a5a7a',brow:'#8a8078'}},
 off:{head:['officercap','h_short'],wear:['coat','coatS'],c:{skin:SK.d,coat:'#6a7280',coat2:'#4a525e',main:'#3a4250',second:'#3a4250',pants:'#3a4250',shoe:'#1e2026',hair:'#22201e',btn:'#d8dce4'},face:{iris:'#3a3a42',bags:1}},
 girl:{f:1,k:.8,hk:1.1,head:['h_pony','h_pony_t'],wear:['hoodie'],c:{skin:SK.c,main:'#4a9ab0',second:'#2f6f80',trim:'#fff',pants:'#5a4a6a',shoe:'#fff',hair:'#b8622a'},face:{iris:'#3a7a5a',lash:1,freck:1,brow:'#8a4418'}},
 bag:{k:.8,hk:1.1,head:['bag'],wear:['hoodie'],c:{skin:SK.a,coat:'#c9a26a',main:'#d8573a',second:'#a83e28',pants:'#3c5a86'},face:{}},
 curl:{k:.8,hk:1.1,head:['h_curly'],wear:['vest'],short:1,shorts:1,c:{skin:'#a86a42',coat:'#e88a2a',main:'#f4efe0',second:'#3a6a86',pants:'#3a6a86',sock:'#fff',shoe:'#2c2c34',hair:'#1c1412'},face:{iris:'#3a2010'}}};
Object.assign(CAST,{
 zair:{k:1.12,noface:1,c:{skin:'#7286b0',main:'#3a486a',second:'#2c3856',trim:'#3a486a',pants:'#2c3856',shoe:'#161c2c',sole:'#161c2c',hair:'#2c3650'},face:{}},
 hdad:{head:['h_short'],c:{skin:SK.c,main:'#6a7fb8',second:'#4a4438',pants:'#5a5040',shoe:'#3a2a20',hair:'#8a5a30'},face:{iris:'#3a6a8a',brow:'#6a4420'}},
 hmom:{f:1,head:['h_bun'],wear:['dressS'],c:{skin:SK.c,main:'#d8b04a',second:'#d8b04a',trim:'#fff',pants:'#e8d8c0',shoe:'#8a4a30',hair:'#7a4a24'},face:{iris:'#3a6a4a',lash:1,brow:'#5a3418'}},
 hboy:{k:.82,hk:1.1,head:['h_curly'],wear:['hoodie'],c:{skin:SK.c,main:'#c8503a',second:'#8a3628',pants:'#3a4a6a',shoe:'#eee',hair:'#6a4020'},face:{iris:'#4a5a2a'}},
 hgirl:{f:1,k:.68,hk:1.2,head:['h_pony','h_pony_t'],wear:['dressS'],c:{skin:SK.c,main:'#6ab0a0',second:'#6ab0a0',trim:'#fff',pants:'#fff',shoe:'#c8503a',hair:'#8a5a30'},face:{iris:'#3a5a8a',lash:1}},
 mask:{head:['h_bald'],wear:['tiebow'],c:{skin:'#e9dcae',main:'#b8c8d8',second:'#4a5468',pants:'#4a5468',shoe:'#2a2420',hair:'#c8c4b8',tie:'#c8402f'},face:{iris:'#8a8a6a',brow:'#8a8468',creepW:70}},
});
// أمزجة: الأسماء تطابق خبز المشهد، أو bake: تحدد أي خبز
const mk=(n,o)=>MOOD[n]=o;
mk('night',{key:[[-.45,.8,.5],'#a8bcff',1.15],hemi:['#5a78c8','#26304a',1.15],pts:[[[1.25,2.5,.9],'#ffb45a',3.4]],fill:['#ffe0c4',1.0],rim:['#7fa4ff',.85],fog:['#1c2c58',.012,.6],sky:['#0c1534','#2c4686',1],moon:[[.35,.42,-.8],.9986,'#e8eeff'],sh:.45,gr:{exp:1.22,bloom:.75,sat:1.12,lift:'#0a1230'}});
mk('dusk',{key:[[-.75,.45,-.35],'#ffa066',2.0],hemi:['#a898e8','#5a4450',1.35],pts:[[[.95,2.15,.75],'#ffb45a',3]],rim:['#ff9a60',.8],fog:['#b87a80',.010,.4],sky:['#5a5aa8','#ff9a62',.1],moon:[[-.62,.10,-.78],.9965,'#ffd8a0'],sh:.42,gr:{exp:1.0,bloom:.6,sat:1.12,lift:'#1a1028'}});
mk('day',{key:[[-.45,.75,.55],'#fff0d2',2.9],hemi:['#a8ccff','#7a7a50',1.55],pts:[],rim:['#cfe4ff',.4],fog:['#b8dcf4',.006,.1],sky:['#4a9ae8','#cfeaff',0],moon:[[.5,.6,-.6],2,'#fff'],sh:.42,gr:{exp:.86,bloom:.35,sat:1.16,vig:.28,lift:'#101820'}});
mk('dawn',{key:[[.8,.5,-.2],'#ffc08a',2.1],hemi:['#b8b0f0','#6a5a58',1.4],pts:[],rim:['#ffc890',.8],fog:['#d0a8b8',.014,.5],sky:['#7a88c8','#ffc898',.05],moon:[[.72,.10,-.68],.9968,'#fff0c8'],sh:.4,gr:{exp:1.0,bloom:.55,sat:1.08,lift:'#141226'}});
mk('warm',{gain:[1.45,1.85,2.3],key:[[.25,1,.35],'#ffd9a8',1.7],hemi:['#ffc890','#6a3c2c',1.15],pts:[],rim:['#ffc07a',.45],fog:['#2a3a68',.004],sky:['#0c1534','#2c4686',1],moon:[[.35,.42,-.8],.9986,'#e8eeff'],sh:.5,gr:{exp:1.0,bloom:.5,sat:1.1,lift:'#140c14'}});
mk('dark',{gain:[1.35,1.8,2.3],fill:['#ffd8b8',.75],key:[[-.35,.7,-.5],'#9ab8ff',1.5],hemi:['#4a68b8','#2a2030',.95],pts:[[[1.65,1.4,4.4],'#ff9e4a',5]],rim:['#8fb0ff',1.0],fog:['#1a2850',.010],sky:['#0c1534','#2c4686',1],moon:[[.35,.42,-.8],.9986,'#e8eeff'],sh:.55,gr:{exp:1.35,bloom:.75,sat:1.1,lift:'#0a1230'}});
mk('morning',{gain:[1.75,1.85,1.95],key:[[.42,.75,-.5],'#ffe0b0',2.4],hemi:['#cfdcff','#8a6a4c',1.4],pts:[],rim:['#fff0d8',.7],fog:['#cfe0f4',.004],sky:['#7ab4ea','#ffe8c8',0],moon:[[.5,.6,-.6],2,'#fff'],sh:.4,gr:{exp:.9,bloom:.45,sat:1.1,vig:.32,lift:'#141414'}});
mk('clo',{gain:[1.3,1.6,2.0],fill:['#ffd0a0',.6],bake:'warm',key:[[.1,.45,1],'#ffc98a',1.5],hemi:['#6a86e0','#3a2830',.65],pts:[],rim:['#7f9cff',.8],fog:['#000',.0],sky:['#000','#000',0],sh:.5,gr:{exp:1.15,bloom:.5,sat:1.1,lift:'#0a0e26'}});
mk('off',{gain:[1.4,1.6,1.7],fill:['#ffd8b8',.7],bake:'warm',key:[[.6,.7,.5],'#ffcf98',1.3],hemi:['#8aa4e0','#3a3440',1.0],pts:[[[61.15,1.35,.6],'#ffc08a',.8]],rim:['#8fb0ff',.9],fog:['#000',.0],sky:['#0c1534','#2c4686',1],sh:.5,gr:{exp:1.1,bloom:.6,sat:1.08,lift:'#0a1026'}});
mk('klass',{gain:[1.7,1.85,2.0],bake:'day',key:[[.72,.65,.3],'#ffeccc',2.4],hemi:['#d8e6ff','#8a7450',1.6],pts:[],rim:['#fff4dc',.5],fog:['#cfe4f4',.004],sky:['#5aa4ea','#d8eeff',0],moon:[[.5,.6,-.6],2,'#fff'],sh:.4,gr:{exp:.88,bloom:.4,sat:1.12,vig:.3,lift:'#121416'}});
mk('sday',{bake:'day',key:[[-.55,.75,.5],'#fff0d2',2.7],hemi:['#a8ccff','#8a7a50',1.5],pts:[],rim:['#dfeeff',.35],fill:['#ffe8d0',.45],fog:['#bfe0f4',.0045,.05],sky:['#4a9ae8','#d4ecff',0],moon:[[.5,.6,-.6],2,'#fff'],sh:.42,gr:{exp:.84,bloom:.35,sat:1.18,vig:.26,lift:'#101820'}});
mk('sdusk',{bake:'dusk',key:[[-.8,.45,.42],'#ffa05a',2.3],hemi:['#a898e8','#5a4450',1.3],pts:[],rim:['#ff9a60',.8],fill:['#ffdcc0',.5],fog:['#c88a88',.006,.2],sky:['#5a5aa8','#ff9a62',.1],moon:[[-.62,.10,-.78],.9965,'#ffd8a0'],sh:.42,gr:{exp:1.0,bloom:.6,sat:1.12,lift:'#1a1028'}});
mk('snight',{bake:'night',gain:[1.25,1.35,1.6],key:[[.45,.8,.35],'#a8bcff',1.25],hemi:['#5a78c8','#26304a',1.1],pts:[],rim:['#7fa4ff',.95],fill:['#ffe0c4',.75],fog:['#1c2c58',.008,.3],sky:['#0c1534','#2c4686',1],moon:[[-.30,.36,-.85],.9982,'#e8eeff'],sh:.45,gr:{exp:1.25,bloom:.7,sat:1.12,lift:'#0a1230'}});
mk('sspot',{bake:'night',gain:[1.25,1.35,1.6],key:[[.42,.85,-.35],'#ffe8b8',2.6],hemi:['#4a68b8','#3a3428',.85],pts:[],rim:['#ffe8b0',.9],fill:['#c8d4ff',.7],fog:['#1c2c58',.008,.3],sky:['#0c1534','#2c4686',1],moon:[[-.30,.36,-.85],.9982,'#e8eeff'],sh:.55,gr:{exp:1.2,bloom:.75,sat:1.12,vig:.55,lift:'#0a1230'}});
