// planos: fora corte salao avioes
// A usina dentro da montanha, reconstrução nossa e fora de escala. 0 a montanha por fora, com os tubos; 1 a montanha cortada: água, túnel e salão; 2 dentro do salão, com os geradores; 3 dois aviões de 1932 passam por cima.
int pl(){return t<T[1]?0:t<T[2]?1:t<T[3]?2:3;}
float lt(){int k=pl();return k==0?t:t-T[k];}
float h1(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+1.),f.x),f.y);}
float fb(vec2 p){return vn(p)*.5+vn(p*2.1+3.)*.25+vn(p*4.3+7.)*.125;}
float reta(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,c=b-a;return length(q-c*clamp(dot(q,c)/dot(c,c),0.,1.))-r;}
float copa(vec2 p){p=rot(.62)*p+.10*sin(p.yx*3.7)+.05*sin(p.yx*8.3+1.);float r=0.;for(int i=0;i<2;i++){vec2 q=p*(i==0?15.:22.)+float(i)*3.7,c=floor(q),f=fract(q)-.5-.22*(vec2(h1(c),h1(c+5.))-.5);r=max(r,sqrt(max(0.,.17-dot(f,f)))*(.7+.5*h1(c+9.))*(i==0?1.:.8));}return r;}
float face(vec2 p){ // a serra sem as árvores: paredão virado para a câmera
  float e=ss(1.75,-.55,p.y),v=abs(p.x); float h=-.55+2.55*e-.30*pow(v,1.5)*e; h+=e*(.50*(fb(p*vec2(1.5,.9)+2.)-.43)*ss(.25,1.1,v)+.16*sin(p.x*4.2+1.3*sin(p.y*2.))*ss(.45,1.2,v)); return h;}
float alto(vec2 p){float l=ss(.34,.50,abs(p.x))+ss(2.,2.2,p.y)+ss(-.35,-.6,p.y);return face(p)+copa(p)*.135*clamp(l,.12,1.);}
const vec3 C0=vec3(0.,-.28,-.35);
float tubos(vec3 p,out float cin){ // tubos colados na encosta
  cin=0.;float d=9.,y=p.y-face(p.xz)-.055;for(int i=0;i<4;i++){float x=-.24+.16*float(i);d=min(d,length(vec2(p.x-x,y*.62))-.040);}
  return max(d,max(-.35-p.z,p.z-1.62))*.75;}
vec2 junta(vec2 a,vec2 b){return b.x<a.x?b:a;}
float aviao(vec3 p){p.xz*=rot(0.);float d=reta(p,vec3(0,0,.42),vec3(0,.02,-.50),.050);d=smin(d,length(p-vec3(0,.0,.36))-.070,.05);
  d=min(d,caixa(p-vec3(0,.16,.16),vec3(.62,.012,.11),.010));d=min(d,caixa(p-vec3(0,-.055,.12),vec3(.56,.012,.10),.010));
  for(int i=-1;i<2;i+=2)for(int j=0;j<2;j++){float s=float(i)*(j==0?.42:.20);d=min(d,reta(p,vec3(s,.16,.20),vec3(s,-.05,.16),.008));d=min(d,reta(p,vec3(s,.16,.09),vec3(s,-.05,.06),.008));}
  d=min(d,caixa(p-vec3(0,.02,-.47),vec3(.20,.008,.07),.007));d=min(d,caixa(p-vec3(0,.10,-.48),vec3(.008,.09,.06),.007));
  d=min(d,length(vec2(length(p.yz-vec2(-.19,.22))-.035,abs(abs(p.x)-.13)))-.016);d=min(d,reta(vec3(abs(p.x),p.yz),vec3(.04,-.05,.20),vec3(.13,-.19,.22),.008));return d;}
float helice(vec3 p){vec3 q=p-vec3(0,0,.45);return max(length(q.xy)-.17,abs(q.z)-.004);}
vec3 av(vec3 p,int i){float l=lt(),f=float(i);vec3 c=vec3(1.0-.50*l-f*.75,1.62+f*.62+.05*sin(l*1.7+f*2.),1.7-f*.5);vec3 q=p-c;q.xz*=rot(-1.12);q.xy*=rot(.14*sin(l*1.3+f)+.10);return q/.82;}
vec2 mapa(vec3 p){int k=pl();vec2 r=vec2(9.,0.);
  if(k==2){ // salão: abóbada, piso e três geradores por fila
    vec3 q=p;float ab=-(length(vec2(q.x,max(q.y-.35,0.)))-1.25)-.03*vn(q.zy*5.)-.02*vn(q.xz*9.);r=vec2(ab*.8,1.);
    r=junta(r,vec2(q.y+.62,7.)); r=junta(r,vec2(q.z+7.2,1.));
    float z=mod(q.z+.9,1.8)-.9; if(q.z<.9&&q.z>-6.3){vec3 g=vec3(q.x,q.y,z);
      float d=cone(g-vec3(0,-.42,0),.20,.50,.50,.03);d=min(d,cone(g-vec3(0,-.14,0),.09,.40,.36,.03));r=junta(r,vec2(d,8.));
      r=junta(r,vec2(cone(g-vec3(0,.02,0),.08,.17,.15,.02),9.)); float a=atan(g.z,g.x),n=abs(fract(a*16./(2.*PI))-.5)/16.*2.*PI*.5;float al=max(abs(g.y+.42)-.15,abs(length(g.xz)-.50)-.02);al=max(al,(n-.055)*.9);r=junta(r,vec2(al*.8,10.));
      float co=abs(length(g.xz)-.62)-.006;co=max(co,min(abs(g.y+.32)-.006,min(abs(g.y+.44)-.006,1.)));r=junta(r,vec2(co*.9,9.));}
    float az=mod(q.z,1.2)-.6;float arc=max(abs(length(vec2(q.x,max(q.y-.35,0.)))-1.22)-.035,abs(az)-.05);r=junta(r,vec2(arc*.8,11.));
    float tr=caixa(vec3(abs(q.x)-1.08,q.y-.42,q.z),vec3(.05,.05,9.),.01);r=junta(r,vec2(tr,9.));
    float po=caixa(vec3(q.x,q.y-.50,q.z+2.6-.35*lt()),vec3(1.05,.07,.10),.01);r=junta(r,vec2(po,12.));
    return r;}
  float h=alto(p.xz),d=(p.y-h)*.36; 
  if(k==1){float c=p.z-C0.z-.02;d=smax(d,c,.01);
    vec3 q=p-C0;float sa=max(caixa(vec3(q.x,q.y+.03,q.z),vec3(.78,.17,.45),.03),-9.);sa=smin(sa,length(vec2(q.y-.10,max(abs(q.x)-.64,0.)))-.15,.03);sa=max(sa,abs(q.z)-.45);
    float po=reta(p,vec3(-1.0,1.62,C0.z),vec3(-.86,-.33,C0.z),.050);po=min(po,reta(p,vec3(-.86,-.33,C0.z),vec3(-.70,-.36,C0.z),.050));
    float tu=reta(p,vec3(.72,-.37,C0.z),vec3(2.6,-.46,C0.z),.055);
    d=max(d,-min(sa,min(po,tu)));r=vec2(d*.9,p.z>C0.z-.03?2.:1.);
    r=junta(r,vec2(max(reta(p,vec3(-1.0,1.66,C0.z-.03),vec3(-.86,-.33,C0.z-.03),.034),-.1),6.));
    float rio=caixa(p-vec3(-1.25,1.56,-.9),vec3(.42,.06,.55),.03);r=junta(r,vec2(rio,6.));
    for(int i=0;i<4;i++){vec3 g=q-vec3(-.51+.34*float(i),-.13,-.10);float e=cone(g,.065,.105,.105,.012);e=min(e,cone(g-vec3(0,.085,0),.03,.075,.06,.01));r=junta(r,vec2(e,8.));r=junta(r,vec2(cone(g-vec3(0,.13,0),.02,.03,.03,.005),9.));}
    vec3 pe=q-vec3(.70,-.155,.0);r=junta(r,vec2(min(reta(pe,vec3(0,0,0),vec3(0,.035,0),.010),length(pe-vec3(0,.058,0))-.011),12.));
    return r;}
  r=vec2(d,1.);float ci;r=junta(r,vec2(tubos(p,ci),5.));
  r=junta(r,vec2(caixa(p-vec3(0.,1.98,-.42),vec3(.36,.09,.08),.01),13.));float ca=caixa(p-vec3(0.,-.38,1.80),vec3(.60,.17,.15),.01);r=junta(r,vec2(ca,13.));
  if(k==3)for(int i=0;i<2;i++){vec3 q=av(p,i);float b=length(q)-.85;if(b>.1)r=junta(r,vec2(b*.82,14.));else{r=junta(r,vec2(aviao(q)*.75,14.));r=junta(r,vec2(helice(q)*.75,15.));}}
  return r;}
Mat material(float m,vec3 p){int k=pl();float l=lt();
  if(k==2){ if(m<1.5)return Mat(mix(vec3(.16,.14,.12),vec3(.30,.27,.22),vn(p.zy*6.)*.6+vn(p.xz*11.)*.4),.8,vec3(.030,.022,.012),0.);
    if(m<7.5){vec2 g=abs(fract(p.xz*2.5)-.5);return Mat(mix(vec3(.10,.16,.15),vec3(.16,.24,.22),step(.03,min(.5-g.x,.5-g.y))),.18,vec3(.008),0.);}
    if(m<8.5)return Mat(vec3(.05,.27,.22),.28,vec3(.0,.012,.010),.1); if(m<9.5)return Mat(vec3(.85,.52,.06),.3,vec3(.05,.03,0),.1);
    if(m<10.5)return Mat(vec3(.02,.06,.06),.5,vec3(0),0.); if(m<11.5)return Mat(vec3(.42,.38,.32),.7,vec3(.03,.022,.01),0.); return Mat(vec3(.90,.30,.05),.35,vec3(.05,.01,0),.1);}
  if(m<1.5){vec3 n=normalize(vec3(alto(p.xz-vec2(.03,0.))-alto(p.xz+vec2(.03,0.)),.06,alto(p.xz-vec2(0.,.03))-alto(p.xz+vec2(0.,.03))));float f=vn(p.xz*9.)*.6+vn(p.xz*26.)*.4;vec3 c=mix(vec3(.006,.030,.012),vec3(.045,.115,.030),clamp(copa(p.xz)*2.6*(.6+.8*f),0.,1.));if(abs(p.x)<.36&&p.z>-.35&&p.z<1.7)c=mix(vec3(.10,.15,.05),vec3(.17,.20,.08),f);if(k==1&&alto(p.xz)-p.y>.12)c=vec3(.25,.19,.13);vec3 lz=vec3(0.);if(k==0){c=mix(c,vec3(.03,.05,.03),.45)*vec3(.24,.27,.42);float u=.62+.38*sin(l*4.2-1.);vec2 g=vec2(p.x,(p.y-.62)*1.25);float e=length(g);lz=vec3(1.,.42,.08)*((exp(-e*e*7.)*1.5+exp(-e*e*1.7)*.26)*u+ss(.07,.0,abs(e-fract(l*.55)*1.9))*.55*exp(-e*1.1))*(.55+.9*clamp(copa(p.xz)*2.4,0.,1.));}return Mat(c,.95,lz,.1);}
  if(m<2.5){float f=.5+.5*sin(p.y*16.+3.*fb(p.xy*2.3)*3.+p.x*2.);vec3 c=mix(vec3(.17,.105,.065),vec3(.30,.20,.125),f);c*=.75+.5*vn(p.xy*17.);float s=alto(vec2(p.x,C0.z))-p.y;c=mix(vec3(.05,.15,.03),c,ss(.03,.07,s));return Mat(c,.85,vec3(.01),0.);}
  if(m<5.5)return Mat(k==0?vec3(.16,.17,.22):vec3(.62,.66,.68),.3,k==0?vec3(1.,.42,.08)*exp(-pow((p.y-.62)*1.9,2.))*.22:vec3(.02),0.);
  if(m<6.5){float f=.5+.5*sin(p.y*26.+l*15.+sin(p.x*30.));return Mat(vec3(.02,.25,.45),.12,vec3(.02,.30,.50)*(.5+.7*f),.2);}
  if(m<8.5)return Mat(vec3(.05,.35,.28),.3,vec3(.0,.05,.04),.1); if(m<9.5)return Mat(vec3(.9,.55,.06),.3,vec3(.25,.14,.0),.1);
  if(m<12.5)return Mat(vec3(.95,.45,.1),.5,vec3(.4,.15,.02),.1); if(m<13.5){vec2 g=abs(fract(vec2(p.x*8.,p.y*7.+.3))-.5);float j=step(g.x,.26)*step(g.y,.30)*step(1.5,p.z);return Mat(mix(vec3(.72,.66,.54),vec3(.06,.08,.10),j)*(k==0?.16:1.),.6,vec3(.02)+vec3(1.,.62,.20)*j*(k==0?1.5:.18),0.);}
  if(m<14.5)return Mat(vec3(.34,.33,.20),.5,vec3(.02),.1); return Mat(vec3(.25,.22,.18),.5,vec3(.03),.5);}
vec3 fundo(vec3 d){int k=pl();float y=d.y*.5+.5;if(k==2)return vec3(.05,.035,.02);if(k==3)return mix(vec3(.74,.52,.34),vec3(.30,.38,.46),ss(.45,.85,y));if(k==0)return mix(mix(vec3(.95,.42,.18),vec3(.42,.20,.34),ss(.49,.58,y))*.62,vec3(.02,.035,.12),ss(.54,.70,y));return mix(vec3(.72,.80,.80),vec3(.10,.34,.62),ss(.46,.86,y));}
vec3 brilho(vec3 o,vec3 d,float s){int k=pl();vec3 c=vec3(0);float l=lt();
  if(k==2){for(int i=0;i<6;i++){vec3 p=vec3(0.,1.18,.4-1.2*float(i))-o;float b=dot(p,d);if(b<0.||b>s+.3)continue;float e=length(p-d*b);c+=vec3(1.,.78,.45)*(exp(-e*e*60.)*.55+exp(-e*e*4.)*.10);}return c;}
  if(k==1){for(int i=0;i<5;i++){vec3 p=C0+vec3(-.52+.26*float(i),.17,.02)-o;float b=dot(p,d);float e=length(p-d*b);c+=vec3(1.,.72,.34)*(exp(-e*e*900.)*.9+exp(-e*e*30.)*.13);}return c;}
  if(false){ // nuvem baixa na serra: desligada, saía em blocos
    for(int i=0;i<5;i++){float z=-1.9+.5*float(i);float b=(z-o.z)/d.z;if(b<0.||b>s)continue;vec3 p=o+d*b;float n=fb(vec2(p.x*.7+l*.10+float(i)*3.,p.y*1.6));c+=(k==0?vec3(.55,.34,.34):vec3(.75,.80,.82))*ss(.42,.72,n)*exp(-pow((p.y-1.75-.1*float(i))*2.2,2.))*.22;}}
  return c;}
Cam camera(){int k=pl();float l=lt();
  if(k==0){float e=1.-exp(-l*.8);return Cam(vec3(.6*sin(l*.35-.5),mix(1.35,.95,e),mix(7.0,4.9,e)),vec3(0.,.46,0.),1.40,4.6,.008);}
  if(k==1){float e=ss(.15,2.6,l);return Cam(vec3(mix(.5,.05,e),mix(1.0,.05,e),mix(5.6,2.95,e)),vec3(0.,mix(.55,-.06,e),C0.z),1.36,mix(5.8,3.3,e),.006);}
  if(k==2)return Cam(vec3(.30*sin(l*.4-.4),.42,2.55-.42*l),vec3(0.,-.02,-2.2),.92,2.6,.008);
  return Cam(vec3(.3*sin(l*.4),1.05,5.6-.15*l),vec3(0.,.92,0.),1.36,4.2,.008);}
