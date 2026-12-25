// تجربة مشهد الهور: المخلوق بين النخل، والبيت بالليل (بلا قصة ولا صوت)
import {A,PI,C8,sc,sf,lz,an,build} from './kit_hor.js';
export default {cast:C8,sets:{hor:['night','dusk','day']},build,tail:0,shots:[
[0,{set:'hor',mood:'hn',fl:[[100,-.02,4,30,30]],sr:8,raw:1,cam:[[[101.6,.6,3.2],[100.3,5,14],54],[[101.4,.55,5],[100.2,5.6,14],58]]},sc('b',c=>sf(c,{x:100,y:-.1,z:19-c.lt*1.5,yaw:PI,walk:c.lt*.5}))],
['2',{set:'hor',mood:'hd',fl:[[0,.02,4,16,16]],sr:5,raw:1,cam:[[[1.8,1.7,9.2],[0,1.2,1.5],44],[[1.2,1.5,8.2],[0,1.15,1.5],42]]},sc('a',c=>{lz(c,{x:.3,z:3.6,yaw:.3,p:'stand',wag:1});an('hs',{x:-1.2,z:2.2,yaw:.5,e:'joy',R:'wave'})})]]};
