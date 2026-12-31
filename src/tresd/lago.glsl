// planos: topo desce escuro boia
// A Lagoa Misteriosa, reconstrução nossa e fora de escala. 0 a lagoa vista de cima, no fundo do buraco; 1 corte: o mergulhador desce; 2 dentro do poço, a luz dele não acha o fundo; 3 quem boia em cima do abismo.
int pl(){return t<T[1]?0:t<T[2]?1:t<T[3]?2:3;}
float lt(){int k=pl();return k==0?t:t-T[k];}
float h1(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float ru(vec3 p){return sin(p.x*3.1+sin(p.y*2.3)*1.3)*sin(p.y*2.7+p.z*1.9)*sin(p.z*3.7+p.x*1.1);}
float raio(float y){return y>0.?mix(1.05,1.5,ss(0.,1.1,y)):mix(1.05,.52,ss(0.,-1.6,y))+.05*sin(y*2.1)+.03*sin(y*5.3);}
vec3 mergulha(){int k=pl();float l=lt();if(k==1)return vec3(.06*sin(l*1.3),mix(-.35,-6.9,ss(0.,3.6,l)),-.12);if(k==2)return vec3(.05*sin(l),-2.0-.32*l,.04*cos(l*.8));return vec3(0.,.02+.015*sin(l*2.),-.15);}
float reta(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,c=b-a;return length(q-c*clamp(dot(q,c)/dot(c,c),0.,1.))-r;}
vec2 pessoa(vec3 p){int k=pl();vec3 q=p-mergulha();float e=k==3?1.15:k==2?1.:1.15;q/=e;float l=lt();
  if(k==3)q.xy=vec2(-q.y,q.x);else if(k==2){q.xy*=rot(.35);}                                   // boiando deitado; descendo de cabeça
  float s=k==3?1.:-1.;q.y*=s; float b=.05*sin(l*7.);
  float d=reta(q,vec3(0,.05,0),vec3(0,-.13,0),.052);d=smin(d,length(q-vec3(0,.16,0))-.045,.02);
  d=smin(d,reta(q,vec3(.03,-.15,0),vec3(.045,-.36,b),.024),.02);d=smin(d,reta(q,vec3(-.03,-.15,0),vec3(-.045,-.36,-b),.024),.02);
  d=smin(d,reta(q,vec3(.05,.06,0),vec3(.10,.22,.03),.018),.015);d=smin(d,reta(q,vec3(-.05,.06,0),vec3(-.10,.22,.03),.018),.015);
  vec2 r=vec2(d,5.);float n=min(caixa(q-vec3(.05,-.43,b*1.4),vec3(.035,.075,.008),.006),caixa(q-vec3(-.05,-.43,-b*1.4),vec3(.035,.075,.008),.006));if(n<r.x)r=vec2(n,6.);
  if(k!=3){float c=min(reta(q,vec3(.035,.04,-.075),vec3(.035,-.12,-.075),.032),reta(q,vec3(-.035,.04,-.075),vec3(-.035,-.12,-.075),.032));if(c<r.x)r=vec2(c,6.);}
  r.x*=e*.9;return r;}
float mata(vec3 p){ // copas em volta do buraco
  vec2 c=floor(p.xz/.26);float d=9.;for(int i=-1;i<2;i++)for(int j=-1;j<2;j++){vec2 g=c+vec2(i,j);float r=h1(g);vec2 o=(g+.5+.32*(vec2(r,h1(g+7.))-.5))*.26;float q=length(o*vec2(.62,1.));if(q<1.40)continue;
    d=smin(d,length((p-vec3(o.x,1.14+.26*r,o.y))*vec3(1.,.8,1.))-(.13+.07*r),.03);}
  return d+.011*sin(p.x*43.)*sin(p.y*39.)*sin(p.z*41.)+.007*sin(p.x*91.)*sin(p.z*87.);}
vec2 mapa(vec3 p){int k=pl();vec2 r;
  float ob=k==0?.62:1.; float a=length(vec2(p.x*ob,p.z)),w=a-raio(p.y)-.07*ru(p*1.4)-.02*ru(p*5.);
  float d=max(-w,p.y-1.12); d*=.62;
  if(k==1||k==3){float c=p.z-.02;d=smax(d,c,.02);}
  r=vec2(d,(k==1||k==3)&&p.z>-.035&&w<.0-.0?2.:1.); if((k==1||k==3)&&p.z>-.02)r.y=2.;
  if(k!=2&&p.y>.6){float m=mata(p);if(k!=0)m=smax(m,p.z-.02,.02);m*=.7;if(m<r.x)r=vec2(m,3.);}
  if(k==0){float s=p.y-.0035*sin(p.x*9.+t*2.3+2.*sin(p.z*4.+t))*sin(p.z*13.-t*1.9+1.5*sin(p.x*3.))-.0012*sin(p.x*27.-t*3.+3.*sin(p.z*7.));s*=.8;if(s<r.x)r=vec2(s,4.);}
  else{vec2 q=pessoa(p);if(q.x<r.x)r=q;}
  if(k==2){float c=mergulha().y+2.4-p.y;if(c<r.x)r=vec2(c,1.);} // tampa: lá embaixo não chega sol
  return r;}
vec3 agua(float y){return mix(vec3(.02,.42,.58),vec3(.0,.012,.05),ss(.2,-3.6,y));}
Mat material(float m,vec3 p){int k=pl();vec3 g=mergulha();float e=length(p-g);
  if(m<1.5){vec3 c=mix(vec3(.26,.17,.09),vec3(.10,.13,.04),.5+.5*ru(p*3.));if(p.y>0.02||k==0)return Mat(c,.8,vec3(.02),0.);
    float dir=k==1?exp(-e*2.0):k==2?exp(-length(p-g-vec3(0.,-.7,0.))*1.5)*ss(-3.2,.4,p.y-g.y):0.;
    vec3 lz=k==2?vec3(1.,.86,.55)*dir*.30*(.75+.5*ru(p*4.))-vec3(.24,.22,.20):agua(p.y)*(.42+.16*ru(p*3.))+vec3(1.,.85,.5)*dir*.6;
    return Mat(k==2?vec3(.004,.008,.012):vec3(.02,.05,.07),1.,lz,0.);}
  if(m<2.5){float f=.5+.5*sin(p.y*9.+ru(p*2.)*2.5+p.x*.6);return Mat(mix(vec3(.24,.10,.03),vec3(.40,.20,.07),f)*mix(1.,.35,ss(0.,-7.,p.y)),.85,vec3(.012),0.);}
  if(m<3.5){float v=ss(1.15,1.55,p.y)*.7+.3*sin(p.x*5.)*sin(p.z*6.);return Mat(mix(vec3(.004,.035,.006),vec3(.055,.17,.015),clamp(v,0.,1.)),1.,vec3(-.05),.1);}
  if(m<4.5){float c=length(vec2(p.x*.62,p.z));return Mat(vec3(.0,.02,.03),.06,mix(vec3(.0,.004,.018),vec3(.0,.20,.27),ss(.35,1.12,c)),0.);}
  if(m<5.5)return Mat(k==3?vec3(.02,.05,.12):vec3(.05,.05,.06),.5,k==3?vec3(.0,.02,.05):vec3(.03,.05,.06)+(k==1?vec3(.05,.08,.09):vec3(0)),.2);
  return Mat(vec3(.95,.72,.05),.4,vec3(.32,.22,.01),.2);}
vec3 fundo(vec3 d){int k=pl();if(k==2)return vec3(.0,.004,.010);float y=d.y*.5+.5;return mix(vec3(.02,.05,.08),vec3(.30,.62,.85),ss(.35,.75,y));}
vec3 brilho(vec3 o,vec3 d,float s){int k=pl();if(k==0)return vec3(0);vec3 c=vec3(0),g=mergulha();float l=lt();
  if(k!=3){vec3 a=g+vec3(0.,-.26,.03);for(int i=0;i<14;i++){float f=float(i)/13.;vec3 p=a+vec3(.03*sin(l),-1.5*f,0.)-o;float b=dot(p,d);if(b>s+.05)continue;float e=length(p-d*b),w=.035+.30*f;c+=vec3(1.,.88,.58)*exp(-e*e/(w*w))*.085*(1.-f)*(1.-f);}
    vec3 p=a-o;float b=dot(p,d);if(b<s+.1){float e=length(p-d*b);c+=vec3(1.,.95,.8)*exp(-e*e*900.)*1.6;}}
  for(int i=0;i<18;i++){float f=float(i),v=fract(f*.618+l*.45);vec3 b0=k==3?vec3(.7*sin(f*2.4),-3.2+3.*v,-.35+.2*cos(f)):g+vec3(.07*sin(f*3.+l*3.),.12+1.5*v,.05+.05*cos(f*2.));vec3 p=b0-o;float b=dot(p,d);if(b>s+.05)continue;float e=length(p-d*b);c+=vec3(.45,.85,1.)*exp(-e*e*9000.)*.7*(1.-v);}
  if(k==2)c-=vec3(.10,.085,.07);
  if(k!=2){vec3 n=vec3(0.,0.,1.);float q=(-.02-o.z)/d.z;vec3 p=o+d*q;if(q>0.&&q<s+.6&&p.y<.02&&abs(p.x)<raio(p.y)){c+=agua(p.y)*.16;c+=vec3(.5,.9,1.)*ss(.03,.0,abs(p.y))*.5;}}
  return c;}
Cam camera(){int k=pl();float l=lt();
  if(k==0){float e=1.-exp(-l*1.1);return Cam(vec3(.35*sin(l*.35-.4),mix(5.6,3.3,e),mix(3.1,1.9,e)),vec3(0.,.15,-.05),1.35,4.2,.012);}
  if(k==1){float y=mergulha().y;return Cam(vec3(.7*sin(l*.4-.5),y+.75,3.3),vec3(0.,y-.15,0.),1.35,3.4,.012);}
  if(k==2){vec3 g=mergulha();return Cam(vec3(.16*sin(l*.7),g.y+1.45+.12*l,.20),vec3(0.,g.y-1.2,0.),1.05,1.6,.004);}
  float e=ss(.5,3.0,l);return Cam(vec3(.45*sin(l*.3),mix(.35,-2.3,e),mix(2.0,4.2,e)),vec3(0.,mix(.0,-2.2,e),0.),1.35,mix(2.1,4.2,e),.012);}
