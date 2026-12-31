// planos: furo inteira colher pinga
// O furo no cabo da panela. Planos: 0 o furo de perto; 1 a panela inteira; 2 a colher entra no furo; 3 a ponta suja pinga de volta na panela.
// Inox: o reflexo do estúdio vai no brilho do material, porque a base só conhece plástico.
int pl(){return t<T[1]?0:t<T[2]?1:t<T[3]?2:3;}
float lt(){int k=pl();return k==0?t:t-T[k];}
vec3 normal(vec3 p); vec3 estudio(vec3 d); Cam camera();
const vec3 FURO=vec3(2.78,.66,0.);
float reta(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,c=b-a;return length(q-c*clamp(dot(q,c)/dot(c,c),0.,1.))-r;}
float cabo(vec3 p){
  p.y-=.42+.13*(p.x-1.)*ss(.8,1.6,p.x); vec2 q=vec2(p.x-1.9,p.z); float l=mix(.15,.22,ss(1.3,2.8,p.x));
  float d=length(vec2(max(abs(q.x)-.98,0.),q.y))-l; float f=length(vec2(max(abs(p.x-2.76)-.13,0.),p.z))-.105; d=smax(d,-f,.03);
  vec2 w=vec2(d,abs(p.y)-.045)+.03; return length(max(w,0.))+min(max(w.x,w.y),0.)-.03;}
float corpo(vec3 p){vec2 q=vec2(length(p.xz),p.y-.02);float d=caixa(vec3(q.x,q.y,0.),vec3(1.,.50,1.),.10);d=smax(d,-caixa(vec3(q.x,q.y-.35,0.),vec3(.95,.80,2.),.10),.02);
  float b=length(vec2(q.x-1.,q.y-.50))-.035;d=smin(d,b,.03);d=min(d,length((p-vec3(1.02,.40,.09))*vec3(1.,1.,1.))-.045);return min(d,length(p-vec3(1.02,.40,-.09))-.045);}
float chega(){return pl()==3?1.:1.-exp(-max(lt()-.15,0.)*4.2);}
vec3 naColher(vec3 p){float c=chega();p-=vec3(mix(1.5,0.,c),mix(1.5,0.,c),0.);return p;}
vec2 colher(vec3 p){p=naColher(p);vec3 a=vec3(2.98,.52,0.),b=vec3(.46,1.52,0.),h=vec3(.10,1.69,0.);
  float d=reta(p,a,b,.058);vec3 q=p-h;q.xy*=rot(.38);float g=length(q/vec3(.44,.075,.27))-1.;g*=.075;d=smin(d,g,.10);
  vec3 s=q+vec3(.06,.03,0.);float m=(length(s/vec3(.40,.085,.25))-1.)*.08;return m<d?vec2(m,4.):vec2(d,3.);}
float gota(float n){float l=pl()==3?lt():max(lt()-1.3,0.);return fract(l*.75+n*.5);}
vec2 mapa(vec3 p){int k=pl();vec3 q=p;
  if(k==0){q.xz-=FURO.xz;q.xz*=rot(.55-lt()*.42);q.xz+=FURO.xz;}
  if(k==1){float e=1.-exp(-lt()*4.);q.y-=mix(1.6,0.,e);q.xz-=vec2(.9,0.);q.xz*=rot(2.2*(1.-e)-.35+lt()*.4);q.xz+=vec2(.9,0.);}
  vec2 r=vec2(min(corpo(q),cabo(q)),1.);
  float mo=max(length(q.xz)-.94,abs(q.y-(.10+.005*sin(q.x*7.+t*2.+sin(q.z*5.))*sin(q.z*6.-t*1.6)))-.05);if(mo<r.x)r=vec2(mo,2.);
  if(k>1){vec2 c=colher(q);if(c.x<r.x)r=c;
    for(int i=0;i<2;i++){float v=gota(float(i)),y=mix(1.56,.12,v*v);if(k==3||lt()>1.3){vec3 g=q-vec3(.02,y,.02);g.y*=.7;float d=(length(g)-.045*ss(0.,.12,v))*.7;if(d<r.x)r=vec2(d,4.);}}}
  float m=p.y+.50;if(m<r.x)r=vec2(m,0.);return r;}
Mat material(float m,vec3 p){
  if(m<.5){vec2 g=abs(fract(p.xz*.55)-.5);float j=ss(.485,.495,max(g.x,g.y));return Mat(mix(vec3(.30,.075,.018),vec3(.16,.035,.01),j),.5,vec3(0),0.);}
  if(m<1.5){vec3 n=normal(p),r=reflect(normalize(p-camera().de),n);return Mat(vec3(.10,.11,.125),.22,estudio(r)*vec3(.50,.54,.60)*ss(-.9,.5,r.y)+.01,0.);}
  if(m<2.5)return Mat(vec3(.40,.012,.004),.2,vec3(.02,0.,0.),.15);
  if(m<3.5){float v=.5+.5*sin(p.y*60.+p.x*22.+sin(p.x*9.)*2.);return Mat(mix(vec3(.36,.16,.05),vec3(.50,.25,.09),v),.5,vec3(0.),.1);}
  return Mat(vec3(.50,.015,.005),.15,vec3(.03,0.,0.),.2);}
vec3 fundo(vec3 d){float y=d.y*.5+.5;return mix(vec3(.005,.07,.10),vec3(.03,.26,.32),ss(.25,.85,y));}
vec3 brilho(vec3 o,vec3 d,float s){return vec3(0);}
Cam camera(){int k=pl();float l=lt();
  if(k==0){float z=mix(1.75,.95,1.-exp(-l*2.4));return Cam(FURO+vec3(.12,z*1.05,z*.72),FURO+vec3(.0,.03,0.),1.35,z*1.24,.012);}
  if(k==1)return Cam(vec3(.95,2.9-.15*l,5.6-.35*l),vec3(.95,.30,0.),1.35,5.3,.02);
  if(k==2){float e=ss(.5,2.6,l);vec3 a=vec3(2.6,2.4,4.6),b=vec3(1.15,2.5,5.6);return Cam(mix(a,b,e),mix(vec3(2.1,.85,0.),vec3(1.05,.70,0.),e),1.35,mix(4.8,5.8,e),.02);}
  return Cam(vec3(.50-.18*l,2.35,3.3-.12*l),vec3(.10,.90,0.),1.35,3.4,.018);}
