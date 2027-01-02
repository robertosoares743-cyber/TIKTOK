#version 300 es
precision highp float; precision highp int; precision highp sampler2D;
uniform vec2 R; uniform float t, T[12]; uniform vec4 J; out vec4 saida;
uniform float D, P[8];                 // D: duração do plano; P: segundo de cada palavra marcada, contado do começo do plano (1e6 = não há)
uniform sampler2D X0, X1, X2, X3, AMB; // fotos pedidas no cabeçalho da cena e o ambiente de 360 graus
uniform vec2 H;                        // sorteio do rebote, um por passada
#define PI 3.14159265
//DEFS
float PX=0.; vec3 NO=vec3(0,1,0);      // PX: tamanho de um ponto da tela em unidades da cena; NO: a normal, que a cena pode entortar dentro de material()
float marca(int i,float padrao){return P[i]<1e5?P[i]:padrao;}
// ruído com conta inteira: não muda com a ordem da conta, então a célula vizinha nunca discorda e não há emenda
float rh(vec2 p){uvec2 q=uvec2(ivec2(floor(p)));q=1103515245u*((q>>1u)^q.yx);return float(1103515245u*(q.x^(q.y>>3u)))/4294967295.;}
float rh3(vec3 p){uvec3 q=uvec3(ivec3(floor(p)));q=1103515245u*((q>>1u)^q.yzx);return float(1103515245u*((q.x^q.z)^(q.y>>3u)))/4294967295.;}
float rv(vec2 p){vec2 i=floor(p),f=p-i;f=f*f*(3.-2.*f);return mix(mix(rh(i),rh(i+vec2(1,0)),f.x),mix(rh(i+vec2(0,1)),rh(i+1.),f.x),f.y);}
float rv3(vec3 p){vec3 i=floor(p),f=p-i;f=f*f*(3.-2.*f);vec2 o=vec2(0,1);return mix(mix(mix(rh3(i),rh3(i+o.yxx),f.x),mix(rh3(i+o.xyx),rh3(i+o.yyx),f.x),f.y),mix(mix(rh3(i+o.xxy),rh3(i+o.yxy),f.x),mix(rh3(i+o.xyy),rh3(i+1.),f.x),f.y),f.z);}
float rf(vec2 p){float s=rv(p)*.5;p=mat2(1.6,1.2,-1.2,1.6)*p+3.;s+=rv(p)*.25;p=mat2(1.6,1.2,-1.2,1.6)*p+7.;return s+rv(p)*.125;}
float rf3(vec3 p){float s=rv3(p)*.5;p=mat3(0.,1.6,1.2,-1.6,.72,-.96,-1.2,-.96,1.28)*p+3.;s+=rv3(p)*.25;p=mat3(0.,1.6,1.2,-1.6,.72,-.96,-1.2,-.96,1.28)*p+7.;return s+rv3(p)*.125;}
// foto em três eixos, já em luz linear; o nível sai da distância porque derivada dentro de if não é confiável
vec3 foto(sampler2D X,vec2 u,float escala){return textureLod(X,vec2(u.x,-u.y)*escala,max(log2(PX*escala*float(textureSize(X,0).x)+1e-6)-.3,0.)).rgb;}
vec3 tri(sampler2D X,vec3 p,vec3 n,float escala){vec3 w=pow(abs(n),vec3(4.));w/=w.x+w.y+w.z;return foto(X,p.zy,escala)*w.x+foto(X,p.xz+.37,escala)*w.y+foto(X,p.xy+.71,escala)*w.z;}
float luma(vec3 c){return dot(c,vec3(.3,.59,.11));}
vec3 relevo(sampler2D X,vec3 p,vec3 n,float escala,float forca){ // entorta a normal pelo claro e escuro da foto
  float e=max(PX,.6/(escala*float(textureSize(X,0).x))),a=luma(tri(X,p,n,escala)); vec3 g=vec3(luma(tri(X,p+vec3(e,0,0),n,escala)),luma(tri(X,p+vec3(0,e,0),n,escala)),luma(tri(X,p+vec3(0,0,e),n,escala)))-a;
  g=g/e/escala*.02*forca; g-=n*dot(g,n); float l=length(g); return normalize(n-g/(1.+l));}
vec2 mapa360(vec3 d){return vec2(atan(d.z,d.x)/(2.*PI)+.5,acos(clamp(d.y,-1.,1.))/PI);}
vec3 globo(sampler2D X,vec3 n,float raio){return textureLod(X,vec2(atan(n.x,n.z)/(2.*PI)+.5,acos(clamp(n.y,-1.,1.))/PI),max(log2(PX/(2.*PI*raio)*float(textureSize(X,0).x)),0.)).rgb;} // mapa-múndi numa esfera: Greenwich em +z, leste para +x
float ss(float a,float b,float x){return smoothstep(a,b,x);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float smax(float a,float b,float k){return -smin(-a,-b,k);}
float caixa(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float cone(vec3 p,float h,float r1,float r2,float r){ // cilindro que afina, com a quina arredondada
  float k=mix(r1,r2,clamp((p.y+h)/(2.*h),0.,1.)); vec2 d=vec2(length(p.xz)-k,abs(p.y)-h)+r; return (length(max(d,0.))+min(max(d.x,d.y),0.)-r)*.96;}
struct Luz{vec3 key;float forca;};
// material: cor, rugosidade, brilho próprio, translúcido
struct Mat{vec3 cor;float rug;vec3 luz;float trans;};
struct Cam{vec3 de,para;float zoom,foco,abre;};
vec3 ambiente(vec3 d,float rug); // a foto de 360 graus pedida no cabeçalho, borrada pela rugosidade; sem ela, o estúdio
//CENA
#if defined(REFLEXO)||defined(REBOTE)
#define SEGUNDO
#endif
#ifndef REFLEXO
#define REFLEXO 0
#endif
#ifndef REBOTE
#define REBOTE 0.
#endif
// o que a cena pode regular com #define; aqui ficam os valores de quem não define
#ifndef LUZ
#define LUZ 1.
#endif
#ifndef LUZ_DIR
#define LUZ_DIR vec3(-.6,.85,.6)
#endif
#ifndef LUZ_COR
#define LUZ_COR vec3(1.)
#endif
#ifndef VEU
#define VEU 0.
#endif
#ifndef PREENCHE
#define PREENCHE 1.
#endif
#ifndef NEVOA_INI
#define NEVOA_INI 5.
#endif
#ifndef NEVOA_FIM
#define NEVOA_FIM 13.
#endif
#ifndef PASSOS
#define PASSOS 150
#endif
#ifndef PASSO_RAIO
#define PASSO_RAIO .92
#endif
#ifndef LONGE
#define LONGE 14.
#endif
#ifndef AMB_GIRO
#define AMB_GIRO 0.
#endif
#ifndef AMB_FORCA
#define AMB_FORCA 1.
#endif
// em laço que o compilador não abre: cada mapa() escrito aqui vira mais uma cópia da cena inteira no programa, e compilar era o que mais demorava
vec3 normal(vec3 p){vec3 n=vec3(0.);for(int i=min(int(t),0);i<4;i++){vec3 e=.5773*(2.*vec3((((i+3)>>1)&1),((i>>1)&1),(i&1))-1.);n+=e*mapa(p+e*.0014).x;}return normalize(n);}
float sombra(vec3 o,vec3 d,float k,int n){float r=1.,s=.02;for(int i=0;i<n;i++){float h=mapa(o+d*s).x;r=min(r,k*h/s);s+=clamp(h,.012,.22);if(r<.004||s>5.)break;}r=clamp(r,0.,1.);return r*r*(3.-2.*r);}
float oclus(vec3 p,vec3 n){float a=0.,k=1.;for(int i=1;i<6;i++){float h=.035*float(i*i)*.6+.01;a+=(h-mapa(p+n*h).x)*k;k*=.72;}return clamp(1.-1.9*a,0.,1.);}
float ggx(vec3 n,vec3 v,vec3 l,float r){vec3 h=normalize(v+l);float a=r*r,d=max(dot(n,h),0.);d=d*d*(a*a-1.)+1.;float f=.04+.96*pow(1.-max(dot(v,h),0.),5.);return a*a/(PI*d*d)*f*.25/max(.12,max(dot(n,v),0.)*.7+.3);}
vec3 estudio(vec3 d){ // caixas de luz que aparecem no reflexo
  vec3 c=fundo(d)*.55; c+=vec3(1.,.96,.9)*3.2*ss(.80,.93,dot(d,normalize(vec3(-.6,.75,.55)))); c+=vec3(.7,.85,1.)*1.6*ss(.86,.94,dot(d,normalize(vec3(.95,.15,.2)))); return c;}
#ifdef TEM_AMB
vec3 ambiente(vec3 d,float rug){ // cada passada lê um pouco ao lado: somadas, apagam os quadrados do nível borrado
  d.xz*=rot(AMB_GIRO); float w=float(textureSize(AMB,0).x),l=clamp(log2(1.+w*.24*rug*rug),0.,log2(w)-2.); vec2 u=mapa360(d)+(J.xy-.5)*exp2(l)/vec2(w,w*.5);
  vec3 c=textureLod(AMB,vec2(u.x,clamp(u.y,.5*exp2(l)/(w*.5),1.-.5*exp2(l)/(w*.5))),l).rgb; float m=max(c.r,max(c.g,c.b)); return c*(1.+3.*m*m*m*m)*AMB_FORCA;} // a foto vem cortada no branco: devolve a força do que brilha
#define REFLETE(d,r) ambiente(d,r)
#else
vec3 ambiente(vec3 d,float rug){return estudio(d);}
#define REFLETE(d,r) estudio(d)
#endif
vec3 cheia(vec3 n){ // luz de preenchimento
#ifdef TEM_AMB
  return ambiente(n,1.)*1.5*PREENCHE;
#else
  return (vec3(.62,.75,1.)*.62*max(dot(n,normalize(vec3(.8,.25,.7)))*.5+.5,0.)+.22)*PREENCHE;
#endif
}
#ifdef SEGUNDO
vec3 visto(vec3 o,vec3 d,int passos,float longe,vec3 vazio){ // o que um segundo raio encontra, com luz simples
  float s=.02;vec2 h;bool bate=false;for(int i=0;i<passos;i++){h=mapa(o+d*s);if(h.x<.002*s+.0005){bate=true;break;}s+=h.x*PASSO_RAIO;if(s>longe)break;} if(!bate)return vazio;
  vec3 p=o+d*s,n=normal(p),k=normalize(LUZ_DIR),g=NO;NO=n;Mat M=material(h.y,p);n=NO;NO=g;float nl=max(dot(n,k),0.);
  return M.cor*((nl>0.?nl*sombra(p+n*.006,k,11.,16):0.)*vec3(1.,.95,.88)*2.5*LUZ_COR+cheia(n)*.8)*LUZ+M.luz;}
#endif
void main(){
  vec2 uv=(gl_FragCoord.xy+J.xy-.5-.5*R)/R.x; Cam c=camera(); vec3 f=normalize(c.para-c.de),r=normalize(cross(f,vec3(0,1,0))),u=cross(r,f);
  vec3 d=normalize(f*c.zoom+r*uv.x+u*uv.y),pf=c.de+d*(c.foco/dot(d,f)); float a=J.z*2.*PI,q=sqrt(J.w)*c.abre; vec3 o=c.de+(r*cos(a)+u*sin(a))*q; d=normalize(pf-o);
  float s=.02,m=-1.,ant=0.,pt=1./(R.x*c.zoom);vec2 h; PX=pt*c.foco; for(int i=0;i<PASSOS;i++){h=mapa(o+d*s);if(h.x<.0006*s){m=h.y;break;}ant=s;s+=h.x*PASSO_RAIO;if(s>LONGE)break;}
  if(m<0.&&s<LONGE&&h.x<.01*s)m=h.y;                                                                                       // acabou a conta raspando na borda: é superfície, não céu
  if(m>=0.&&h.x<-.0006*s){float b=s;for(int i=0;i<6;i++){float x=.5*(ant+b);vec2 w=mapa(o+d*x);if(w.x<0.){b=x;h=w;}else ant=x;}s=b;m=h.y;} // passou da casca: volta até a face da frente
  vec3 col=fundo(d);
  if(m>=0.){ PX=pt*s; vec3 p=o+d*s,n=normal(p),v=-d,k=normalize(LUZ_DIR); NO=n; Mat M=material(m,p); n=NO;
    bool mt=M.rug<0.; float rg=abs(M.rug); vec3 kd=mt?vec3(0.):M.cor;                                                       // rugosidade negativa quer dizer metal: o reflexo leva a cor
    float oc=oclus(p,n),nl=max(dot(n,k),0.),sm=nl>0.?sombra(p+n*.004,k,11.,34):0.,fr=pow(1.-max(dot(n,v),0.),5.);
    vec3 rim=normalize(vec3(.55,.5,-.9)),x=kd*(vec3(1.,.95,.88)*2.5*nl*sm*LUZ_COR+cheia(n)*oc);
    x+=kd*M.trans*(vec3(1.,.95,.9)*pow(max(dot(-n,k)*.5+.5,0.),1.5)*.9*LUZ_COR+.25)*oc;
    x+=vec3(1.,.96,.9)*2.8*nl*sm*ggx(n,v,k,max(rg,.04))*LUZ_COR*(mt?M.cor*6.:vec3(1.));
    x+=vec3(.8,.9,1.)*max(dot(n,rim),0.)*oc*(kd*1.2+.25*pow(1.-max(dot(n,v),0.),4.)+VEU*1.7*(.15+.85*pow(1.-max(dot(n,v),0.),2.)));                                       // contorno: leva a cor do material e só clareia na borda
    vec3 re=REFLETE(reflect(d,n),rg);
#ifdef SEGUNDO
    bool esp=mt||rg<.3; if(esp?REFLEXO>0:REBOTE>0.){ // um raio só por passada: liso reflete o vizinho, fosco recebe a cor dele
      vec3 e=normalize(abs(n.y)<.9?cross(n,vec3(0,1,0)):cross(n,vec3(1,0,0))),g=cross(n,e);float w=sqrt(H.x),y=H.y*2.*PI;
      vec3 z=visto(p+n*.01,esp?normalize(reflect(d,n)+(e*cos(y)+g*sin(y))*w*rg*rg*1.5):normalize((e*cos(y)+g*sin(y))*w+n*sqrt(1.-H.x)),esp?REFLEXO:20,esp?8.:REBOTE,esp?re:vec3(0.)); if(esp)re=z; else x+=kd*z/max(LUZ,.001);}
#endif
    col=x*LUZ+M.luz;
    col+=mt?re*(M.cor+(1.-M.cor)*fr*(1.-rg))*mix(oc,1.,.4):re*(.04+.6*fr)*(1.-rg)*oc;
    col=mix(col,fundo(d),ss(NEVOA_INI,NEVOA_FIM,s)); }
  col+=brilho(o,d,s); saida=vec4(min(max(col,0.),vec3(12.)),1.);
}
