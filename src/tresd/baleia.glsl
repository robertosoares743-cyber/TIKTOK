// planos: cauda desenho varias falta
// texturas: jubartes.jpg jubartes_borda.jpg ceu_mar.jpg
// ambiente: entardecer.jpg
// A cauda é a da própria CRC-10724: contorno e desenho saem da foto livre dela (2018). 0 ela sobe da água contra o sol; 1 a parte de baixo, de perto;
// 2 três outras jubartes, três desenhos; 3 o pedaço que falta aparece como contorno de luz (o lado direito dela, espelhado).
vec3 RD=vec3(0),UP=vec3(0),FC=vec3(0);float UL=1.;bool LUZES=false,FV=false; // raio da tela, último ponto medido, fundo já feito e aviso de que a base passou para a luz: é o que deixa a cena leve
float LZ=1.;                                   // a água faz a própria luz: material() zera a da base só para ela
Cam camera();
#define Z0 min(int(t),0)                       // começo de laço que o compilador não sabe de antemão: sem isso ele copia o laço inteiro e demora minutos
#define LUZ LZ
#define LUZ_DIR sol()
#define LUZ_COR corsol()
#define AMB_GIRO 3.
#define PREENCHE (pl()==0?.62:pl()==3?.6:pl()==2?.58:.75)
#define NEVOA_INI 6.5
#define NEVOA_FIM 9.
#define LONGE 9.2
#define PASSO_RAIO .9
int pl(){return t<T[1]?0:t<T[2]?1:t<T[3]?2:3;}
float lt(){int k=pl();return k==0?t:t-T[k];}
float anda(){float x=clamp(lt()/D,0.,1.);return .62*(1.-exp(-4.5*x))+.38*x;}
vec3 sol(){int k=pl();return normalize(k==0?vec3(-.85,.42,.10):k==1?vec3(-.75,.55,.55):k==2?vec3(-.7,.5,.5):vec3(-.6,.45,.65));}
vec3 corsol(){int k=pl();return k==0?vec3(1.9,1.02,.55):vec3(1.1,.92,.72);}
#define NA (pl()==0?-.74:pl()==2?-.55:pl()==1?-.98:-.86)
// ---- contorno de cada cauda, lido da foto: n=0 a dela; 1 preta; 2 malhada; 3 quase branca
vec2 uvc(vec2 q,int n,out float fora){vec4 a=n==0?vec4(0,0,1170,770):n==1?vec4(1180,0,832,608):n==2?vec4(1180,620,832,608):vec4(0,780,832,608);vec3 b=n==0?vec3(-.58,.45,616.):vec3(-1.3,.85,320.);
  vec2 u=vec2(q.x-b.x,b.y-q.y)*b.z,c=clamp(u,vec2(2.),a.zw-vec2(2.,34.));vec2 e=u-c;if(e.y>0.)e.y=0.;fora=length(e)/b.z;return (a.xy+c)/vec2(2048.,1400.);}
float mede(float v){v=v<.0031?12.92*v:1.055*pow(v,.41667)-.055;return (v-.5)*.4;}
vec2 onde(vec2 q,int n,out float f){float cx=n==0?-.11:.02,m=max((n==0?-.62:-.8)-q.y,0.);q.x=cx+(q.x-cx)/(1.+1.3*m*m/(m+.12));return uvc(q,n,f);}
float borda(vec2 q,int n){float f;vec2 u=onde(q,n,f);return mede(textureLod(X1,u,0.).r)+f;}
float dentro(vec2 q,int n){float f;vec2 z=vec2(textureSize(X1,4)),x=onde(q,n,f)*z-.5;vec2 a=fract(x);x-=a; // distância borrada e lisa: a foto só tem 256 níveis, e sem isso a pele fica com trama de tecido
  vec2 g0=(1.-a)*(1.-a)*(1.-a)/6.,g1=(4.-6.*a*a+3.*a*a*a)/6.,g3=a*a*a/6.,g2=1.-g0-g1-g3,s0=g0+g1,s1=g2+g3,h0=(x-.5+g1/s0)/z,h1=(x+1.5+g3/s1)/z;
  return max(-mede((textureLod(X1,h0,4.).r*s0.x+textureLod(X1,vec2(h1.x,h0.y),4.).r*s1.x)*s0.y+(textureLod(X1,vec2(h0.x,h1.y),4.).r*s0.x+textureLod(X1,h1,4.).r*s1.x)*s1.y),0.);}
float meio(vec2 q,int n){float x=abs(q.x),l=lt(),b=pl()==0?.16+.05*sin(l*1.7):.13+.03*sin(l*1.3+float(n)*2.);return b*x*x-.10*max(-q.y-.3,0.)*max(-q.y-.3,0.);}   // a cauda nunca é reta: as pontas vergam
float cauda(vec3 q,int n){
  vec3 bb=abs(q-vec3(n==0?.33:0.,-.45,.05))-vec3(n==0?1.:1.34,1.35,.34);float f=length(max(bb,0.));if(f>.12)return f;
  float d=borda(q.xy,n),i=dentro(q.xy,n),u=1.-min(i/.17,1.),x=abs(q.x),w=.13,c=n==0?-.06+.17*min(q.y+.3,0.):.02;
  float ea=.002+.068*(1.-u*u)*mix(1.,.55,ss(.2,1.2,x))+.045*exp(-(q.x-c)*(q.x-c)*90.)*ss(.02,-.35,q.y),ep=1.2*sqrt(max(w*w-pow(w-min(i,w),2.),0.))+.004;
  float e=mix(ea,ep,ss(-.28,-.66,q.y)),z=abs(q.z-meio(q.xy,n))-e;
  return (length(max(vec2(d,z),0.))+min(max(d,z),0.)-.003)*.62;}
// ---- onde cada cauda está
vec3 lugar(vec3 p,int n){int k=pl();float l=lt(),e=anda();
  if(k==0){p-=vec3(-.36,mix(-.42,.02,e)+.015*sin(l*1.9),0.);p.xy*=rot(mix(.10,-.03,e));p.zy*=rot(mix(-.42,.05,e));p.xz*=rot(mix(.34,.02,e));return p;}
  if(k==1){p-=vec3(-.36,-.02,0.);p.xz*=rot(mix(.42,-.30,ss(0.,1.,lt()/D*.9+.05)));p.zy*=rot(.10*sin(l*.8));return p;}
  if(k==3){p-=vec3(.02,.0,0.);p.xz*=rot(mix(.20,-.10,e));p.zy*=rot(.06*sin(l*.9));return p;}
  float a=n==3?0.:n==1?marca(0,.25):marca(1,.7),s=n==3?.56:.52,u=ss(a-.5,a+.9,l)*.8+.2*l/D;vec3 c=n==3?vec3(0.,-.02,.55):n==1?vec3(-.58,.27,-.9):vec3(.535,.38,-1.1);
  p-=c-vec3(0.,(1.-u)*(n==3?.18:.34),0.);p/=s;p.xy*=rot(n==1?.10:n==2?-.06:.02*sin(l));p.zy*=rot(mix(-.35,.06,u));p.xz*=rot((n==1?.25:n==2?-.28:.12)*(1.-.5*u));return p;}
vec2 caudas(vec3 p){bool v=pl()==2;vec2 r=vec2(1e3,0.);for(int n=v?1:0;n<(v?4:1);n++){float d=cauda(lugar(p,n),n)*(n==0?1.:n==3?.56:.52);if(d<r.x)r=vec2(d,float(n)+1.);}return r;}
// ---- mar: ondas em muitas direções, com crista; a soma empurra o ponto e evita a repetição
vec3 onda(vec2 p,int n,float fino){float a=1.,s=0.,h=0.,g=.5,f=1.9,v=1.5;vec2 k=vec2(0.);for(int i=Z0;i<n;i++){vec2 d=vec2(sin(g),cos(g));float x=dot(d,p)*f+t*v,w=exp(sin(x)-1.),y=w*cos(x);p-=d*y*a*.22;h+=w*a;k+=d*y*a*f*exp(-f*f*fino*fino);s+=a;a*=.85;f*=1.27;v*=1.10;g+=2.399;}return vec3(h,k)/s;} // altura e inclinação
vec4 base(int i){int k=pl();return k==2?(i==0?vec4(0.,.55,.12,1.):i==1?vec4(-.56,-.9,.12,1.):vec4(.535,-1.1,.12,1.)):i==0?vec4(k==3?-.10:-.47,-.06,.18,1.):vec4(9.,9.,.1,0.);}   // x, z, raio do pedúnculo
#define AO (pl()==0?.30:.24)                  // altura das ondas
float mexe(vec2 p){float r=0.,e=ss(.15,.75,anda());for(int i=Z0;i<(pl()==2?3:1);i++){vec4 b=base(i);vec2 y=p-b.xy;if(pl()==0){y.x=p.x-mix(.02,b.x,e);y.x=max(abs(y.x)-mix(.72,0.,e),0.);} // água agitada em volta de onde a cauda sai; no começo, na largura toda
  float a=length(y*vec2(1.,.8))-b.z;r=max(r,exp(-max(a,0.)*(pl()==2?4.:2.)));}return r;}
float nivel(vec2 p,int n){float m=mexe(p),h=(onda(p,n,0.).x-.42)*AO;if(m>.02)h+=m*m*(.11*rf(p*6.+vec2(0.,t*.9))-.06+.07*rf(p*21.-t));return NA+h;}
vec2 mapa(vec3 p){if(LUZES)return vec2(1.,0.);UP=p;vec2 r=caudas(p);float g=p.y-NA-.29;
  if(g>.03)g=RD.y<-.0005?g/-RD.y:9.;else g=(p.y-nivel(p.xz,5))/(.75+max(-RD.y,0.));
  if(g<r.x)r=vec2(g,9.);UL=r.x;return r;}
// ---- céu: recorte nítido de foto; depois do recorte, espelha
vec3 ceu(vec3 d,float lod){int k=pl();float q=k==0||k==3?0.:1.,u=.5+(atan(d.x,-d.z)+(k==0?.10:k==2?-.05:k==3?.04:.12))/.798,v=1.-asin(clamp(d.y,0.,1.))/.491;u=abs(mod(u+1.,2.)-1.);v=abs(v);v=clamp(v,.004+.009*lod,.996-.004*lod);
  vec3 c=textureLod(X2,vec2(clamp(u,.01,.99),(v+q)*.5),lod).rgb;float y=max(min(c.r,c.g)-c.b,0.);c=mix(c,max(c.r,c.g)*vec3(1.,.31,.085),min(y*1.1,.92));float m=luma(c);return q<.5?c*(.82+.9*m*m)*(k==3?.55:1.):c*(.85+.8*m*m);}
vec3 pele(vec2 q,int n,float px){float f;vec2 u=uvc(q,n,f);return textureLod(X0,u,max(log2(px*(n==0?616.:320.))-.4,0.)).rgb;}
vec3 mar(vec3 p,vec3 d,float s,int oi,out vec3 r,out float fr,out float cr){ // água sem espuma nem reflexo de cauda; serve perto e longe
  vec3 w=onda(p.xz,oi,s*.0008/(.06-d.y));vec3 n=normalize(vec3(-w.y*AO,1.+s*.03,-w.z*AO));r=reflect(d,n);fr=(.02+.98*pow(1.-max(dot(n,-d),0.),5.))/(1.+s*.02)*(.45+.55*ss(-.22,.04,r.y));r.y=sqrt(r.y*r.y+.0012);r=normalize(r);   // a onda virada para o outro lado reflete água, não céu
  cr=ss(.40,.80,w.x);return vec3(.003,.016,.026)+vec3(.006,.050,.055)*cr*(pl()==2?.45:.8);}
vec3 marperto(vec3 p,vec3 d,float s){
  vec3 r;float fr,cr;vec3 fa=mar(p,d,s,int(mix(21.,13.,ss(1.4,4.,s))),r,fr,cr),c=ceu(r,3.3+2.2*ss(.25,.6,r.y)),z=ceu(vec3(0.,.35,-1.),6.);int k=pl();
  float a=.03;vec2 b=vec2(1.);for(int i=Z0;i<26;i++){b=caudas(p+r*a);if(b.x<.004||a>2.2)break;a+=max(b.x,.01);}if(b.x<.01){int w=int(b.y)-1;vec3 g=lugar(p+r*a,w);c=pele(g.xy,w,.006)*(z*.55+.03);}  // a cauda refletida
  vec3 x=mix(fa+z*.02,c,fr);float m=mexe(p.xz);vec2 o=p.xz,y=o*3.2+vec2(t*.22,-t*.13);y+=.9*vec2(rv(y*.8),rv(y*.8+9.));float e1=1.-abs(2.*rv(y*1.7)-1.),e2=.6*rf(o*24.+e1*2.)+.5*rf(o*71.),e3=1.-abs(2.*rv(y*4.3+5.)-1.); // renda de espuma: veias finas que abrem perto de onde a cauda sai
  float es=ss(1.02-.75*m,1.20-.70*m,e1*.55+e3*.30+e2*.35)*ss(.03,.22,m);es=max(es,ss(.96,1.12,cr+.3*e2)*.7);
  float e4=rf(o*24.+e1*2.+vec2(.28,.10))*.6+.5*rf(o*71.+vec2(.5,.2));vec3 lu=(z*.3+.7*luma(z))*1.05+corsol()*(k==0?.20:.42)*clamp(1.+3.2*(e2-e4),.2,2.2);return mix(x,lu*(.50+.75*e2),es*.94);}
vec3 fundo(vec3 d){if(FV)return FC;FV=true;vec3 o=camera().de,r;if(UL<.02&&length(UP-o)<NEVOA_INI)return FC;if(d.y>0.){FC=ceu(d,pl()==1?2.6:1.3);return FC;}
  float s=min((o.y-NA)/max(-d.y,1e-4),400.),fr,cr;vec3 c=mar(o+d*s,d,s,s<20.?11:6,r,fr,cr);c=mix(c,ceu(r,3.3+2.2*ss(.25,.6,r.y)),fr);FC=mix(c,ceu(vec3(d.x,.01,d.z),4.),1.-exp(-s*.006));return FC;}
Mat material(float m,vec3 p){LUZES=true;int k=pl();vec3 o=camera().de,d=normalize(p-o);float s=length(p-o);
  if(m>8.){LZ=0.;return Mat(vec3(0.),1.,marperto(p,d,s),0.);}
  LZ=k==0?.95:k==3?.5:.6;int n=int(m)-1;vec3 q=lugar(p,n);float esc=n==0?1.:n==3?.56:.52,l=lt();vec3 c=pele(q.xy,n,PX/esc)*(n==1?.5:n==3?.66:.80);
  if(n==3)c=mix(vec3(.014,.015,.018),vec3(.60,.60,.58),ss(.13,.40,luma(c)+.16*(rf3(q*42.)-.44)))*(.90+.22*rf3(q*19.));                  // a foto desta é pequena: o ruído devolve o grão da pele
  c*=(n==3?.62:.84)+(n==3?.72:.34)*rf3(q*vec3(6.,8.,3.)+float(n)*5.);
  if(n==1)c=luma(c)*vec3(.9,1.,1.12);
  float yb=n==0?-.60:n==1?-1.0:n==2?-.78:-.92,bx=ss(yb+.16,yb-.05,q.y+.10*(rf3(q*8.)-.44));vec3 esc2=vec3(.011,.013,.017)*(.7+.8*rf3(q*9.));if(n==3)esc2=mix(esc2,c,.6);c=mix(c,esc2,bx);
  c=mix(c,vec3(.012,.014,.018)*(.7+.9*rf3(q*7.)),ss(-.012,-.03,q.z-meio(q.xy,n)));                                                     // por cima ela é toda preta
  c*=.6+.4*ss(NA-.02,NA+.30,p.y);float e=.004;vec2 w=vec2(q.x*44.+1.2*rv(q.xy*4.),q.y*4.+l*2.2);float f1=rv(w),f2=rv(w+vec2(e*44.,0.)),f3=rv(w+vec2(0.,e*4.)),g=rf3(q*34.);f1=f1*f1;            // água escorrendo em fios
  NO=normalize(NO+vec3(f1-f2*f2,f1-f3*f3,0.)*(k==0?.55:.4)*ss(.25,.75,rv(q.xy*2.7+vec2(3.,l*.3)))+.05*(vec3(g,rf3(q*34.+9.),rf3(q*34.+17.))-.44));
  float y=max(c.r-c.b,0.)*6.;NO=normalize(NO+y*.5*(vec3(rv3(q*70.),rv3(q*70.+5.),rv3(q*70.+11.))-.5));                                                       // craca: cor de osso na foto, áspera aqui
  float nv=1.-max(dot(NO,-d),0.);NO=normalize(NO-d*.5*nv*nv);nv=1.-max(dot(NO,-d),0.);vec3 rr=reflect(d,NO);float mo=1.-clamp(y,0.,1.)*.8;
  return Mat(c,mix(.20+.18*f1,.7,clamp(y,0.,1.)),ambiente(rr,.35)*(k==0||k==3?vec3(1.15,.82,.66):vec3(1.))*(.035+.38*nv*nv*(1.-.6*nv))*mo*(.55+.9*f1),.12);}
vec3 brilho(vec3 o,vec3 d,float s){vec3 c=vec3(0.);int k=pl();float l=lt(),x=l/D;
  if(k==0){ // água que cai da borda e respingo no contraluz
    float a=-o.z/d.z;vec3 p=o+d*a;vec2 q=lugar(p,0).xy;float yl=-.60+.43*q.x+.09*q.x*q.x*q.x,f=yl-q.y;
    if(a<s+.35&&f>-.03&&q.x>.0&&q.x<1.24&&p.y>NA+.02){float n=rv(vec2(q.x*70.,2.))*rv(vec2(q.x*9.+1.,7.)),g=rv(vec2(q.x*95.+3.*f,f*9.-l*7.))*rv(vec2(q.x*210.,f*30.-l*16.));c+=vec3(1.,.74,.52)*ss(.22,.60,n)*ss(.18,.5,g)*exp(-f*2.4)*ss(-.03,.01,f)*1.8*(1.-.8*x);}
    for(int i=0;i<34;i++){float f0=float(i),v=fract(f0*.381+l*.62),r=rh(vec2(f0,3.));vec3 b0=vec3(mix(-.75,.85,rh(vec2(f0,1.))),-.2+.55*rh(vec2(f0,2.))-1.25*v*v+.35*v*r,.25*r+.05),w=b0-o;float b=dot(w,d);if(b>s||b0.y<NA)continue;float h=length((w-d*b)*vec3(1.,.35,1.));c+=vec3(1.,.80,.6)*exp(-h*h*mix(2.5e5,7e4,r))*1.5*(1.-v);}}
  if(k==3){ // o lado direito dela, espelhado, no lugar do que falta
    float a=-o.z/d.z;vec3 q=vec3(0.);for(int i=0;i<3;i++){q=lugar(o+d*a,0);a+=(meio(q.xy,0)-q.z)*.9/abs(d.z)*-sign(q.z-meio(q.xy,0))*0.+0.;}
    vec2 u=q.xy;u*=rot(.05);u.x=-u.x;u*=rot(-.05);float dm=borda(u,0),da=borda(q.xy,0),z=ss(0.,1.,(l-marca(0,.5)+.1)/1.3),fr=mix(-.30,-1.4,z);
    if(q.y>-.62&&q.x<0.&&l>marca(0,.5)-.1){float v=ss(fr-.03,fr+.05,q.x)*ss(-.004,.012,da)*ss(.0,-.14,q.x),pu=.9+.1*sin(l*5.),ca=exp(-pow((q.x-fr)/.05,2.))*(1.-ss(.85,1.,z));
      c+=vec3(1.,.72,.25)*v*pu*(exp(-dm*dm*2.6e4)*3.+.42*exp(-abs(dm)*30.)+2.*ca*exp(-dm*dm*2.5e3)+ss(.004,-.004,dm)*.06);}}
  return c;}
Cam vista(){int k=pl();float l=lt(),x=l/D,e=anda();
  if(k==0)return Cam(vec3(mix(.25,-.12,x),-.36+.02*sin(l*1.1),mix(4.5,4.05,e)),vec3(0.,mix(-.16,-.07,e),0.),2.0,4.2,.008);
  if(k==1)return Cam(vec3(mix(-.25,.15,x),-.50,mix(4.1,3.55,x)),vec3(mix(.0,.03,x),-.10,0.),2.0,3.7,.014);
  if(k==2)return Cam(vec3(mix(-.22,.22,x),.55,mix(5.2,4.7,e)),vec3(0.,.02,0.),2.2,4.9,.006);
  return Cam(vec3(mix(.3,-.1,x),-.30,mix(5.5,4.9,e)),vec3(0.,-.06,0.),1.74,5.,.006);}
Cam camera(){Cam c=vista();vec2 u=(gl_FragCoord.xy+J.xy-.5-.5*R)/R.x;vec3 f=normalize(c.para-c.de),r=normalize(cross(f,vec3(0,1,0)));RD=normalize(f*c.zoom+r*u.x+cross(r,f)*u.y);return c;}
