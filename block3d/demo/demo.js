// مثال: ولد يمشي بالمحلّة، يلتفت ويسلّم
import {THREE,A,PI,T,after,walk,cu,show,reg,part} from './kit.js';
const X={};
const S=[
[0,{set:'hara',mood:'hday',sr:5,cam:[[[1.8,1.5,12.6],[-2.0,1.25,8.6],44],[[1.8,1.5,11.4],[-1.0,1.2,7.8],42]]},c=>{const w=walk(c,[-3,0,8.7],[-.6,0,7.6],1.1);A('boy',{...w,yaw:w.done?.5:w.yaw,e:'happy',L:'hang',R:w.done?'wave':'swing'})}],
[2,{set:'hara',mood:'hnight',sr:6,cam:[[[1.8,1.4,16],[0,1.4,6],46],[[1.6,1.4,15],[0,1.4,6],44]]},c=>{show(X.tk,.7,0,3,0);A('boy',{x:-1.4,z:10,yaw:PI-.4,e:'shock'})}],
];
export default {cast:{boy:{card:1,who:'layth5'}},sets:{hara:['day','night']},build:async()=>{X.tk=reg(part('zbala',{main:'#3f9a62',second:'#f0a83c',glow:'#fff0c0',glowK:2.4}))},tail:.4,shots:cu(S)};
