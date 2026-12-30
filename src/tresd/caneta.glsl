// planos: furo tampa corte fechada
// A tampa da caneta e o furo. Planos: 0 furo de perto; 1 a tampa inteira; 2 corte: o ar atravessa a garganta; 3 o mesmo corte sem o furo: o ar para na tampa.
// T[1], T[2]: começo dos planos 1 e 2.
int pl(){return t<T[1]?0:t<T[2]?1:t<T[3]?2:3;}
float lt(){int k=pl();return k==0?t:t-T[k];}
const vec3 AZUL=vec3(.02,.13,.62);
float tampa(vec3 p){
  float d=cone(p,1.,.30,.225,.035);
  d=smax(d,-cone(p-vec3(0,-.17,0),1.,.262,.185,.03),.02);            // oca por dentro
  if(pl()<3)d=smax(d,-(length(p.xz)-.082),.03);                        // o furo
  else d=smin(d,max(length(p.xz)-.215,abs(p.y-.93)-.05),.02);
  vec3 c=p-vec3(0,.12,.335); float h=caixa(c,vec3(.062,.78,.026),.024); h=smin(h,caixa(p-vec3(0,.86,.27),vec3(.062,.06,.09),.022),.05); h=smin(h,length((p-vec3(0,-.60,.325))*vec3(1.,1.,1.))-.062,.05);
  return min(d,smax(h,-(length(p.xz)-.20),.02));}
vec3 pos(vec3 p){int k=pl();float l=lt();
  if(k==0){p.yz*=rot(-.62);p.xz*=rot(.5+l*.55);return p;}
  if(k==1){float q=1.-exp(-l*7.);p.y-=mix(1.3,-.22,q)+.04*sin(l*2.2);p.xy*=rot(.42-.12*l);p.xz*=rot(2.6*(1.-q)+.5+l*1.1);return p;}
  return p;}
vec2 mapa(vec3 p){int k=pl();vec3 q=pos(p);
  if(k<2){float d=tampa(q);vec2 r=vec2(d,1.);if(k==1){float c=p.y+1.55;if(c<r.x)r=vec2(c,0.);}return r;}
  float corte=q.z-.03; vec3 a=q; a.xz*=rot(1.35);                       // presilha para o lado, corte de frente
  float d=smax(tampa(a),corte,.008); vec2 r=vec2(d,q.z>.018?2.:1.);
  float rr=.385+.02*sin(q.y*5.)+.012*sin(q.y*16.); vec3 w=q;w.x*=.95; float g=abs(length(w.xz)-rr-.13)-.13; g=smax(g,corte-.02,.02); g*=.8; if(g<r.x)r=vec2(g,q.z>.036?4.:3.);
  return r;}
Mat material(float m,vec3 p){
  if(m<.5)return Mat(vec3(.95,.62,.10),.75,vec3(0),0.);
  if(m<1.5)return Mat(AZUL,.24,vec3(0),.35);
  if(m<2.5)return Mat(vec3(.10,.34,.98),.45,vec3(.0,.03,.12),.2);
  if(m<3.5)return Mat(vec3(.80,.16,.17),.28,vec3(.03,0,0),.5);
  return Mat(vec3(.95,.45,.42),.5,vec3(.03,.0,.0),.3);}
vec3 fundo(vec3 d){float y=d.y*.5+.5;return pl()>1?mix(vec3(.035,.05,.11),vec3(.10,.15,.30),ss(.2,.9,y)):mix(vec3(.88,.46,.05),vec3(1.05,.72,.20),ss(.2,.8,y));}
vec3 brilho(vec3 o,vec3 d,float s){ // o ar: bolinhas de luz que se apertam, passam pelo furo e se abrem de novo
  if(pl()<2)return vec3(0);vec3 c=vec3(0);float l=lt();
  if(pl()==3){for(int i=0;i<30;i++){float f=float(i),v=fract(f*.6180+l*.33),an=f*2.399+l*.5,q=ss(.0,.72,v),y=mix(2.3,1.16+.16*fract(f*.71),q)+.05*sin(l*3.+f)*q,ra=mix(.28,.10+.22*fract(f*.377),q);
    vec3 p=vec3(cos(an)*ra,y,sin(an)*ra*.4+.02),w=p-o;float b=dot(w,d);if(b>s+.25)continue;float e=length(w-d*b);
    c+=mix(vec3(.35,.80,1.),vec3(1.,.22,.12),q)*(exp(-e*e*5200.)*2.6+exp(-e*e*420.)*.22)*ss(0.,.06,v)*ss(1.,.90,v);}
    return c;}
  for(int i=0;i<34;i++){float f=float(i),v=fract(f*.6180+l*.42),y=mix(2.3,-2.5,v),an=f*2.399+l*.8;
    float ra=y>1.45?.30:y>.98?mix(.045,.30,(y-.98)/.47):y>.78?.045:y>-1.?mix(.16,.045,(y+1.)/1.78):.24; ra*=.35+.65*fract(f*.377);
    vec3 p=vec3(cos(an)*ra,y,sin(an)*ra*.4+.02),q=p-o;float b=dot(q,d);if(b>s+.25)continue;float e=length(q-d*b);
    c+=vec3(.35,.80,1.)*(exp(-e*e*5200.)*2.6+exp(-e*e*420.)*.22)*ss(0.,.06,v)*ss(1.,.94,v);}
  return c;}
Cam camera(){int k=pl();float l=lt();
  if(k==0){float z=mix(1.9,1.05,1.-exp(-l*2.2));return Cam(vec3(.18-.1*l,1.25,z+.45),vec3(0,.62,.52),1.35,length(vec3(.18-.1*l,.5,z)),.010);}
  if(k==1)return Cam(vec3(.5*sin(l*.3),.35,3.5-.4*l),vec3(0,.24,0),1.35,3.3,.02);
  float z=mix(5.4,3.1,ss(0.,2.8,l));return Cam(vec3(.55*sin(l*.35-.3),mix(.1,.95,ss(.2,2.8,l)),z),vec3(0,mix(.1,.80,ss(.2,2.8,l)),0),1.35,z,.02);}
