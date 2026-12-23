# مثال صغير يشتغل بلا صوت: python3 demo/story.py stills "20,60" out.jpg
import sys; sys.path.insert(0,'/root/cube'); from cube import *
T=Grp('demo'); T.ground('t_grass',-20,-20,6,6)
for x in range(-20,21,8): T.put('t_road',x,.02,4,90)
for i,x in enumerate((-12,-3,6,15)): T.put('house%d'%(i%4+1),x,0,-7,0,1,A='#f0dcb4',B=['#b8443a','#3f6f9a'][i%2],C='#7a5a3a'); T.put('tree%d'%(i%3+1),x+4.4,0,-5,A='#5fa844')
SH=[['هذا مثال قصير',dict(set='demo',L='day',cam=((2.4,1.8,9),(1.8,1.7,7.6)),look=((0,1.4,3),(0,1.4,3)),act=[('zoro',(0,3),10,dict(ex='joy',pose='wave'))])],
['وزورو يمشي بالشارع',dict(set='demo',L='gold',cam=((5,2,10),(4,2,9)),look=((-1,1.2,4),(1,1.2,4)),act=[('zoro',(-3,4),None,dict(to=(2,4),pose='walk',ex='happy'))])]]
f=Film('demo'); f.lines(SH); f.build()
if __name__=='__main__': run(f,'demo')
