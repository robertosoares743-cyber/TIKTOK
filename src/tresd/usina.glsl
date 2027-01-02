// planos: fora corte salao avioes tubos
// texturas: folhas.jpg escavada.jpg concreto.jpg copa.jpg
// ambiente: tarde.jpg
// A usina dentro da montanha, reconstrução nossa. fora: a serra no fim da tarde e um túnel aceso no pé; corte: a serra aberta, com o salão e os 6 geradores;
// salao: por dentro, 1 unidade = 10 m (120 m por 21 m); avioes: dois hidroaviões S.55, como na foto de 1929, e uma bomba que some na mata; tubos: os 8 tubos contados na foto de 1966 e a casa de força de fora.
// Por fora, 1 unidade = 40 m. marcas: avioes 0 = a bomba solta; tubos 0 = a água começa a descer.
#define LUZ (pl()==2?.25:pl()==0?.46:pl()==1?.50:.62)
#define LUZ_DIR (pl()==0?vec3(-.75,.34,-.25):pl()==1?vec3(-.7,.6,.45):pl()==2?mira():pl()==3?vec3(-.75,.42,.1):vec3(-.8,.5,.35))
#define LUZ_COR (pl()==2?LA:vec3(1.25,.88,.58))
#define PREENCHE (pl()==0?.62:.8)
#define AMB_FORCA (pl()==2?.42:1.)
#define AMB_GIRO 2.2
#define NEVOA_INI 40.
#define NEVOA_FIM 41.
#define LONGE 24.
#define PASSOS 190
#define PASSO_RAIO .94
#ifdef SO
#define pl() SO
#else
int pl(){return t<T[1]?0:t<T[2]?1:t<T[3]?2:t<T[4]?3:4;}
#endif
float lt(){int k=pl();return k==0?t:t-T[k];}
float anda(){float x=clamp(lt()/D,0.,1.2);return .45*(1.-exp(-4.*x))+.55*x;} // parte rápido e nunca para
bool RASO=false; // depois de achado o ponto, a sombra dispensa a folhagem e o que fica acima das lâmpadas
vec3 PP,LA;      // no salão a luz principal é uma das 7 lâmpadas, outra a cada passada: somadas, dão a sombra de todas. PP é o último ponto medido; LA, a força e a cor dela ali
const float PASSO=1.42;
vec3 mira(){vec3 v=vec3(0.,1.59,1.42-PASSO*floor(J.w*6.999))-PP;float r=length(v);v/=r;LA=vec3(1.,.84,.64)*12.5*(.35+.65*max(v.y,0.))/(r*r+.12);return v;}
vec2 junta(vec2 a,vec2 b){return b.x<a.x?b:a;}
float reta(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,c=b-a;return length(q-c*clamp(dot(q,c)/dot(c,c),0.,1.))-r;}
// ---- a serra ----
float perfil(float z){return z>.9?0.:z>-.6?.42*(.9-z):z>-2.3?.63+.95*(-.6-z):z>-3.1?2.245+.45*(-2.3-z):2.605+.88*(-3.1-min(-z,7.)*-1.);} // a encosta dos tubos, em lances
float chao(vec2 p){int k=pl(); if(k==1)p.y-=1.5; float e=ss(.5,-6.2,p.y),v=sin(p.x*1.02+.55*sin(p.y*.52+1.)+.7*sin(p.x*.41+2.)+.35);
  float s=.75*(1.06-sqrt(v*v+.09))*(1.-.65*ss(-3.8,-6.8,p.y))+.275+.19*sin(p.x*.83+p.y*.31+4.2+.8*sin(p.y*.9+p.x*.3))+.10+.10*sin(p.x*3.3+1.3*sin(p.y*1.7))*sin(p.y*2.9+1.1*sin(p.x*2.1)); // senos no lugar do ruído: esta conta se repete em todo passo do raio
  if(k==4){float l=ss(.55,1.5,abs(p.x+.0));return perfil(p.y)+l*(s-.55)*1.5*ss(.9,-1.5,p.y)+l*.15;}
  if(k==3)return 1.6*ss(1.,-7.,p.y)+1.5*s-.15;
  float h=4.3*e+(s-.72)*(k==1?1.25:1.9)*ss(.1,.5,e);if(k==1)h+=.22*rf(p*1.9)-.1; if(k==0){float c=ss(1.1,.35,abs(p.x));h=mix(h+.10,ss(-.05,-.5,p.y)*.32+4.3*e*ss(-.02,-.6,p.y),c*ss(-1.6,-.1,p.y));} return h;}
bool limpo(vec2 o){int k=pl();return k==0?(o.y>-.34&&abs(o.x)<.165+.25*max(.2-o.y,0.)):k==4?(abs(o.x)<.78&&o.y<1.0)||(o.y>=1.&&o.y<3.2&&abs(o.x)<1.3):o.x>999.+t;} // nunca verdade, mas escrito assim: com "false" o programa da placa Intel cai
vec2 QF=vec2(1e3),QG;float QA;vec3 QW;float QR; // a árvore do ponto: sorteio, lugar dentro da copa e raio (sem gravar o raio, o compilador da placa leva minutos)
float mata(vec3 p){ // copas soltas sobre o chão, cada uma com tamanho, altura e folhagem próprios
  float h=chao(p.xz),g=p.y-h; if(g>.40)return (g-.33)*.66; const float E=.20;
  if(length(p.xz-QF)>.05){QF=p.xz;QG=(vec2(chao(QF+vec2(.05,0)),chao(QF+vec2(0,.05)))-h)/.05;} vec2 f=QG,c=floor(p.xz/E-.5); float d=9.; // só as 4 copas mais próximas: 9 dobravam o tempo de cada quadro
  for(int n=min(int(t),0);n<4;n++){vec2 i=c+vec2(n&1,n>>1);float a=rh(i),b=fract(a*57.31),r=E*(.45+.24*b*b);vec2 o=(i+.5+(.46-.34*b*b)*(vec2(a,fract(a*713.7))-.5))*E;if(limpo(o))continue;
    vec3 w=p-vec3(o.x,h+dot(f,o-p.xz)+r*.3+.11*a*a,o.y);float q=length(w*vec3(1.,1.12,1.))-r;if(q<d){d=q;QA=a;QW=w/r;QR=r;}}
  if(d<.08&&!RASO){d+=(.5-rv3(p*21.))*.070;if(d<.035)d+=(.5-rv3(p*55.))*.042;} if(g<.12&&!RASO&&!limpo(p.xz))g-=.045*rv(p.xz*19.); return min(d*.86,g*.70);}
// ---- o gerador, 1 unidade = 10 m ----
vec2 gerador(vec3 p){ float l=length(p.xz),a=atan(p.z,p.x); vec2 r=vec2(cone(p-vec3(0,.018,0),.018,.385,.385,.006),21.);
  r=junta(r,vec2(cone(p-vec3(0,.13,0),.10,.325,.325,.012),22.)); float n=(fract(a*20./(2.*PI))-.5)/20.*2.*PI;
  r=junta(r,vec2(max(max(abs(l-.325)-.014,abs(n*l)-.007),abs(p.y-.125)-.088)*.9,22.));
  r=junta(r,vec2(cone(p-vec3(0,.243,0),.014,.34,.315,.006),23.)); float m=(fract(a*8./(2.*PI))-.5)/8.*2.*PI;
  r=junta(r,vec2(caixa(vec3(l-.20,p.y-.272,m*l),vec3(.10,.018,.016),.004)*.85,23.));
  r=junta(r,vec2(cone(p-vec3(0,.315,0),.060,.125,.118,.012),22.)); r=junta(r,vec2(cone(p-vec3(0,.400,0),.030,.085,.080,.010),24.)); r=junta(r,vec2(cone(p-vec3(0,.445,0),.018,.045,.035,.010),23.));
  float u=(fract(a*16./(2.*PI))-.5)/16.*2.*PI*l,k=max(length(vec2(l-.318,u))-.0035,abs(p.y-.31)-.055); k=min(k,length(vec2(l-.318,p.y-.365))-.0042);k=min(k,length(vec2(l-.318,p.y-.315))-.003); r=junta(r,vec2(k*.9,25.));
  return r;}
vec2 pessoa(vec3 p,float s,float an){ // 1,75 m; s é a passada, an o braço
  float d=reta(vec3(p.x,p.yz),vec3(.012,.085,0),vec3(.012,.008,.026*s),.0095);d=min(d,reta(p,vec3(-.012,.085,0),vec3(-.012,.008,-.026*s),.0095));
  vec2 r=vec2(d,31.); d=reta(p*vec3(.72,1.,1.),vec3(0,.092,0),vec3(0,.135,.002),.0165);d=smin(d,reta(p,vec3(.025,.138,0),vec3(.030,.092,-.016*s+an),.0065),.008);d=smin(d,reta(p,vec3(-.025,.138,0),vec3(-.030,.092,.016*s),.0065),.008);
  r=junta(r,vec2(d,32.));r=junta(r,vec2(length((p-vec3(0,.161,.001))*vec3(1.1,.9,1.))-.0105,33.)); d=max(length(p-vec3(0,.164,0))-.0135,.166-p.y);d=min(d,cone(p-vec3(0,.1665,.003),.0012,.0165,.0165,.001)); return junta(r,vec2(d,34.));}
vec2 salao(vec3 p){ PP=p; float x=abs(p.x),ab=1.05-x; if(p.y>.95){vec2 q=vec2(p.x,(p.y-.95)*1.10);ab=(1.05-length(q))*.72;}
  float fim=min(p.z+9.0,4.2-p.z); ab=min(ab,fim); if(ab<.16)ab=(ab-.13*rf3(p*2.3)+.02)*.8-(RASO?.0:.03*rv3(p*13.)); if(RASO&&p.y>1.45)ab=.3; vec2 r=vec2(ab,20.);
  r=junta(r,vec2(p.y,26.)); float z=mod(p.z+.71,PASSO)-.71;
  r=junta(r,vec2(caixa(vec3(x-.985,p.y-.44,z),vec3(.075,.46,.075),.008),27.)); r=junta(r,vec2(caixa(vec3(x-.955,p.y-.935,p.z+2.4),vec3(.085,.055,6.7),.008),27.)); r=junta(r,vec2(caixa(vec3(x-.90,p.y-1.0,p.z+2.4),vec3(.012,.014,6.6),.003),28.));
  float i=clamp(floor(-p.z/PASSO+.5),0.,5.); vec3 g=p-vec3(.16,0.,-i*PASSO); float b=max(length(g.xz)-.39,g.y-.47); r=junta(r,b>.04?vec2(b,22.):gerador(g));
  vec3 q=vec3(x,p.y-1.06,p.z+6.1-.45*anda()*3.); float v=caixa(q,vec3(.92,.13,.21),.0);if(v<.05)v=min(caixa(q-vec3(0,0,.10),vec3(.90,.055,.028),.004),caixa(q-vec3(0,0,-.10),vec3(.90,.055,.028),.004)),v=min(v,caixa(q-vec3(.0,.075,0),vec3(.13,.03,.12),.006)),v=min(v,caixa(q-vec3(.88,-.01,0),vec3(.03,.05,.19),.006)); r=junta(r,vec2(v,29.));
  float gx=p.x+.62,gz=mod(p.z,.16)-.08,c=max(length(vec2(gx,gz))-.0035,abs(p.y-.05)-.05);c=min(c,min(length(vec2(gx,p.y-.10)),length(vec2(gx,p.y-.055)))-.004);r=junta(r,vec2(max(c,max(p.z-3.,-8.7-p.z)),25.));
  vec3 a=p-vec3(-.40,0,-.55); a.xz*=rot(1.1); if(length(a.xz)<.12)r=junta(r,pessoa(a,.35,.03)); else r=junta(r,vec2(length(a.xz)-.045,31.));
  vec3 e=p-vec3(-.46,0,-3.1+.32*lt()); if(length(e.xz)<.12)r=junta(r,pessoa(e,sin(lt()*6.2),0.)*vec2(.9,1.)); else r=junta(r,vec2(length(e.xz)-.045,31.));
  if(RASO)return r; vec3 w=vec3(p.x,p.y-1.66,z); r=junta(r,vec2(max(cone(w,.03,.085,.035,.004),-cone(w+vec3(0,.012,0),.03,.078,.03,.002))*.8,30.)); r=junta(r,vec2(length(w+vec3(0,.012,0))-.026,35.)); r=junta(r,vec2(max(length(w.xz)-.003,abs(w.y-.12)-.1),28.));
  return r;}
// ---- o hidroavião Savoia-Marchetti S.55, pela foto de 1929: uma asa grossa, dois cascos lado a lado, dois motores em fila no alto; 1,3 de ponta a ponta, nariz em +z ----
vec2 s55(vec3 p,float giro){ float x=abs(p.x),z=p.z; vec3 q=vec3(x,p.yz);
  float k=ss(.06,.31,z),a=ss(.0,-.24,z); vec2 h=vec2(x-.118,p.y+.022-.020*k-.030*a); vec2 w=vec2(.050-.014*k-.022*a,.052-.018*k-.026*a); // casco: afina no bico e atrás
  float d=length(max(abs(h)-w+.022,0.))-.022; d=max(d,max(z-.315,-.27-z)); d=max(d,dot(vec2(z-.27,-h.y-.01),normalize(vec2(.55,.8)))-.030); vec2 r=vec2(d*.75,47.); r=junta(r,vec2(max(d-.0015,h.y+.020)*.75,41.));
  float c=.150-.085*ss(.12,.66,x),e=(z-.035)/c; d=caixa(vec3(x,p.y-.038-.075*x-.018*(1.-e*e),z-.035),vec3(.655,.019-.012*ss(.1,.6,x),c),.007); r=junta(r,vec2(d*.8,42.));
  d=min(reta(q,vec3(.118,.005,-.20),vec3(.098,.058,-.56),.0085),reta(q,vec3(.118,.050,-.08),vec3(.098,.072,-.54),.0055)); r=junta(r,vec2(d,43.));
  d=caixa(p-vec3(0,.068,-.555),vec3(.205,.007,.055-.02*ss(.12,.2,x)),.006); vec3 f=vec3(min(x,abs(x-.105)),p.y-.115,z+.555); d=min(d,max(caixa(f,vec3(.005,.055,.052),.004),dot(f.yz-vec2(.050,.018),normalize(vec2(.8,.6))))); r=junta(r,vec2(d*.9,42.));
  d=max(length(p.xy-vec2(0,.178))-.027-.008*ss(.0,.10,z),abs(z-.02)-.125); r=junta(r,vec2(d,40.)); d=max(length(p.xy-vec2(0,.178))-.043,min(abs(z-.135)-.020,abs(z+.100)-.016)); r=junta(r,vec2(d,41.));
  d=min(reta(q,vec3(.018,.160,.10),vec3(.075,.062,.13),.0055),reta(q,vec3(.018,.160,-.06),vec3(.075,.062,-.03),.0055)); d=min(d,reta(q,vec3(.018,.160,.09),vec3(.065,.062,.02),.0045)); r=junta(r,vec2(d,43.));
  r=junta(r,vec2(length((q-vec3(.030,.066,.125))*vec3(1,1,.9))-.021,44.));
  vec3 g=p-vec3(0,.178,.168); g.xy*=rot(giro); d=caixa(g,vec3(.098,.010-.004*ss(.03,.09,abs(g.x)),.004),.003); g=p-vec3(0,.178,-.130); g.xy*=rot(-giro*1.1+.7); d=min(d,caixa(g,vec3(.098,.010-.004*ss(.03,.09,abs(g.x)),.004),.003)); return junta(r,vec2(d,45.));}
const vec3 RUMO=vec3(.94,0.,-.34);
vec3 noaviao(vec3 p,int i);
vec3 voo(){return vec3(-1.5,0,.9)+RUMO*1.05*lt();}
vec3 aviao(int i){float l=lt(),f=float(i);return voo()+vec3(-.10-.42*f,2.62+.30*f+.018*sin(l*1.9+f*2.),-.05-.52*f)+RUMO*(.10*sin(l*.8+f*1.7)+.06*l);}
const float AV=.285; // quanto o avião mede perto da serra
float solta(){return min(marca(0,.22*D),.6*D);}
float queda(){return clamp(.88*D-solta(),.8,2.8);}
vec3 bomba(){float q=max(lt()-solta(),0.),u=q/queda();return aviao(0)+vec3(0,-.045,0)-RUMO*.22*u-vec3(0,1.9*u*u+.05*u,1.8*u);} // vai também para o fundo: some na mata acima da faixa da legenda
vec3 noaviao(vec3 p,int i){vec3 q=(p-aviao(i))/AV;q.xz=vec2(RUMO.z*q.x+RUMO.x*q.z,RUMO.x*q.x+RUMO.z*q.z);q.xy*=rot(.10*sin(lt()*1.1+float(i)*2.)-.06);return q;} // do mundo para o avião, com o balanço da asa
vec2 tubos(vec3 p){ // oito tubos, as selas de concreto, os blocos nas dobras e a casa de força
  float h=perfil(p.z); vec2 r=vec2(9.,50.); float i=clamp(floor(p.x/.088+4.),0.,7.),x=p.x-(i-3.5)*.088,in_=p.z>.9?0.:p.z>-.6?.42:p.z>-2.3?.95:p.z>-3.1?.45:.88,c=1./sqrt(1.+in_*in_);
  float d=length(vec2(x,(p.y-h-.060)*c))-.030; float an=abs(mod(p.z,.21)-.105)-.006; d-=.0025*ss(.004,-.002,an); d=max(d,max(p.z-1.12,-7.2-p.z)); float sai=p.z-1.1; r=junta(r,vec2(d*.8,50.));
  float s=mod(p.z,.42)-.21;r=junta(r,vec2(max(max(max(abs(p.x)-.37,abs(s)-.022),(p.y-h-.045)*c),sai)*.8,51.));
  float b=9.;for(int k=min(int(t),0);k<4;k++){float z=k==0?.9:k==1?-.6:k==2?-2.3:-3.1;b=min(b,caixa(p-vec3(0,perfil(z)+.05,z),vec3(.43,.085,.085),.012));}r=junta(r,vec2(b,51.));
  r=junta(r,vec2(max(max(abs(abs(p.x-.53)-.022)-.005,(p.y-h-.03)*c),max(sai,-7.2-p.z))*.8,54.)); r=junta(r,vec2(max(max(abs(p.x-.53)-.04,abs(mod(p.z,.05)-.025)-.008),max((p.y-h-.022)*c,sai))*.7,51.));
  vec3 q=p-vec3(0,.22,1.36); d=caixa(q,vec3(.66,.24,.22),.005); d=min(d,caixa(q-vec3(0,.247,0),vec3(.68,.012,.24),.004)); d=min(d,caixa(q-vec3(0,-.19,.0),vec3(.68,.05,.235),.004)); d=min(d,caixa(q-vec3(-.48,.33,-.03),vec3(.16,.085,.15),.005)); d=min(d,caixa(q-vec3(.14,.285,0),vec3(.40,.035,.09),.005)); d=min(d,caixa(vec3(abs(q.x-.14)-.20,q.y-.335,q.z),vec3(.03,.025,.03),.004));
  d=min(d,caixa(vec3(mod(q.x,.11)-.055,q.y,q.z-.222),vec3(.012,.235,.010),.003)+max(abs(q.x)-.66,0.)); float jx=mod(q.x,.11)-.055;jx=abs(jx)-.055;float jn=max(max(abs(jx)-.030,abs(q.y-.02)-.155),abs(q.x)-.62);d=max(d,-max(jn,.208-q.z)); r=junta(r,vec2(d,52.)); q=p-vec3(-.25,perfil(-7.1)+.10,-7.15); d=caixa(q,vec3(.62,.15,.16),.006); d=min(d,caixa(q-vec3(-.42,.26,0),vec3(.13,.17,.13),.006)); return junta(r,vec2(d,53.));}
vec2 portal(vec3 p){ // a boca do túnel, a estrada e o vigia na entrada
  vec2 r=vec2(9.,0.); float a=length(vec2(p.x,max(p.y-.10,0.)))-.125,z=p.z+.10; if(p.y<.10)a=abs(p.x)-.125;
  float m=max(caixa(vec3(p.x,p.y-.12,z+.10),vec3(.30,.20,.12),.01),-a); m=min(m,max(max(abs(a-.012)-.016,abs(z-.035)-.02),-p.y)); m=min(m,caixa(vec3(abs(p.x)-.36,p.y-.06,z+.02),vec3(.09,.12-.0,.03),.008)); r=junta(r,vec2(m,60.));
  float dentro=max(abs(a)-.01,max(z,-3.-z));dentro=min(dentro,max(abs(p.z+1.25)-.03,a)); r=junta(r,vec2(max(dentro,-.02-p.y),61.));
  r=junta(r,vec2(max(max(p.y-.012,abs(p.x-.12*ss(.6,5.,p.z)*sin(p.z*.9))-.092),-3.-z),62.));
  vec3 q=p-vec3(-.035,.012,.0);q/=.36; if(length(q.xz)<.1)r=junta(r,pessoa(q,.3,.0)*vec2(.36,1.)); return r;}
const vec3 C0=vec3(0.,.82,-2.35); // o salão no corte: centro
float corte(){return mix(.75,-2.34,ss(-.30,.50*D,lt()))-.02*anda();}
vec2 mapa(vec3 p){int k=pl(); if(k==2)return salao(p);
  vec2 r=vec2(mata(p),1.);
  if(k==0){float a=p.y<.10?abs(p.x)-.125:length(vec2(p.x,p.y-.10))-.125;r.x=max(r.x,-max(a,max(-3.1-p.z,p.z-.1)));return p.z<.6||p.y<.5?junta(r,portal(p)):r;}
  if(k==1){float c=p.z-corte();r.x=max(r.x,c);if(c>-.002)r.y=2.; vec3 q=p-C0; float ab=max(abs(q.x)-1.52,q.y<.20?-q.y-.44:length(vec2(max(abs(q.x)-1.20,0.),q.y-.20))-.32); ab=max(ab,abs(q.z+.22)-.28);
    if(abs(ab)<.08)ab+=.05*(rf3(p*6.)-.43); if(-ab*.8>r.x){r.x=-ab*.8;r.y=3.;}
    vec3 g=q+vec3(0,.10,.26); float ga=abs(mod(g.x,.47)-.235)-.155,gy=g.y+.20; ga=max(gy<0.?ga:length(vec2(ga+.155,gy*1.6))-.155,-gy-.10); float la=max(caixa(g+vec3(0,.17,0),vec3(1.50,.17,.26),.004),c);r=junta(r,vec2(max(la,-max(ga,abs(g.x)-1.41)),4.)); r=junta(r,vec2(max(max(abs(g.x)-1.45,abs(g.z+.20)-.02),max(-.33-g.y,g.y+.02)),4.)); float i=clamp(floor(g.x/.47+3.),0.,5.);g.x-=(i-2.5)*.47; const float e=.46; float b=max(length(g.xz)-.2,g.y-.25);
    vec2 u=b>.05?vec2(b,22.):gerador(g/e)*vec2(e,1.); u.x=max(u.x,c);r=junta(r,u);
    vec3 w=vec3(mod(q.x,.47)-.235,q.y-.42,q.z+.26);r=junta(r,vec2(max(length(w*vec3(1,2.,1))-.020,c),35.)); r=junta(r,vec2(max(caixa(q-vec3(0,.20,-.48),vec3(1.48,.014,.02),.002),c),28.)); r=junta(r,vec2(max(caixa(q-vec3(.47,.235,-.26),vec3(.05,.022,.24),.003),c),29.)); return r;}
  if(k==3){for(int i=min(int(t),0);i<2;i++){vec3 q=noaviao(p,i);float b=length(q)-.85;if(b>.15)r=junta(r,vec2(b*AV,40.));else r=junta(r,s55(q,lt()*190.+float(i))*vec2(AV*.9,1.));}
    if(lt()>solta()){vec3 q=(p-bomba())/1.3;float u=(lt()-solta())/queda();vec2 e=normalize(vec2(1.,-1.9*min(u*1.3,1.)));vec3 w=vec3(dot(q,RUMO),q.y,dot(q,vec3(-RUMO.z,0,RUMO.x)));w.xy=vec2(dot(w.xy,e),dot(w.xy,vec2(-e.y,e.x)));
      float b=length(w*vec3(.42,1.,1.))-.0115;b=min(b,max(min(abs(w.y),abs(w.z))-.0012,max(max(abs(w.y),abs(w.z))-.013,abs(w.x+.027)-.007)));r=junta(r,vec2(b*.78,46.));} return r;}
  float b=abs(p.x)-.95;return junta(r,b>.1?vec2(b,51.):tubos(p));}
// ---- ar: a neblina que engrossa no vale ----
vec3 corar(vec3 d){int k=pl();float s=pow(max(dot(d,normalize(vec3(-.55,.10,-.8))),0.),5.);return k==0?mix(vec3(.13,.17,.23),vec3(.50,.31,.20),s*.7):mix(vec3(.36,.43,.49),vec3(.85,.62,.42),s*(k==4?.5:.8));}
float ar(vec3 a,vec3 b){int k=pl();float q=k==0?.034:k==1?.020:k==3?.052:.022,h=k==3?1.5:1.1,y=b.y-a.y;float i=abs(y)<.01?exp(-a.y/h):(exp(-a.y/h)-exp(-b.y/h))*h/y;return 1.-exp(-q*length(b-a)*i*1.6-.012*length(b-a));}
Cam camera();
Mat bruma(Mat m,vec3 p){vec3 o=camera().de;float f=ar(o,p);m.cor*=1.-f;m.luz=mix(m.luz,corar(normalize(p-o)),f);return m;}
Mat material(float m,vec3 p){int k=pl();float l=lt();
  if(k==2){ Mat M;vec3 c;float g=.7;
    if(m<20.5){NO=relevo(X1,p,NO,.55,2.2);c=tri(X1,p,NO,.55);c=mix(vec3(luma(c)),c,.22)*vec3(.96,.97,.95)*1.1;c*=.55+.7*ss(.15,.7,rf3(p*1.7));if(p.y<.95&&p.z>-8.8)c*=.85;g=.75+.2*rv3(p*3.);M=Mat(c,g,vec3(0),0.);}
    else if(m<21.5)M=Mat(foto(X2,p.xz,.8)*1.9,.7,vec3(0),0.);
    else if(m<22.5){c=vec3(.28,.36,.31);c*=.86+.22*rf3(p*9.);M=Mat(c,.34,vec3(0),0.);}
    else if(m<23.5)M=Mat(vec3(.17,.20,.19)*(.8+.4*rv3(p*14.)),.38,vec3(0),0.);
    else if(m<24.5)M=Mat(vec3(.50,.30,.10),-.30,vec3(0),0.);
    else if(m<25.5)M=Mat(vec3(.62,.50,.16),.35,vec3(0),0.);
    else if(m<26.5){vec2 q=p.xz/.06;vec2 f=abs(fract(q)-.5);float j=ss(.5,.47,max(f.x,f.y));c=mix(vec3(.30,.13,.085),vec3(.38,.20,.13),rh(q))*mix(.45,1.,j);if(p.x<-.60)c=foto(X2,p.xz,.7)*1.5;c*=.50+.55*rf(p.xz*3.);M=Mat(c,.14+.12*rf(p.xz*5.),vec3(0),0.);}
    else if(m<27.5){NO=relevo(X2,p,NO,.9,.6);M=Mat(tri(X2,p,NO,.9)*2.3+.02,.8,vec3(0),0.);}
    else if(m<28.5)M=Mat(vec3(.08),.5,vec3(0),0.);
    else if(m<29.5){c=vec3(.62,.36,.045);M=Mat(c*(.8+.3*rf3(p*6.)),.4,vec3(0),0.);}
    else if(m<30.5)M=Mat(vec3(.10,.12,.11),.5,NO.y<.1?vec3(.9,.66,.40)*.5:vec3(0),0.);
    else if(m<31.5)M=Mat(vec3(.045,.06,.10),.9,vec3(0),0.);else if(m<32.5)M=Mat(vec3(.08,.12,.20),.9,vec3(0),0.);else if(m<33.5)M=Mat(vec3(.36,.20,.13),.6,vec3(0),0.);else if(m<34.5)M=Mat(vec3(.75,.72,.62),.35,vec3(0),0.);
    else return Mat(vec3(0),.9,vec3(1.3,1.05,.72),0.); // pouco brilho de propósito: quem clareia a lâmpada é o halo; forte aqui, o rebote salpica branco
    RASO=true; float f=1.-exp(-.018*length(p-camera().de));M.cor*=1.-f;M.luz=mix(M.luz,vec3(.30,.23,.16),f);return M;}
  if(m<1.5){ float h=chao(p.xz);mata(p);RASO=true;{vec3 q=p*58.;vec2 o=vec2(.35,0);q*=2.1;float a=rf3(q);vec3 g=vec3(rf3(q+o.xyy),rf3(q+o.yxy),rf3(q+o.yyx))-a;g-=NO*dot(g,NO);NO=normalize(NO-g*2.2);}vec3 c=foto(X0,p.xz+QA*3.,1.1)*.5+foto(X0,p.xy+QA*5.,1.9)*.5;c*=.25+.95*c.g/.12; float y=.5+.5*QW.y,a=QA,b=rh(vec2(a*977.,a*131.));
    vec3 v=b<.5?vec3(.034,.066,.016):b<.78?vec3(.050,.078,.020):b<.93?vec3(.026,.052,.022):vec3(.085,.088,.030); if(k!=0&&b>.984)v=vec3(.15,.075,.125); if(b>.935&&b<=.95)v=vec3(.12,.13,.095);
    c=v*(.30+5.5*min(luma(c),.35))*(.7+.6*rv3(p*41.));c*=mix(.16,1.25,ss(-.25,.85,QW.y+.25*(length(QW.xz)-.5)))*(.75+.5*a);
    if(limpo(p.xz)||p.y-h<.012){vec3 s=foto(X3,p.xz,1.3);c=k==4&&limpo(p.xz)?mix(s*.45,tri(X1,p,NO,.9)*.5,ss(.45,.6,rf(p.xz*2.7))*.8):s*(k==0?.34:.16)*(.3+rf(p.xz*17.));}
    vec3 z=vec3(0);if(k==0){vec3 q=vec3(0,.13,.10)-p;float r=dot(q,q);z=c*vec3(1.,.50,.18)*(limpo(p.xz)?.22:.8)*max(dot(NO,normalize(q))*.7+.3,0.)/(r+.06)*ss(-.35,.1,p.z);}
    return bruma(Mat(c,.95,z,.25),p);}
  if(m<2.5){ float s=chao(vec2(p.x,p.z))-p.y; NO=normalize(mix(vec3(0,0,1),relevo(X1,p,vec3(0,0,1),.42,3.),.8));vec3 c=foto(X1,p.xy,.42)*.7+foto(X1,p.yx+.3,1.1)*.3;c=mix(vec3(luma(c)),c,.18)*vec3(.80,.90,1.04);
    vec2 y=p.xy*rot(.22)+.22*rf(p.xy*1.3);float e=rf(y*vec2(.7,3.4)),j=abs(fract(y.y*1.15+.05*rf(y*7.))-.5),u=abs(fract(dot(y,vec2(.62,.17))+.04*rf(y*6.)+.3)-.5);c*=.36+1.25*e;c*=1.-.6*ss(.016,.0,j)*ss(.35,.6,rf(y*1.9))-.5*ss(.012,.0,u)*ss(.42,.6,rf(y*1.4+8.)); // camadas e fendas da rocha
    c*=.45+.55*ss(-1.9,.4,p.y);
    float so=.05+.22*rf(p.xy*1.7+5.);c=mix(vec3(.100,.062,.036)*(.5+.9*rf(p.xy*9.)),c,ss(so,so+.12,s+.10*rf(p.xy*6.)));c=mix(vec3(.030,.022,.014),c,ss(.01,.05,s));if(s<-.005)c=vec3(.5,.55,.5)*foto(X0,p.xy,1.5)*(.3+.6*rv(p.xy*30.));
    vec3 q=p-C0;float b=max(length(max(abs(q.xy)-vec2(1.45,.36),0.)),.02);return Mat(c,.9,c*vec3(1.,.62,.30)*.05/(b*b+.05)*ss(-1.7,-2.3,corte()),0.);}
  if(k==1){ vec3 c=vec3(.3);if(m<3.5){NO=relevo(X1,p,NO,.8,2.);c=tri(X1,p,NO,.8);c=mix(vec3(luma(c)),c,.5)*1.1;}else if(m<4.5)c=mix(tri(X2,p,NO,1.1)*1.9,vec3(.30,.15,.10),p.y>C0.y-.12?ss(.9,.95,NO.y):0.);else if(m<22.5)c=vec3(.26,.36,.31);else if(m<23.5)c=vec3(.14,.17,.16);else if(m<24.5)c=vec3(.5,.3,.1);else if(m<28.5)c=vec3(.5,.4,.14);else if(m<29.5)c=vec3(.62,.36,.045);else return Mat(vec3(0),.9,vec3(6.,4.8,3.2),0.);
    vec3 z=vec3(0);for(int i=0;i<6;i++){vec3 q=C0+vec3((float(i)-2.5)*.47,.38,-.26)-p;float r=dot(q,q);z+=max(dot(NO,q/sqrt(r)),0.)/(r+.03);}vec3 q=p-C0;float ao=ss(0.,.5,mapa(p+NO*.05).x/.05),bx=ss(-.13,-.16,q.y);z=mix(z*.17+.05,vec3(.30+.5*ss(-.42,-.2,q.y)),bx);
    return Mat(c*.3,.5,c*vec3(1.,.74,.46)*z*(.2+.8*ao),0.);}
  if(k==3){ vec3 a=noaviao(p,0),b=noaviao(p,1);if(length(b)<length(a))a=b;float ne=abs(fract(a.x*17.)-.5),pa=ss(.0,.02,abs(fract(a.z*6.5)-.5)-.02);if(m<40.5)return bruma(Mat(vec3(.27,.29,.30)*(.55+.6*rf3(a*vec3(9.,9.,3.)))*(.7+.3*pa),.34,vec3(0),0.),p);if(m<41.5)return bruma(Mat(vec3(.10,.10,.10),.4,vec3(0),0.),p);if(m<42.5)return bruma(Mat(vec3(.34,.325,.27)*(.55+.7*rf3(a*vec3(7.,7.,4.)))*(.74+.26*ss(.03,.13,ne)),.55,vec3(0),.15),p);if(m<43.5)return bruma(Mat(vec3(.16,.14,.11),.5,vec3(0),0.),p);if(m>46.5)return bruma(Mat(vec3(.50,.49,.45)*(.7+.5*rf3(a*vec3(7.,7.,4.))),.45,vec3(0),.1),p);if(m<44.5)return Mat(vec3(.12,.065,.035),.7,vec3(0),0.);if(m<45.5)return Mat(vec3(.13,.085,.05),.4,vec3(0),0.);return Mat(vec3(.09,.095,.09),.4,vec3(0),0.);}
  if(k==0){ if(m<35.)return Mat(vec3(.012,.010,.009),.9,vec3(0),0.);if(m<60.5){NO=relevo(X2,p,NO,1.6,.8);vec3 c=tri(X2,p,NO,1.6)*2.1;c*=.35+.9*rf(p.xy*vec2(26.,5.));vec3 q=vec3(0,.10,.12)-p;return bruma(Mat(c,.85,c*vec3(1.,.58,.24)*.10*max(dot(NO,normalize(q)),0.)/(dot(q,q)+.02),0.),p);}
    if(m<61.5){vec3 c=tri(X2,p,NO,1.6)*2.;float f=.5+.5*sin(p.z*21.);return Mat(c*.2,.8,vec3(1.,.60,.25)*(.55+.9*f*f)*(.4+5.*luma(c))*exp(.40*(p.z+.1))*.5*(p.z<-1.2?vec3(1.5,1.35,1.2)*(.5+1.1*exp(-length(p.xy-vec2(0,.13))*9.))*1.8:vec3(3.2)),0.);}
    if(m<62.5){vec3 c=foto(X2,p.xz,1.1)*.20*(.4+.9*rf(p.xz*6.));float f=.25+.9*ss(.3,.7,rf(p.xz*vec2(7.,3.)));vec3 q=vec3(0,.10,.0)-p;float b=p.z>.0?exp(-abs(p.x)*9.)*exp(-p.z*.75):1.;return bruma(Mat(c,.8,vec3(1.,.55,.20)*(b*.30*f)*(p.z<-.05?1.6:1.),0.),p);}
    return Mat(vec3(.01),.9,vec3(0),0.);}
  if(m<50.5){ float ini=marca(0,.2*D),a=l-ini,f=p.z+7.3-a*8.4/(.72*max(D-ini,.5)),an=a<0.?0.:ss(.0,-.25,f); // a água chega embaixo antes de o plano acabar
    float i=floor(p.x/.088+4.); float w=rf(vec2(i*7.+p.x*30.,p.z*3.2-l*7.));
    vec3 c=vec3(.27,.285,.28)*(.55+.9*rf3(p*vec3(9.,9.,3.)));c*=1.-.45*ss(.012,.002,abs(mod(p.z,.21)-.105));c=mix(c,vec3(.25,.11,.05),.55*ss(.5,.75,rf3(p*vec3(14.,14.,4.)+5.)));return bruma(Mat(c*(1.-.95*an),.34,vec3(.008,.17,.62)*an*(.20+6.*w*w*w)+vec3(.12,.55,1.)*exp(-pow(f*4.,2.))*step(0.,a)*.9,0.),p);}
  if(m<51.5){NO=relevo(X2,p,NO,1.4,.8);return bruma(Mat(tri(X2,p,NO,1.4)*2.2,.85,vec3(0),0.),p);}
  if(m<52.5){vec3 q=p-vec3(0,.22,1.36);float j=step(q.z,.2115)*step(.19,q.z)*step(abs(q.x),.625)*step(abs(q.y-.02),.157);vec2 g=abs(fract(vec2(q.x/.022,q.y/.032))-.5);float cx=step(.42,max(g.x,g.y));NO=relevo(X2,p,NO,1.1,.5);vec3 c=vec3(.50,.47,.41)*(.30+6.5*luma(tri(X2,p,NO,1.1)))*(.72+.5*rf3(p*vec3(9.,1.2,9.)));c*=.60+.40*ss(-.24,-.05,q.y);Mat M=Mat(c,.8,vec3(0),0.);if(j>.5)M=Mat(vec3(.05,.06,.07)+cx*.3,cx>.5?.6:.16,vec3(1.,.66,.34)*.14*(1.-cx)*step(.45,rh(floor(vec2(q.x/.11,1.)))),0.);else if(NO.y>.7)M.cor*=vec3(.42,.38,.35);return bruma(M,p);}
  return bruma(Mat(m<53.5?vec3(.50,.48,.43):vec3(.16,.12,.10),.5,vec3(0),0.),p);}
vec3 fundo(vec3 d){int k=pl();if(k==2)return vec3(.02,.015,.01);
  vec3 c=ambiente(normalize(vec3(d.x,max(d.y,.02)*1.25+.03,d.z)),.05); c=k==0?c*vec3(.50,.50,.62)*.55:c*vec3(.60,.60,.62); float a=atan(d.x,-d.z);
  for(int i=0;i<3;i++){float f=float(i),h=(k==3?.055:.16)-.045*f+.06*rf(vec2(a*(2.6+1.7*f)+f*9.,f))*(1.+.2*f);c=mix(c,mix(corar(d)*.95,vec3(.07,.10,.11)*(k==0?.5:1.),.16+.20*f),ss(.004,-.004,d.y-h));}
  return mix(c,corar(d),exp(-max(d.y,0.)*(k==3?16.:11.))*.75);}
vec3 brilho(vec3 o,vec3 d,float s){int k=pl();vec3 c=vec3(0);float l=lt();
  if(k==2){for(int i=0;i<7;i++){vec3 p=vec3(0.,1.64,1.42-PASSO*float(i))-o;float b=dot(p,d);if(b<0.||b>s+.25)continue;float e=length(p-d*b);c+=vec3(1.,.78,.50)*(exp(-e*e*700.)*2.5+exp(-e*e*90.)*.12+exp(-e*e*9.)*.03);}return c;}
  float n=0.,w=min(s,14.)/8.; for(int i=min(int(t),0);i<8;i++){float b=w*(float(i)+J.z);vec3 p=o+d*b;float y=k==0?.62:k==1?2.5:k==3?1.0:2.1;p=p*vec3(.55,1.5,.55)+vec3(.16*l,0.,.05*l);float q=rv3(p)*.58+rv3(p*2.3+5.)*.29;p=o+d*b;n+=ss(.36,.72,q)*exp(-pow((p.y-y-.25*sin(p.x*.7+p.z*.4))*(k==3?1.5:1.7),2.))*w*(k==1?ss(corte()+.1,corte()-.8,p.z):1.);}
  c+=corar(d)*(1.-exp(-n*(k==0?.20:k==3?.28:k==1?.14:.10)));
  if(k==0){vec3 p=vec3(0,.11,.02)-o;float b=dot(p,d),e=length(p-d*b);if(b<s+.5)c+=vec3(1.,.52,.18)*(exp(-e*e*40.)*.17+exp(-e*e*3.)*.05);}
  return c;}
Cam camera(){int k=pl();float l=lt(),a=anda();
  if(k==0)return Cam(vec3(.55-.50*a,1.45-.62*a,7.0-3.3*a),vec3(0.,.60-.20*a,-.2),1.55,6.3-3.3*a,.006);
  if(k==1)return Cam(vec3(1.9-1.3*a,2.15-.55*a,5.4-1.95*a),vec3(.05,1.10-.22*a,C0.z),1.62,7.-1.95*a,.006);
  if(k==2)return Cam(vec3(-.52+.20*a,1.50-.12*a,2.95-.80*a),vec3(.02,-.03,-2.3),1.17,4.1,.005);
  if(k==3){vec3 v=voo();return Cam(v+vec3(.25-.35*a,3.10-.12*a,1.55-.18*a),v+vec3(.0,2.57-.11*ss(solta(),solta()+queda(),l),-.3),1.30,1.6,.002);}
  return Cam(vec3(1.7-1.2*a,2.35-.30*a,7.4-1.0*a),vec3(0.,.94-.12*a,-.6),1.60,7.2-.9*a,.005);}
