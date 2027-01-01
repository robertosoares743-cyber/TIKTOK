// planos: cauda desenho varias falta
// A cauda da jubarte, reconstrução nossa e fora de escala. 0 a cauda sobe da água; 1 a parte de baixo, de perto; 2 três caudas, três desenhos; 3 a cauda sem o lado esquerdo.
int pl(){return t<T[1]?0:t<T[2]?1:t<T[3]?2:3;}
float lt(){int k=pl();return k==0?t:t-T[k];}
float ru(vec2 p){return sin(p.x*3.1+1.7*sin(p.y*2.3))*sin(p.y*3.7+1.3*sin(p.x*1.9));}
float onda(vec2 p){return .035*sin(p.x*3.+t*2.1+1.2*sin(p.y*1.7))+.022*sin(p.y*5.3-t*2.6+1.5*sin(p.x*2.1))+.010*sin(p.x*13.+p.y*9.+t*4.);}
// contorno da cauda no plano xy: ponta em x=1.25, entalhe no meio, borda de trás serrilhada
float aba(vec2 p,bool falta){ p.y-=.02; float s=p.x,x=abs(p.x);
  float fr=.20+.46*x-.10*x*x-.13*x*x*x;                                     // borda de cima (a de trás, serrilhada)
  fr+=.05*ss(.0,.16,x)-.05+.016*sin(x*34.)*ss(.15,.5,x);
  float tr=-.34+.05*x+.47*x*x;                                              // borda de baixo (a da frente)
  float d=max(p.y-fr,tr-p.y)*.72; d=smax(d,x-1.24,.14);
  if(falta&&s<-.20){float c=-(s+.34+.10*sin(p.y*9.)+.05*sin(p.y*23.+1.))*.8;d=max(d,c);}   // mordida do lado esquerdo de quem olha
  return d;}
float cauda(vec3 p,bool falta){
  float x=abs(p.x); p.z+=.16*x*x-.03; float a=aba(p.xy,falta),e=.055*(1.-.55*ss(.1,1.2,x))*ss(.0,-.20,a)+.016;
  float d=length(vec2(max(a,0.),max(abs(p.z)-e,0.)))+min(max(a,abs(p.z)-e),0.)-.012;
  vec3 q=p-vec3(0.,-.95,0.); float h=clamp((q.y+.9)/1.75,0.,1.); float c=(length(vec2(q.x,q.z*.72))-mix(.34,.10,h))*.8; c=max(c,max(q.y-.86,-q.y-(pl()==2?.86:3.2)));   // pedúnculo
  return smin(d,c,.20)*.85;}
vec3 lugar(vec3 p,out int n){int k=pl();float l=lt();n=0;
  if(k==0){float e=1.-exp(-l*2.3);p.y-=mix(-.80,.62,e)+.03*sin(l*1.6);p.zy*=rot(mix(.9,-.02,e));p.xz*=rot(.30-.22*l*.5);return p;}
  if(k==1){p.y-=.14;p.xz*=rot(.34*sin(l*.9-.5));p.zy*=rot(.10*sin(l*1.1));return p;}
  if(k==2){float y=p.y; n=y>.70?0:y>-.20?1:2; float c=n==0?1.15:n==1?.25:-.65; p.y-=c; float f=float(n); p.xz*=rot(.30*sin(l*1.1+f*1.7)); return p/.80;}
  p.y-=.22;p.xz*=rot(.30*sin(l*.8-.6));return p;}
vec2 mapa(vec3 p){int k=pl(),n;vec3 q=lugar(p,n); float d=cauda(q,k==3);
  if(k==2){d=smax(d,-.42-q.y,.04)*.80; d=min(d,.28); }
  vec2 r=vec2(d,1.);
  if(k==2&&d>.25){r=vec2(min(.28,max(cauda(q,false)*.76,.02)),1.);}
  if(k==0||k==3){float w=(p.y+(k==0?.62:.78)-onda(p.xz)-.05*exp(-4.*abs(length(p.xz)-.42-.25*fract(lt()*.5))))*.7;if(w<r.x)r=vec2(w,2.);}
  return r;}
float pinta(vec2 p,int n){float s=float(n)*3.7+.6; float b=.5+.5*ru(p*2.1+s)+.25*ru(p*5.3-s); return b;}
Mat material(float m,vec3 p){int k=pl(),n;vec3 q=lugar(p,n);
  if(m>1.5){float f=ss(.045,.11,onda(p.xz)+.02*ru(p.xz*6.));return Mat(vec3(.008,.07,.12)+vec3(.35,.45,.5)*f*.22,.10,vec3(.0,.018,.03),0.);}
  float x=abs(q.x); vec3 pr=vec3(.016,.018,.024),br=vec3(.80,.83,.84); int i=k==2?n:k==3?3:k==1?4:5;
  float lado=ss(-.62,-.30,q.y), a;                                          // só a parte de baixo da cauda tem o branco
  if(i==0)a=ss(.20,.34,x+.12*ru(q.xy*4.));                                     // quase toda branca
  else if(i==1)a=ss(1.02,1.10,x+.10*ru(q.xy*6.))*.8;                            // quase toda preta
  else if(i==2)a=ss(.42,.60,x+.30*ru(q.xy*3.3+2.));                           // malhada
  else if(i==3)a=ss(.30,.50,x+.22*ru(q.xy*3.7+5.));
  else a=ss(.34,.52,x+.26*ru(q.xy*3.1+1.3));
  a*=lado*ss(-.02,.02,q.z+.16*x*x-.0); if(k==0)a*=.96;
  float borda=ss(-.055,-.01,aba(q.xy,k==3)); a*=1.-.85*borda*step(-.1,q.y-.1*x);
  float risco=0.; for(int j=0;j<7;j++){float f=float(j)+float(i)*2.3;vec2 c=vec2(sin(f*2.4)*.95,.05+.22*sin(f*1.7)),g=q.xy-c;g*=rot(f*1.9);risco=max(risco,ss(.012,.004,abs(g.y+.25*g.x*g.x))*ss(.20,.12,abs(g.x)));}
  float ponto=0.; {vec2 g=q.xy*7.+float(i),c=floor(g),f=fract(g)-.5;float h=fract(sin(dot(c,vec2(12.9,78.2)))*43758.5);ponto=ss(.17,.10,length(f-.25*vec2(h-.5,fract(h*7.)-.5)))*step(.80,h);}
  vec3 c=mix(pr,br,clamp(a,0.,1.)); c=mix(c,mix(br,pr,a),risco*.75*lado); c=mix(c,mix(vec3(.55),pr,a),ponto*.8*lado);
  if(k==3&&q.x<-.20){float e=ss(-.05,-.005,-(q.x+.34+.10*sin(q.y*9.)+.05*sin(q.y*23.+1.))*.8);c=mix(c,vec3(.62,.40,.38),e*.8);}  // cicatriz antiga
  return Mat(c,.30,vec3(.0,.004,.008),.05);}
vec3 fundo(vec3 d){float y=d.y*.5+.5;int k=pl();return k==0||k==3?mix(vec3(.55,.32,.20),vec3(.06,.20,.42),ss(.48,.78,y))*1.05:mix(vec3(.01,.10,.18),vec3(.05,.36,.52),ss(.2,.9,y));}
vec3 brilho(vec3 o,vec3 d,float s){vec3 c=vec3(0);int k=pl();float l=lt();
  if(k==0)for(int i=0;i<30;i++){float f=float(i),v=fract(f*.37+l*.55);vec3 b0=vec3(1.15*sin(f*2.4)*(.4+.6*fract(f*.71)),.75-1.5*v*v-.12*f/30.,.12+.1*cos(f));vec3 p=b0-o;float b=dot(p,d);if(b>s+.03)continue;float e=length((p-d*b)*vec3(1.,.55,1.));c+=vec3(.75,.88,1.)*exp(-e*e*9000.)*.9*(1.-v);}
  if(k==1||k==2)for(int i=0;i<16;i++){float f=float(i);vec3 b0=vec3(1.5*sin(f*2.4),-2.+mod(f*.41+l*.35,4.),.5+.4*cos(f*1.3));vec3 p=b0-o;float b=dot(p,d);if(b>s)continue;float e=length(p-d*b);c+=vec3(.3,.6,.7)*exp(-e*e*3500.)*.35;}
  return c;}
Cam camera(){int k=pl();float l=lt();
  if(k==0){float e=1.-exp(-l*1.1);return Cam(vec3(.35*sin(l*.9-.3),mix(.50,.25,e),mix(5.6,3.9,e)),vec3(0.,mix(-.30,-.02,e),0.),1.42,4.0,.012);}
  if(k==1)return Cam(vec3(.20*sin(l*.6),.20,mix(4.4,3.3,1.-exp(-l*.8))),vec3(0.,-.05,0.),1.35,3.5,.010);
  if(k==2)return Cam(vec3(.25*sin(l*.5),.15,5.05-.15*l),vec3(0.,.02,0.),1.5,4.8,.006);
  float e=ss(.2,2.6,l);return Cam(vec3(-.30*e,.25,mix(4.3,3.2,e)),vec3(-.10*e,-.02,0.),1.36,3.8,.010);}
