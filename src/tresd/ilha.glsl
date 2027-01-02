// planos: ilha brinco escudo linha agulha
// texturas: folhas.jpg madeira.jpg terra.jpg amazonia.jpg
// ambiente: tarde.jpg
// A ilha de Tatuoca e a medida, reconstrução nossa. 0 a ilha comprida no rio barrento, com a casa na ponta; 1 brincos caem na bandeja, na porta da casa; 2 o campo da Terra desvia o vento do Sol, fora de escala;
// 3 o equador magnético anda de Belém a Macapá (curvas de 2012 e 2024 do artigo doi.org/10.5194/gi-13-289-2024); 4 uma fivela de aço chega perto da bússola e a agulha desvia uns 11 graus.
// marcas: brinco 0 = o segundo brinco pousa, 1 = o cinto pousa (sem ela, já está lá); linha 0 = a linha passa por Tatuoca; agulha 0 = a fivela chega, 1 = ela encosta e puxa.
#ifdef SO // plano fixo, dito por quem desenha: compila várias vezes mais depressa
#define pl() SO
#else
int pl(){return t<T[1]?0:t<T[2]?1:t<T[3]?2:t<T[4]?3:4;}
#endif
float lt(){int k=pl();return k==0?t:t-T[k];}
#define LUZ (pl()==0?.62:pl()==1?.6:.55)
#define LUZ_DIR (pl()==0?vec3(.8,.62,.35):pl()==1?vec3(-.7,.95,.75):vec3(-.75,.8,-.25))
#define LUZ_COR (pl()==0?vec3(1.14,1.,.84):vec3(1.15,1.,.84))
#define NEVOA_INI (pl()==0?8.:50.)
#define NEVOA_FIM (pl()==0?33.5:60.)
#define LONGE (pl()==0?34.:14.)
#define PASSOS 170
#define PASSO_RAIO (pl()==0?1.:.85)
Cam camera();
#define ZERO min(int(t),0) // laço que o compilador não abre: com cinco planos na mesma cena, abrir os laços fazia a compilação passar de 5 minutos
vec2 junta(vec2 a,vec2 b){return b.x<a.x?b:a;}
float reta(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,c=b-a;return length(q-c*clamp(dot(q,c)/dot(c,c),0.,1.))-r;}
float anda(){float x=lt()/D;return .55*(1.-exp(-4.*x))+.45*x;} // câmera que chega rápido e não para
// ---- plano 0: 1 unidade = 20 metros
float costa(vec2 p){return length(vec2(p.x+.45*sin(p.y*.42+.5)+.12*sin(p.y*1.9),p.y-clamp(p.y,-19.,-1.1)))-2.75-.16*sin(p.x*2.3+p.y*1.3)-.07*sin(p.x*5.1-p.y*4.3);} // <0 dentro da ilha
float limpo(vec2 p){float w=.08*sin(p.x*6.+p.y*5.);return min(length((p-vec2(.05,.12))*vec2(1.,.95))-.86,abs(p.x-.12)-.42-.1*p.y+max(.3-p.y,0.)*9.)+w;} // <0 na clareira e na saída para o rio
float chao(vec2 p){float c=costa(p);return .13*ss(.12,-.6,c)-.05+.02*sin(p.x*3.)*sin(p.y*4.)*ss(0.,-.6,c);}
vec2 mata(vec3 p){ // distância e sorteio da árvore
  float c=costa(p.xz); if(p.y>1.35)return vec2(p.y-1.2,0.); if(c>.45)return vec2(max(c-.3,p.y-1.2),0.);
  float li=limpo(p.xz),ch=chao(p.xz),d=max((p.y-ch-.24*(.4+.8*rv(p.xz*6.))*ss(.04,-.30,c)*ss(.02,.25,li)-.05*sin(p.x*9.)*sin(p.z*8.))*.6,max(c,-li*.6)*.7),id=.3; vec3 nn=vec3(1.,1.15,1.); vec2 g=p.xz/.44;
  for(int i=ZERO;i<4;i++){vec2 k=floor(g-.5)+vec2(i&1,i>>1);float a=rh(k),b=rh(k+71.);vec2 o=(k+.5+.5*(vec2(b,rh(k+13.))-.5))*.44;float co=c<-1.1?-1.:costa(o);if(co>-.06||li<.7&&limpo(o)<.14)continue;
    float R0=(.13+.15*b*b+.03*a)*mix(.75,1.,ss(-.05,-.4,co)),h=chao(o)+.13+.15*ss(-.05,-.3,co)+.5*a*ss(-.05,-.7,co);vec3 q=p-vec3(o.x,h,o.y),e=vec3(R0,R0*(.72+.5*a),R0);float l=length(q/e);l=l*(l-1.)/length(q/(e*e));if(l<d){d=l;id=fract(a*7.3+b);nn=q/(e*e);}}
  vec2 k=floor(p.xz/1.3);float a=rh(k+31.);vec2 o=(k+.5+.35*(vec2(rh(k+5.),rh(k+9.))-.5))*1.3; if(a>.35&&costa(o)<-.5&&limpo(o)>.35){vec3 q=p-vec3(o.x,.84+.2*a,o.y),e=vec3(.34,.2,.34);float l=length(q/e);l=l*(l-1.)/length(q/(e*e));if(l<d){d=l;id=a;nn=q/(e*e);}d=min(d,max(length(q.xz)-.018,q.y));}
  if(d<.10)d+=.11*(.5-rv3(p*11.+.5*sin(p.yzx*19.)));if(d<.05){vec3 w=abs(nn);w*=w;w*=w;w/=w.x+w.y+w.z;d+=.030-.55*dot(w,vec3(textureLod(X0,p.zy*1.1,2.5).g,textureLod(X0,p.xz*1.1,2.5).g,textureLod(X0,p.xy*1.1,2.5).g));} return vec2(d*.62,id);}
float palma(vec3 p,float h,float s){ // açaizeiro: tronco fino e folhas que caem em arco
  p.x-=.05*p.y*p.y*s; float l0=length(p.xz)-.28;if(l0>.12)return l0; float d=max(length(p.xz)-.011,max(p.y-h,-p.y)); vec3 q=p-vec3(0,h,0); float r=length(q.xz); if(r>.36||abs(q.y)>.34)return min(d,max(r-.28,abs(q.y)-.27));
  float a=atan(q.z,q.x)+s*3.,n=13.,i=floor(a*n/(2.*PI)+.5),f=(a*n/(2.*PI)-i)*2.*PI/n,w=r*sin(f),c=r*cos(f),up=.4+1.3*rh(vec2(i,s*7.)); float y=q.y-up*c+(3.2+1.6*up)*c*c*1.3;
  float l=max(max(abs(y+abs(w)*.9)-.004,abs(w)-.034*ss(0.,.06,c)*ss(.25,.12,c)*(.10+1.15*step(.5,fract(c*58.-abs(w)*34.)))),c-.24); return min(d,l*.45);}
vec3 naCasa(vec3 p){p-=vec3(.05,.08,-.05);p.xz*=rot(-.46);return p;}
vec2 casa(vec3 p){vec3 q=naCasa(p);float b=length(q-vec3(0,.25,0))-.75;if(b>.3)return vec2(b,3.);
  float ga=dot(vec2(abs(q.x),q.y-.52),normalize(vec2(.42,1.))); float d=max(caixa(q-vec3(0,.27,0),vec3(.27,.30,.33),.004),ga+.012); vec2 r=vec2(d,3.);
  float te=max(max(ga-.012-.004*sin(q.z*190.),-ga-.012),max(abs(q.z)-.40,-(q.y-.33))); r=junta(r,vec2(te*.8,4.)); r=junta(r,vec2(caixa(q-vec3(0,-.02,0),vec3(.33,.035,.39),.004),7.)); return r;}
vec2 cena0(vec3 p){vec2 r=vec2(p.y,2.); float ch=chao(p.xz); r=junta(r,vec2((p.y-ch)*.7,1.)); vec2 m=mata(p); if(m.x<r.x)r=vec2(m.x,8.+.9*m.y); r=junta(r,casa(p));
  if(length(p.xz)<1.4)for(int i=ZERO;i<4;i++){vec4 k=i==0?vec4(-.58,.22,.88,1.):i==1?vec4(.62,-.02,1.05,2.):i==2?vec4(.74,.36,.74,3.):vec4(-.66,.34,.68,5.);r=junta(r,vec2(palma(p-vec3(k.x,.055,k.y),k.z,k.w),5.));}
  if(p.z<.9)return r; vec3 q=p-vec3(.12,.075,2.05);float pi=caixa(q,vec3(.05,.006,.62),.002);q.z=q.z-.25*clamp(floor(q.z/.25+.5),-2.,2.);q.x=abs(q.x)-.045;pi=min(pi,max(length(q.xz)-.009,abs(q.y+.05)-.09));r=junta(r,vec2(pi,6.)); // trapiche
  vec3 b=p-vec3(.34,.012+.004*sin(t*1.9),2.28);b.xz*=rot(.12+.03*sin(t*.8));b*=1.4;float w=.062*(1.-pow(abs(b.z)/.26,2.6));float bo=max(max(abs(b.x)-w-.25*b.y,abs(b.z)-.25),abs(b.y-.012-.12*b.z*b.z)-.026);bo=max(bo,-max(max(abs(b.x)-w+.008-.25*b.y,abs(b.z)-.22),-(b.y-.0)));r=junta(r,vec2(bo*.42,10.)); // canoa
  return r;}
// ---- plano 1: 1 unidade = 10 centímetros
vec3 pouso(float quando,float g0){float l=lt()-quando;return vec3(l<0.?7.*l*l:.16*abs(sin(l*8.5))*exp(-l*5.),g0*(l<0.?1.-.5*l:exp(-l*1.5)*(1.-.5*ss(1.,3.,l))+.0),l<0.?l*3.:l*4.5+1.2*l*l);} // altura, inclinação e giro, como moeda que assenta
float argola(vec3 p,vec3 c,vec3 m,float giro){ // brinco: aro, fecho e pino
  const float r0=.31; p-=c+vec3(0,m.x+r0*sin(m.y)*.96+.035,0); float a=m.z+giro; p.xz*=rot(a); p.xy*=rot(m.y); p.xz*=rot(giro*2.-a*.55);
  float an=atan(p.z,p.x),d=length(vec2(length(p.xz)-r0,p.y*.8))-.034*(1.-.45*ss(2.3,3.1,abs(an))); d=min(d,caixa(p-vec3(-r0,0,.03),vec3(.03,.03,.045),.014)); return d*.9;}
vec2 cinto(vec3 p){ // enrolado de pé, com a fivela para a frente
  float cai=pouso(marca(1,-9.),0.).x; p-=vec3(-.50,.19+cai,-.16); float b=length(p)-.75; if(b>.25)return vec2(b,11.);
  float r=length(p.xz),a=atan(p.x,-p.z)/(2.*PI),n=clamp(floor((r-.24)/.085-a+.5),0.,3.); float rr=.24+.085*(n+a),d=max(abs(r-rr)-.024,abs(p.y)-.17); d=min(d,max(length(p.xz-vec2(0,.20))-.05,abs(p.y)-.17)); vec2 h=vec2((length(max(vec2(d,0.),0.))+min(d,0.))*.8-.004,11.);
  vec3 q=p-vec3(.02,0,.575);q.yz*=rot(.05);float qx=abs(length(max(abs(q.xy)-vec2(.17,.075),0.))+min(max(abs(q.x)-.17,abs(q.y)-.075),0.)-.07);float f=length(vec2(qx,q.z+.8*q.x*q.x))-.03;f=min(f,reta(q,vec3(-.235,0,.0),vec3(.245,.0,.035),.017));return junta(h,vec2(f*.85,12.));}
vec2 cena1(vec3 p){
  vec2 r=vec2(p.y+.11,13.); if(p.z>1.45)r.x=max(r.x,p.z-1.5); r.x=max(r.x,p.z-1.5);
  float ba=caixa(p-vec3(0,.02,0),vec3(1.28,.13,.84),.05);ba=max(ba,-caixa(p-vec3(0,.33,0),vec3(1.20,.33,.76),.07));r=junta(r,vec2(ba,14.)); r=junta(r,vec2(caixa(p-vec3(0,-.02,0),vec3(1.22,.032,.78),.005),15.));
  r=junta(r,cinto(p)); for(int i=ZERO;i<2;i++){bool u=i==0;r=junta(r,vec2(argola(p,u?vec3(.40,0,-.36):vec3(.76,0,.28),pouso(u?.28:marca(0,1.5),u?1.15:1.25),u?.4:2.1),16.));}
  float z=p.z+1.75; if(z<.5){ // porta de venezianas, batente e parede de tábuas
    vec3 q=vec3(p.x,p.y-1.2,z); float po=max(abs(abs(q.x)-.86)-.14,abs(z)-.06),s=(fract(q.y/.20)-.5)*.20; vec2 v=vec2(z,s)*rot(.75); float la=max(caixa(vec3(0.,v),vec3(1.,.098,.012),.005),abs(q.x)-.715); r=junta(r,vec2(min(po,la*.8),17.));
    r=junta(r,vec2(caixa(vec3(abs(q.x)-1.12,q.y,z-.04),vec3(.10,9.,.10),.02),17.)); float pa=max(z+.02-.02*ss(.02,.0,abs(fract(q.x/.34)-.5)*.34),1.1-abs(q.x)); r=junta(r,vec2(pa*.8,18.)); r=junta(r,vec2(z+.2,19.)); }
  else r=junta(r,vec2(z-.2,17.));
  return r;}
// ---- plano 4: 1 unidade = 4 centímetros
vec3 chega(){float a=marca(0,1.),b=marca(1,a+.9),l=lt();return vec3(.30*ss(-.2,a-.2,l)+.34*ss(a-.45,a+.25,l)+.36*ss(b-.45,b+.2,l),l-a,l-b);} // o quanto a fivela já chegou e o tempo desde cada marca
float desvio(){vec3 c=chega();float l=lt();return -.02+.195*c.x*c.x*c.x+.0035*sin(l*17.)+.008*sin(l*5.3)+.035*ss(-.35,.0,c.z)*sin(c.z*15.)*exp(-max(c.z,0.)*1.5)+.014*ss(-.3,0.,c.y)*sin(c.y*17.)*exp(-max(c.y,0.)*2.2);}
const vec3 BU=vec3(-.24,0,.02);
vec3 naFivela(vec3 p){p-=vec3(mix(2.2,.87,chega().x),.075,-.52+.02*sin(lt()*2.));p.xz*=rot(.10);return p;}
vec2 cena4(vec3 p){vec2 r=vec2(p.y,20.); vec3 q=p-BU; float R0=length(q.xz);
  float c=cone(q-vec3(0,.15,0),.15,.80,.80,.05);c=min(c,length(vec2(R0-.775,q.y-.29))-.045);c=max(c,-cone(q-vec3(0,.33,0),.16,.70,.70,.01));r=junta(r,vec2(c,21.)); r=junta(r,vec2(max(R0-.71,abs(q.y-.165)-.012),22.));
  r=junta(r,vec2(cone(q-vec3(0,.20,0),.04,.05,.022,.008),21.)); vec3 n=q-vec3(0,.245,0);n.xz*=rot(-desvio()); float w=.072*(1.-abs(n.z)/.60); float a=max(max(abs(n.x)-w,abs(n.y)+abs(n.x)*.16-.011),abs(n.z)-.60)*.75; r=junta(r,vec2(a,n.z<0.?23.:24.)); r=junta(r,vec2(length(n*vec3(1.,1.3,1.))-.036,21.));
  vec3 f=naFivela(p); float qx=length(max(abs(f.xz)-vec2(.15,.17),0.))+min(max(abs(f.x)-.15,abs(f.z)-.17),0.)-.07; float b=length(vec2(qx,f.y))-.040; b=min(b,reta(f,vec3(.20,.01,0.),vec3(-.225,.045,0.),.022)); b=min(b,reta(f,vec3(.19,.0,-.2),vec3(.19,.0,.2),.026)); r=junta(r,vec2(b*.9,12.));
  float la=min(caixa(f-vec3(1.9,-.045,0),vec3(1.72,.018,.155),.014),caixa(f-vec3(1.9,.048,0),vec3(1.66,.016,.155),.014));la=min(la,max(abs(length(f.xy-vec2(.20,0))-.045)-.016,max(abs(f.z)-.15,f.x-.22)));r=junta(r,vec2(la,11.)); return r;}
vec2 mapa(vec3 p){int k=pl(); return k==0?cena0(p):k==1?cena1(p):k==4?cena4(p):vec2(length(p)-1.,30.);}
// ---- a Terra vista do espaço: tudo em luz própria, para o lado da noite ficar preto
vec2 lonlat(vec3 n){return vec2(atan(n.x,n.z),asin(clamp(n.y,-1.,1.)))*180./PI;}
vec3 dir(float lon,float lat){lon*=PI/180.;lat*=PI/180.;return vec3(sin(lon)*cos(lat),sin(lat),cos(lon)*cos(lat));}
float equador(float lon,float s){float u=clamp(lon,-72.,-32.)+50.;vec4 a=vec4(-4.51e-4,2.638e-3,.628803,-2.391473),b=vec4(-4.14e-4,-2.712e-3,.615811,.545314),c=mix(a,b,s);return ((c.x*u+c.y)*u+c.z)*u+c.w;} // latitude: 2012 em s=0, 2024 em s=1
float passo3(){float m=marca(0,.9),l=lt();return l<m?mix(-.42,.08,ss(-.6*m,m,l)):.08+.94*ss(0.,1.,.5*(l-m)/max(D-m,.5)+.5*ss(0.,1.,(l-m)/max(D-m,.5)))/.98;}
vec3 solEsc(){return normalize(vec3(-.80,.42,.42));}
float nuvem(vec3 n,float e){vec3 q=n*e;q+=.35*vec3(rf3(q*1.3),rf3(q*1.3+9.),rf3(q*1.3+17.));return rf3(q);}
Mat terraEsc(vec3 p){vec3 n=normalize(p),s=solEsc(),g=n;g.xz*=rot(.72-.05*lt());g=normalize(g);vec3 v=normalize(camera().de-p);
  vec3 a=globo(X2,g,1.);float mar=ss(.05,.02,a.g)*ss(.5,.2,abs(n.y));a=a*1.15+vec3(.002,.006,.016);float c=ss(.44,.70,nuvem(g*vec3(1.,1.7,1.),6.))*.7;float l=dot(n,s),dia=ss(-.12,.35,l)*max(l+.1,0.);
  vec3 x=mix(a,vec3(.85),c)*dia*1.55*vec3(1.,.97,.92)+mar*(1.-c)*pow(max(dot(reflect(-s,n),v),0.),70.)*.35*vec3(1.,.9,.75); float b=pow(1.-max(dot(n,v),0.),3.); x+=vec3(.16,.42,1.)*b*(.9*ss(-.25,.5,l)+.03); return Mat(vec3(0),1.,x,0.);}
Mat terraAm(vec3 p){vec3 n=normalize(p),v=normalize(camera().de-p),s=normalize(dir(-20.,25.));vec2 g=lonlat(n);vec2 u=vec2((g.x+62.)/24.,(11.-g.y)/24.);
  vec3 a=globo(X2,n,1.)*.8; float dt=ss(0.,.06,min(min(u.x,1.-u.x),min(u.y,1.-u.y))); if(dt>0.){vec3 b=textureLod(X3,u,max(log2(PX*57.3*2048./24.)-.2,0.)).rgb;a=mix(a,b*2.1+vec3(.004,.007,.012),dt);}
  float mar=ss(.03,.012,luma(a));a+=mar*vec3(.001,.006,.020); vec2 w=g+.4*vec2(rf(g*.9),rf(g*.9+5.)),z=w+vec2(.10,-.05);
  float be=min(length((g-vec2(-49.8,-.7))/vec2(3.4,2.6)),1.),c=ss(.52,.72,rf(w*.45+2.)*.62+rf(w*2.6)*.38+.10*be-.07),som=ss(.52,.72,rf(z*.45+2.)*.62+rf(z*2.6)*.38+.10*be-.07);
  float l=max(dot(n,s),0.);vec3 x=a*(1.-.55*som)*2.3*l;x=mix(x,vec3(.95,.97,1.)*(.42+.35*l+.45*c*rf(w*5.)),c*.88); x+=mar*(1.-c)*pow(max(dot(reflect(-s,n),v),0.),14.)*.35*vec3(1.,.92,.8);
  float b=1.-max(dot(n,v),0.);x=mix(x,vec3(.17,.38,.80),.035+.80*pow(b,3.2)); return Mat(vec3(0),1.,x,0.);}
float baixo(vec3 p){return ss(-.75,.25,reflect(normalize(p-camera().de),NO).y);} // metal virado para o chão reflete a mesa ou o feltro, não o céu
Mat material(float m,vec3 p){int k=pl(); if(k==2)return terraEsc(p); if(k==3)return terraAm(p);
  if(k==0){
    if(m<1.5){float c=costa(p.xz),l=limpo(p.xz),f=rf(p.xz*9.);vec3 a=foto(X0,p.xz,3.1);NO=relevo(X0,p,NO,2.2,1.5);a=mix(a*vec3(1.5,1.,1.6)+vec3(.012,.012,.004),vec3(.24,.17,.10)*(.7+.6*f),clamp(ss(.35,.62,f+.3*ss(.16,.0,abs(p.x-.12-.05*sin(p.z*5.)))*step(.2,p.z)),0.,1.));a=mix(a,vec3(.33,.25,.155)*(.75+.5*f),ss(-.30,-.10,c+.15*f));a*=mix(1.,.45,ss(.04,.0,p.y));return Mat(a,.95,vec3(0),0.);}
    if(m<2.5){float lo=length(p-camera().de),an=mix(.25,1.,ss(22.,3.,lo));vec2 q=p.xz;q.x+=.25*sin(q.y*.7);vec2 gr=vec2(0.);float fo0=.35+1.1*rv(q*.8+t*.05),wp=rf(q*1.7)*3.;
      for(int i=ZERO;i<11;i++){float fi=float(i),an0=1.25+1.5*(rh(vec2(fi,2.))-.5),fq=10.*pow(1.33,fi);vec2 kk=vec2(cos(an0),sin(an0));float ph=dot(q,kk)*fq+t*sqrt(fq)*.9+wp*(1.+.25*fi)+fi*2.1;gr+=kk*(cos(ph)+.35*cos(2.*ph+1.))*.046;}NO=normalize(vec3(-gr.x*fo0*an,1.,-gr.y*fo0*an));
      float c=costa(p.xz);vec3 b=mix(vec3(.082,.060,.037),vec3(.130,.094,.058),ss(1.1,.0,c)*.7+.3*rf(q*.35));b=mix(b,vec3(.34,.29,.22),ss(.055,.0,abs(c-.10-.03*sin(t*1.1+p.x*4.)))*.5*rv(q*26.));vec3 v=normalize(p-camera().de),re=reflect(v,NO);re.y=abs(re.y)+.02;return Mat(b,.3,min(ambiente(re,.05),vec3(.8))*(.05+.95*pow(1.-max(dot(-v,NO),0.),3.5)),0.);}
    if(m<3.5){vec3 q=naCasa(p);float n=abs(NO.y)>.9?0.:1.,u=abs(q.z)>.325?q.x:q.z;float ta=ss(.006,.0,abs(fract(u/.042)-.5)*.042),su=rf(vec2(u*16.,q.y*3.)),f=q.y-.08;
      vec3 a=vec3(.80,.76,.62)*(.86+.2*rv(vec2(floor(u/.042),3.)));a=mix(a,vec3(.33,.21,.11),ss(.42,.75,su+.35*ss(.3,.05,q.y))*.38);a=mix(a,vec3(.20,.045,.03)*(.8+.5*su),step(f,0.));a*=1.-.35*ta*n;
      if(q.z>.32){vec2 o=vec2(q.x+.07,q.y-.155);if(abs(o.x)<.062&&abs(o.y)<.135)a=vec3(.17,.035,.025)*(.6+.5*step(.4,fract(o.y*46.)))*(abs(o.x)>.05||abs(o.y)>.123?1.5:1.);if(abs(q.x)<.06&&abs(q.y-.43)<.022)a*=.35+.5*step(.5,fract(q.y*120.));}
      else if(abs(q.x)>.262&&abs(abs(q.z)-.15)<.05&&abs(q.y-.27)<.045)a=vec3(.05,.04,.035);
      return Mat(a,.8,vec3(0),0.);}
    if(m<4.5){vec3 q=naCasa(p);float f=rf(q.xz*vec2(7.,13.));vec3 a=mix(vec3(.30,.29,.27),vec3(.13,.115,.095),ss(.3,.7,f));a=mix(a,vec3(.28,.13,.06),.5*ss(.5,.7,rf(q.zx*9.+4.)));return Mat(a*(.85+.15*sin(q.z*190.)),.75,vec3(0),0.);}
    if(m<5.5){vec3 a=p.y>.5&&true?vec3(.040,.075,.018):vec3(.20,.17,.13);a=NO.y<-.2?a*.7:a;return Mat(a,.55,vec3(0),.35);}
    if(m<6.5)return Mat(foto(X1,p.zx,2.)*1.9+.03,.85,vec3(0),0.); if(m<7.5)return Mat(vec3(.27,.25,.22)*(.7+.5*rf(p.xz*14.)),.9,vec3(0),0.);
    if(m<9.)  {float id=(m-8.)/.9,al=p.y;vec3 a=mix(vec3(.55,.62,.62),vec3(1.5,1.02,1.1),id*id);a=mix(a,vec3(2.2,.95,1.),step(.93,id)*.6);vec3 f=.45*tri(X0,p,NO,.9)+.55*tri(X0,p+.3,NO,2.1);NO=relevo(X0,p,NO,1.3,5.);float fo=rv3(p*17.);
      return Mat(f*a*(.75+.9*fo)*mix(.5,1.15,ss(.10,.75,al)),.85,vec3(0),.22);}
    return Mat(vec3(.16,.13,.10)*(.7+.6*rf(p.xz*30.)),.5,vec3(0),0.);}
  if(m<11.5){bool g=k==4;vec3 q=g?naFivela(p):p*1.6;float f=rf3(q*vec3(14.,22.,22.));vec3 a=mix(vec3(.060,.024,.011),vec3(.125,.055,.026),f);NO=normalize(NO+.16*(vec3(rv3(q*46.),rv3(q*46.+9.),rv3(q*46.+5.))-.5)+.10*(vec3(rv3(q*17.),rv3(q*17.+9.),rv3(q*17.+5.))-.5));if(!g){float cai=pouso(marca(1,-9.),0.).x,y=abs(p.y-.19-cai),e=ss(.006,.002,abs(y-.135))*step(.3,fract(atan(p.x+.5,p.z+.16)*26.));a*=1.-.55*ss(.140,.168,y);if(abs(NO.y)<.7)a=mix(a,vec3(.42,.31,.19),e*.8);}
    if(g){float e=abs(abs(q.z)-.125);a=mix(a,vec3(.62,.50,.33),ss(.010,.004,e)*step(.28,fract(q.x*15.))*step(.03,q.y));a*=1.-.6*ss(.012,.0,abs(abs(q.z)-.150));}return Mat(a,.42,vec3(0),0.);}
  if(m<12.5){vec3 q=k==4?naFivela(p):p;float f=rf3(q*vec3(4.,60.,4.));return Mat(vec3(.70,.70,.71)*(.82+.3*f)*mix(vec3(.30,.27,.24),vec3(1.),baixo(p)),-(.16+.10*f),vec3(0),0.);}
  if(m<13.5&&p.z>1.49){vec3 a=foto(X1,p.yx,.42);return Mat(a*.9,.6,vec3(0),0.);} if(m<13.5){NO=relevo(X1,p.zxy,NO.zxy,.42,1.6).yzx;return Mat(foto(X1,p.zx,.42)*1.7,.5,vec3(0),0.);}
  if(m<14.5){vec2 u=abs(p.x)>1.205&&abs(p.z)<.8?vec2(p.z,p.x+p.y):vec2(p.x,p.y+p.z);float f=rf(u*vec2(1.6,13.))*.75+rv(u*vec2(4.,110.))*.22+rv(u*vec2(9.,260.))*.12;f=clamp((f-.25)*1.7,0.,1.);return Mat(mix(vec3(.115,.055,.022),vec3(.33,.19,.085),f),.38,vec3(0),0.);}
  if(m<15.5){float f=rv(p.xz*60.)*.25+rf(p.xz*9.)*.8;return Mat(vec3(.012,.040,.030)*(.55+.8*f),1.,vec3(0),0.);}
  if(m<16.5)return Mat(vec3(1.,.72,.32)*mix(vec3(.24,.30,.20),vec3(1.),baixo(p)),-.10,vec3(0),0.);
  if(m<17.5){float f=rf(vec2(p.x*22.,p.y*2.5));if(abs(p.x)<.8)f=rf(vec2(p.x*3.,p.y*24.));return Mat(mix(vec3(.060,.012,.009),vec3(.125,.032,.022),f*1.1)*(.75+.5*rf(p.xy*3.)),.5,vec3(0),0.);}
  if(m<18.5){float f=rf(vec2(p.x*9.,p.y*1.4));return Mat(mix(vec3(.66,.60,.42),vec3(.36,.25,.13),ss(.45,.85,f)*.7),.8,vec3(0),0.);} if(m<19.5)return Mat(vec3(.012,.010,.009),.9,vec3(0),0.);
  if(m<20.5){vec3 q=p;q.xz*=rot(.12);NO=relevo(X1,q.zxy,NO.zxy,.36,2.).yzx;return Mat(foto(X1,q.zx,.36)*1.05,.5,vec3(0),0.);}
  if(m<21.5){vec3 q=p-BU;float f=rf3(q*7.),g=ss(.5,.72,f+.25*rf3(q*26.));return Mat(mix(vec3(.86,.58,.25),vec3(.30,.19,.09),g*.8)*mix(vec3(.30,.26,.22),vec3(1.),baixo(p)),-(.15+.22*g),vec3(0),0.);}
  if(m<22.5){vec3 q=p-BU;float a=atan(q.x,-q.z),r=length(q.xz),pg=PX*1.2; // mostrador de papel: riscos de 5 graus, maiores de 30, rosa dos ventos e seta do norte
    #define risco(n,g,r1,r2) (ss(g+pg,g-pg,abs(fract(a*n/(2.*PI)+.5)-.5)*2.*PI/n*r)*step(r1,r)*step(r,r2))
    float e=max(risco(72.,.0035,.615,.66),risco(12.,.007,.585,.66));e=max(e,ss(pg,-pg,abs(r-.668)-.0035));e=max(e,ss(pg,-pg,abs(r-.56)-.002));vec3 b=vec3(.62,.55,.40)*(.84+.25*rf(q.xz*5.));b*=1.-.35*ss(.5,.72,r)*rf(q.xz*3.+4.);
    float a4=abs(fract(a*4./(2.*PI)+.5)-.5)*PI/2.,a8=abs(fract(a*4./(2.*PI))-.5)*PI/2.,lado=step(0.,fract(a*4./(2.*PI)+.5)-.5);float s4=ss(pg,-pg,r*(sin(a4)*3.4+cos(a4))-.50),s8=ss(pg,-pg,r*(sin(a8)*3.+cos(a8))-.33);
    b=mix(b,vec3(.30,.24,.16),s8*.55);b=mix(b,mix(vec3(.55,.45,.28),vec3(.12,.10,.09),lado),s4*.9);b=mix(b,vec3(.05,.04,.035),e*.9);vec2 s=vec2(q.x,q.z+.535);b=mix(b,vec3(.45,.03,.02),ss(pg,-pg,max(abs(s.x)*1.9+s.y*-1.-.028,s.y-.0)*.6)*0.);return Mat(b,.8,vec3(0),0.);}
  if(m<23.5)return Mat(vec3(.55,.022,.015),.22,vec3(0),0.); return Mat(vec3(.05,.075,.13),-.25,vec3(0),0.);}
vec3 estrelas(vec3 d,float n){vec2 u=vec2(atan(d.z,d.x),asin(d.y))*n,c=floor(u),f=u-c-.5-.6*(vec2(rh(c+3.),rh(c+8.))-.5);float h=rh(c);return mix(vec3(1.,.85,.7),vec3(.7,.82,1.),rh(c+5.))*step(.90,h)*pow(rh(c+1.),3.)*exp(-dot(f,f)*n*n*.10)*1.6;}
vec3 fundo(vec3 d){int k=pl();
  if(k==2||k==3)return vec3(.0015,.002,.006)+estrelas(d,k==2?90.:60.)*.8;
  if(k==0){if(d.y>-.0){vec3 c=ambiente(vec3(d.x,max(d.y*1.25+.05,.06),d.z),.03)*.95;float a=atan(d.x,-d.z),h=.010+.007*rf(vec2(a*16.,1.))+.0035*rv(vec2(a*160.,2.))+.006*ss(.0,.3,a);return mix(c,mix(vec3(.055,.085,.06),c,.42),ss(.0012,-.0012,d.y-h));}
    vec3 c=ambiente(vec3(d.x,.16-d.y,d.z),.3);return mix(vec3(.24,.17,.10)*.75,c*.8,.35+.35*ss(-.12,.0,d.y));}
  return ambiente(d,.25)*.5;}
vec3 brilho(vec3 o,vec3 d,float s){int k=pl();vec3 c=vec3(0);float l=lt();
  if(k==4){ // vidro: só o reflexo
    float b=(BU.y+.315-o.y)/d.y;vec3 p=o+d*b-BU;if(b>0.&&b<s+.02&&length(p.xz)<.73){vec3 n=normalize(vec3(p.x*.10,1.,p.z*.10)),r=reflect(d,n);float f=.04+.96*pow(1.-max(dot(-d,n),0.),5.);c+=ambiente(r,.02)*f*1.1;c+=vec3(1.,.95,.85)*.5*ss(.955,.985,dot(r,normalize(vec3(-.35,.9,-.55))))*.35;}return c;}
  if(k==2){vec3 S0=solEsc(),M=normalize(vec3(.20,.95,-.12)),U=normalize(cross(S0,M)),V=cross(U,S0);float b=dot(-o,d),e=sqrt(max(dot(o,o)-b*b,0.)),fim=min(s,b+5.2),x=b-5.2,ru=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584)))+J.x);
    if(s>LONGE)c+=vec3(.14,.40,1.)*exp(-(e-1.)*15.)*.9*ss(-.5,.9,dot(normalize(o+d*b),S0))*step(1.,e);
    vec3 dm=cross(M,U);x+=ru*.16;
    for(int i=ZERO;i<110;i++){if(x>fim)break;vec3 p=o+d*x;float xs=dot(p,S0),r=length(p),pu=dot(p,U),pv=dot(p,V),h2=pu*pu+pv*pv,q=h2-2.*3.1*(1.-xs/r);float pas=min(.17,.05+.20*abs(q));
      if(q>0.){float q0=sqrt(q);vec2 w=vec2(pu,pv)/sqrt(h2+1e-4)*q0;float f=rv3(vec3(w*10.,xs*.8+l*3.2)),g=rv3(vec3(w*24.+5.,xs*1.5+l*5.));f=pow(f,7.)*3.2+pow(g,8.)*4.5;float pe=exp(-q0*1.5)*ss(-3.5,1.6,xs);c+=(vec3(1.,.50,.15)*f*(.05+.95*pe)+vec3(1.,.34,.11)*pe*pe*.08)*pas*ss(5.2,3.,r)*exp(-abs(dot(p,normalize(o)))*1.2)*2.;}
      else if(r>1.){float xx=xs>0.?xs*1.10:xs*(1.-.45*ss(0.,-3.5,xs));vec3 y=p+S0*(xx-xs);float ry=length(y),ct=dot(y,M)/ry,st2=max(1.-ct*ct,.002),L=ry/st2,ph=atan(dot(y,U),dot(y,dm)),fp=(fract(ph*12./(2.*PI))-.5)*2.*PI/12.,gr=sqrt(1.+4.*ct*ct/st2)/st2,dd=9.;
        float az=ry*sqrt(st2)*sin(fp);for(int j=ZERO;j<3;j++){float Lj=j==0?1.42:j==1?1.95:2.75;dd=min(dd,length(vec2((L-Lj)/gr,az)));}
        pas=clamp(dd*.55,.012,pas);float li=(exp(-dd*dd*2600.)*5.+exp(-dd*16.)*.25)*ss(.0,-2.2,q)*ss(.004,.05,st2);c+=vec3(.20,.55,1.)*li*pas*(.75+.35*sin(r*6.-l*4.))*1.5+vec3(.05,.16,.42)*.03*pas;}
      x+=pas;}
    return c;}
  if(k==3){float a=passo3();for(int i=ZERO;i<9;i++){float h=(float(i)+(i>0?J.x-.5:0.))*.0028,R1=1.+h,b=dot(-o,d),q=b*b-dot(o,o)+R1*R1;if(q<0.)continue;float x=b-sqrt(q);if(x<0.)continue;vec3 p=o+d*x;vec2 g=lonlat(normalize(p));float e=(g.y-equador(g.x,a))*.86,f=float(i)/9.;
      float on=.75+.5*rv(vec2(g.x*2.6-l*1.6,l*.7+f*2.));if(i==0)c+=vec3(.95,.80,1.)*exp(-e*e*700.)*1.9+vec3(.55,.20,1.)*exp(-abs(e)*3.6)*.38;else c+=vec3(.60,.24,1.)*exp(-e*e*260.)*.24*(1.-f)*on;}
    float b=dot(-o,d),e=sqrt(max(dot(o,o)-b*b,0.));c+=vec3(.25,.52,1.)*(e>1.?exp(-(e-1.)*75.)*.75:0.);
    for(int i=ZERO;i<2;i++){vec2 ci=i==0?vec2(-48.51,-1.20):vec2(-51.07,.03);vec3 p=dir(ci.x,ci.y);if(s>LONGE)continue;vec2 g=lonlat(normalize(o+d*s))-ci;float r=length(g),pa=exp(-abs(equador(ci.x,a)-ci.y)*1.6);c+=vec3(1.,.86,.55)*(ss(.085,.055,r)*1.6+exp(-r*r*40.)*.3+ss(.03,.0,abs(r-.19-.03*sin(l*4.)))*(.35+1.1*pa));}
    return c;}
  return c;}
Cam camera(){int k=pl();float l=lt(),x=anda();
  if(k==0)return Cam(vec3(.95-.5*x+.1*sin(l*.5),2.15-.55*x,5.55-1.75*x),vec3(.06,.17,-.05),1.55,5.5-1.7*x,.004);
  if(k==1)return Cam(vec3(.30-.45*x,2.75-.35*x,3.98-.55*x),vec3(.02,.12,-.08),1.28,4.3-.75*x,.035);
  if(k==2)return Cam(vec3(1.4-1.3*x,.5+.3*x,9.6-1.5*x),vec3(0.,.05,0.),1.55,8.7,.0);
  if(k==3){vec3 g=dir(-49.9,-.6),n=normalize(vec3(0,1,0)-g*g.y);float a=.27-.035*x;return Cam(g*(1.+a)-n*a*(.98-.10*x)+.012*cross(n,g)*(x-.5),g,1.55,.35,.0);}
  return Cam(vec3(.10-.18*x,3.05-.22*x,1.75-.10*x),vec3(.0,.02,-.02),1.34,3.3-.22*x,.022);}
