// planos: ilha brinco escudo linha
// A ilha de Tatuoca e a medida, reconstrução nossa e fora de escala. 0 a ilha no meio da baía, com a casa; 1 um brinco chega perto da agulha; 2 o campo da Terra desvia o vento do Sol; 3 a linha do equador magnético atravessa a ilha.
int pl(){return t<T[1]?0:t<T[2]?1:t<T[3]?2:3;}
float lt(){int k=pl();return k==0?t:t-T[k];}
float h1(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+1.),f.x),f.y);}
float fb(vec2 p){return vn(p)*.5+vn(p*2.1+3.)*.25+vn(p*4.3+7.)*.125;}
float reta(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,c=b-a;return length(q-c*clamp(dot(q,c)/dot(c,c),0.,1.))-r;}
vec2 junta(vec2 a,vec2 b){return b.x<a.x?b:a;}
float copa(vec2 p){p=rot(.62)*p+.10*sin(p.yx*3.7)+.05*sin(p.yx*8.3+1.);float r=0.;for(int i=0;i<2;i++){vec2 q=p*(i==0?6.5:9.5)+float(i)*3.7,c=floor(q),f=fract(q)-.5-.22*(vec2(h1(c),h1(c+5.))-.5);r=max(r,sqrt(max(0.,.17-dot(f,f)))*(.7+.5*h1(c+9.))*(i==0?1.:.8));}return r;}
float costa(vec2 p){return length(p*vec2(1.,1.42)+.10*sin(p.yx*3.+1.))-1.12-.16*(fb(p*1.6+4.)-.43)*2.;}   // <0 dentro da ilha
float limpo(vec2 p){return min(length((p-vec2(.0,.18))*vec2(1.,1.15))-.40,max(abs(p.x-.05)-.07,-p.y+.1));}      // clareira e trilha até o cais
float terra(vec2 p){float c=costa(p);return .11*ss(.10,-.35,c)-.06+.03*ss(-.1,-.6,c)+copa(p)*.50*ss(-.10,-.22,c)*ss(.0,.10,limpo(p));}
float linhaz(){return mix(1.9,-1.3,ss(.1,3.6,lt()));}
float agulha(){float l=lt(),e=ss(.25,1.5,l);return .10*sin(l*9.)*exp(-l*1.2)+e*(1.05+.13*sin(l*11.)*exp(-max(l-1.2,0.)*.9));}
vec3 brc(){float l=lt(),e=ss(.0,1.4,l);return vec3(mix(1.9,.72,e)+.03*sin(l*2.),mix(1.5,.74,e)+.03*sin(l*2.7),mix(-.6,-.16,e));}
vec2 mapa(vec3 p){int k=pl();vec2 r=vec2(9.,0.);
  if(k==1){ // aparelho com agulha e o brinco
    r=vec2(p.y+.42,1.); float c=cone(p-vec3(0,-.20,0),.20,.98,.94,.05);c=max(c,-cone(p-vec3(0,.02,0),.12,.84,.84,.01));r=junta(r,vec2(c,2.));
    r=junta(r,vec2(max(length(p.xz)-.84,abs(p.y+.085)-.012),3.)); r=junta(r,vec2(cone(p-vec3(0,-.02,0),.05,.055,.030,.01),2.));
    vec3 q=p-vec3(0,.055,0);q.xz*=rot(agulha());float w=.085*(1.-abs(q.z)/.72);float a=max(max(abs(q.x)-w,abs(q.y)-.014)*.9,abs(q.z)-.72);r=junta(r,vec2(a*.9,q.z<0.?4.:5.));
    vec3 b=p-brc();b.xz*=rot(.7+.5*sin(lt()*1.7));float g=length(vec2(length(b.xy)-.27,b.z))-.034;g=min(g,length(b-vec3(0,-.33,0))-.062);g=min(g,reta(b,vec3(0,.27,0),vec3(0,.36,0),.016));r=junta(r,vec2(g,6.));
    return r;}
  if(k==2){ // a Terra e as linhas do campo
    r=vec2(length(p)-.62,7.);vec3 q=p;q.xy*=rot(.19);float ra=length(q),st=max(length(q.xz)/ra,.05),ph=atan(q.z,q.x)+.15*lt(),f=(fract(ph*8./(2.*PI))-.5)*2.*PI/8.;
    float Lq=ra/(st*st),ct=q.y/ra,g=sqrt(1.+4.*ct*ct/(st*st))/(st*st),d=9.;
    for(int i=0;i<3;i++){float Li=i==0?1.02:i==1?1.38:1.86;d=min(d,length(vec2((Lq-Li)/g,ra*st*sin(f)))-.0085);}
    d=max(d,.60-ra);r=junta(r,vec2(max(d*.55,ra>2.1?ra-2.0:-9.),8.));return r;}
  float h=terra(p.xz);r=vec2((p.y-h)*.45,1.);
  float w=p.y-.007*sin(p.x*7.+t*1.9+2.*sin(p.z*3.+t*.6))*sin(p.z*9.-t*1.5)-.003*sin(p.x*21.+p.z*15.+t*3.);r=junta(r,vec2(w*.8,2.));
  vec3 c=p-vec3(.0,.17,.10);float ca=caixa(c,vec3(.20,.085,.13),.008);r=junta(r,vec2(ca,3.));
  float te=max(dot(vec2(abs(c.z),c.y-.19),normalize(vec2(.62,1.))),-(c.y-.075));te=max(te,abs(c.x)-.235);r=junta(r,vec2(te,4.));
  vec3 c2=p-vec3(-.20,.13,.36);r=junta(r,vec2(caixa(c2,vec3(.07,.045,.06),.006),3.));r=junta(r,vec2(max(dot(vec2(abs(c2.z),c2.y-.095),normalize(vec2(.62,1.))),max(-(c2.y-.04),abs(c2.x)-.09)),4.));
  r=junta(r,vec2(caixa(p-vec3(.05,.045,1.08),vec3(.035,.012,.34),.005),5.));
  float bx=mix(1.25,.35,1.-exp(-t*.35));vec3 b=p-vec3(pl()==0?bx:.34,.035,pl()==0?1.55:1.32);b.xz*=rot(.35);float bo=caixa(b*vec3(1.,1.,1.+.9*ss(.0,-.2,b.x)),vec3(.15,.032,.052),.02);bo=min(bo,caixa(b-vec3(.02,.075,0.),vec3(.085,.006,.045),.004));r=junta(r,vec2(bo*.8,6.));
  return r;}
Mat material(float m,vec3 p){int k=pl();
  if(k==1){ if(m<1.5)return Mat(mix(vec3(.20,.09,.035),vec3(.34,.17,.07),.5+.5*sin(p.z*22.+4.*fb(p.xz*3.))),.45,vec3(0),0.);
    if(m<2.5)return Mat(vec3(.80,.50,.14),.22,vec3(.03,.018,.0),0.);
    if(m<3.5){float a=atan(p.x,-p.z),r=length(p.xz),e=ss(.02,.0,abs(fract(a*36./(2.*PI)+.5)-.5)*.17*r*2.-.004)*step(.70,r)*step(r,.79),f=ss(.03,.0,abs(fract(a*4./(2.*PI)+.5)-.5)*1.5*r-.012)*step(.56,r)*step(r,.79);return Mat(mix(vec3(.90,.86,.74),vec3(.06,.05,.05),clamp(e+f+ss(.008,.0,abs(r-.81)),0.,1.)),.6,vec3(.02),0.);}
    if(m<4.5)return Mat(vec3(.85,.04,.03),.25,vec3(.12,.0,.0),.1); if(m<5.5)return Mat(vec3(.10,.12,.16),.25,vec3(.0),0.); return Mat(vec3(.86,.86,.90),.10,vec3(.06,.06,.07),0.);}
  if(k==2){ if(m<7.5){vec3 n=normalize(p);n.xz*=rot(-.22*lt()-1.0);vec2 u=vec2(atan(n.z,n.x)*1.6,n.y*2.2);float c=ss(.44,.50,fb(u*1.5+2.)+.10*vn(u*7.)),v=ss(.48,.66,fb(u*2.3+9.)+.12*vn(u*12.));vec3 a=mix(vec3(.010,.075,.25),mix(vec3(.05,.17,.03),vec3(.28,.20,.09),vn(u*3.)),c);a=mix(a,vec3(.85),max(v*.75,ss(.86,.93,abs(n.y))));return Mat(a,.5,vec3(.0,.01,.03),0.);}
    return Mat(vec3(.20,.50,.75),.5,vec3(.10,.55,.85)*(.55+.45*sin(length(p)*9.-lt()*5.)),0.);}
  float z=k==3?ss(.085,.0,abs(p.z-linhaz()-.03*sin(p.x*5.+t*3.))):0.;vec3 lz=vec3(.75,.35,1.)*z*3.6;
  if(m<1.5){float c=costa(p.xz),f=vn(p.xz*23.);vec3 a=mix(vec3(.006,.030,.012),vec3(.045,.125,.030),clamp(copa(p.xz)*2.4*(.6+.8*f),0.,1.));a=mix(a,vec3(.16,.22,.06)*(.8+.4*f),ss(.07,.0,limpo(p.xz)));a=mix(a,vec3(.62,.48,.30),ss(-.13,-.07,c));return Mat(a,.95,lz,.1);}
  if(m<2.5){float c=costa(p.xz),e=ss(.20,.02,c+.03*sin(p.x*9.+p.z*7.+t*2.));float es=ss(.035,.0,abs(c-.06-.03*sin(t*1.3+p.x*3.)));return Mat(mix(vec3(.015,.085,.095),vec3(.13,.21,.15),e)+es*.35,.14,vec3(.0,.012,.014)+lz,0.);}
  if(m<3.5)return Mat(vec3(.86,.84,.78)*(1.-.8*step(abs(abs(p.x)-.10),.03)*step(abs(p.y-.175),.03)*step(.2,p.z)),.6,vec3(.03)+lz,0.);
  if(m<4.5)return Mat(vec3(.62,.20,.08)*(.85+.3*step(.5,fract(p.x*22.))),.7,vec3(.02,.004,0)+lz,0.); if(m<5.5)return Mat(vec3(.34,.22,.12),.8,lz,0.); return Mat(p.y>.09?vec3(.10,.35,.70):vec3(.88,.86,.80),.4,vec3(.02),0.);}
vec3 fundo(vec3 d){int k=pl();float y=d.y*.5+.5;
  if(k==1)return mix(vec3(.16,.08,.04),vec3(.52,.34,.20),ss(.2,.9,y));
  if(k==2){vec2 u=vec2(atan(d.z,d.x)*40.,d.y*40.),c=floor(u),f=fract(u)-.5;float h=h1(c);return mix(vec3(.006,.008,.028),vec3(.03,.02,.07),ss(.3,.8,y))+vec3(.8,.85,1.)*step(.93,h)*ss(.10,.0,length(f-.5*(vec2(h1(c+3.),h1(c+8.))-.5)));}
  return mix(vec3(.56,.66,.68),vec3(.18,.42,.66),ss(.46,.86,y));}
vec3 brilho(vec3 o,vec3 d,float s){int k=pl();vec3 c=vec3(0);float l=lt();
  if(k==2){float b=dot(-o,d),e=length(o+d*b);c+=vec3(.15,.45,1.)*exp(-pow(max(e-.60,0.)*9.,1.))*.55*step(.60,e);
    for(int i=0;i<46;i++){float f=float(i),v=fract(h1(vec2(f,3.))+l*.30),x=-3.4+6.2*v,y0=(h1(vec2(f,7.))-.5)*4.4,z0=(fract(f*.271)-.5)*.9;float k1=ss(-2.5,-.5,x)*exp(-max(x-.8,0.)*.25),y=sign(y0+.001)*mix(abs(y0),sqrt(y0*y0+2.1),k1);
      vec3 p=vec3(x,y,z0)-o;float bb=dot(p,d);if(bb>s+.05)continue;vec3 q=p-d*bb;float e2=length(q*vec3(.33,1.,1.));c+=vec3(1.,.62,.16)*exp(-e2*e2*1500.)*1.1;}
    vec3 p=vec3(-3.9,.0,-.6)-o;float bb=dot(p,d),e3=length(p-d*bb);c+=vec3(1.,.55,.15)*exp(-e3*e3*.55)*.75;return c;}
  if(k==3){float z=linhaz(),b=(z-o.z)/d.z;if(b>0.&&b<s+.02){vec3 p=o+d*b;c+=vec3(.55,.25,1.)*exp(-max(p.y,0.)*2.0)*1.25*(.8+.2*sin(p.x*17.+t*6.+p.y*9.))*ss(-.02,.02,p.y);}}
  return c;}
Cam camera(){int k=pl();float l=lt();
  if(k==0){float e=1.-exp(-l*.7);return Cam(vec3(.7*sin(l*.3-.5),mix(4.6,2.7,e),mix(5.0,4.0,e)),vec3(0.,.02,.10),1.80,4.4,.012);}
  if(k==1)return Cam(vec3(.25*sin(l*.5-.3),2.75-.12*l,2.15),vec3(.06,.06,.0),1.28,3.2,.014);
  if(k==2)return Cam(vec3(.35*sin(l*.35),.45,5.1-.16*l),vec3(0.,.05,0.),1.30,4.8,.006);
  return Cam(vec3(.5*sin(l*.3),2.9,3.7),vec3(0.,.02,.05),1.55,4.3,.010);}
