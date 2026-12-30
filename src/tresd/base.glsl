#version 300 es
precision highp float;
uniform vec2 R; uniform float t, T[12]; uniform vec4 J; out vec4 saida;
#define PI 3.14159265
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
//CENA
vec3 normal(vec3 p){vec2 e=vec2(.0008,-.0008);return normalize(e.xyy*mapa(p+e.xyy).x+e.yyx*mapa(p+e.yyx).x+e.yxy*mapa(p+e.yxy).x+e.xxx*mapa(p+e.xxx).x);}
float sombra(vec3 o,vec3 d,float k){float r=1.,s=.02;for(int i=0;i<34;i++){float h=mapa(o+d*s).x;r=min(r,k*h/s);s+=clamp(h,.012,.22);if(r<.004||s>5.)break;}r=clamp(r,0.,1.);return r*r*(3.-2.*r);}
float oclus(vec3 p,vec3 n){float a=0.,k=1.;for(int i=1;i<6;i++){float h=.035*float(i*i)*.6+.01;a+=(h-mapa(p+n*h).x)*k;k*=.72;}return clamp(1.-1.9*a,0.,1.);}
float ggx(vec3 n,vec3 v,vec3 l,float r){vec3 h=normalize(v+l);float a=r*r,d=max(dot(n,h),0.);d=d*d*(a*a-1.)+1.;float f=.04+.96*pow(1.-max(dot(v,h),0.),5.);return a*a/(PI*d*d)*f*.25/max(.12,max(dot(n,v),0.)*.7+.3);}
vec3 estudio(vec3 d){ // caixas de luz que aparecem no reflexo
  vec3 c=fundo(d)*.55; c+=vec3(1.,.96,.9)*3.2*ss(.80,.93,dot(d,normalize(vec3(-.6,.75,.55)))); c+=vec3(.7,.85,1.)*1.6*ss(.86,.94,dot(d,normalize(vec3(.95,.15,.2)))); return c;}
void main(){
  vec2 uv=(gl_FragCoord.xy+J.xy-.5-.5*R)/R.x; Cam c=camera(); vec3 f=normalize(c.para-c.de),r=normalize(cross(f,vec3(0,1,0))),u=cross(r,f);
  vec3 d=normalize(f*c.zoom+r*uv.x+u*uv.y),pf=c.de+d*(c.foco/dot(d,f)); float a=J.z*2.*PI,q=sqrt(J.w)*c.abre; vec3 o=c.de+(r*cos(a)+u*sin(a))*q; d=normalize(pf-o);
  float s=.02,m=-1.;vec2 h; for(int i=0;i<150;i++){h=mapa(o+d*s);if(h.x<.0006*s){m=h.y;break;}s+=h.x*.92;if(s>14.)break;}
  vec3 col=fundo(d);
  if(m>=0.){ vec3 p=o+d*s,n=normal(p),v=-d,k=normalize(vec3(-.6,.85,.6)); Mat M=material(m,p);
    float oc=oclus(p,n),nl=max(dot(n,k),0.),sm=nl>0.?sombra(p+n*.004,k,11.):0.,fr=pow(1.-max(dot(n,v),0.),5.);
    vec3 fill=normalize(vec3(.8,.25,.7)),rim=normalize(vec3(.55,.5,-.9));
    col=M.cor*(vec3(1.,.95,.88)*2.5*nl*sm+vec3(.62,.75,1.)*.62*max(dot(n,fill)*.5+.5,0.)*oc+.22*oc);
    col+=M.cor*M.trans*(vec3(1.,.95,.9)*pow(max(dot(-n,k)*.5+.5,0.),1.5)*.9+.25)*oc;
    col+=vec3(1.,.96,.9)*2.8*nl*sm*ggx(n,v,k,M.rug)+vec3(.8,.9,1.)*1.7*max(dot(n,rim),0.)*oc*(.15+.85*pow(1.-max(dot(n,v),0.),2.));
    col+=estudio(reflect(d,n))*(.04+.6*fr)*(1.-M.rug)*oc+M.luz;
    col=mix(col,fundo(d),ss(5.,13.,s)); }
  col+=brilho(o,d,s); saida=vec4(min(max(col,0.),vec3(12.)),1.);
}
