#include <bits/stdc++.h>
using namespace std;
struct V{
 double x,y,z;
 double &operator[](int i){return (&x)[i];}
 V operator+(V v)const{return {x+v.x,y+v.y,z+v.z};}
 V operator-(V v)const{return {x-v.x,y-v.y,z-v.z};}
 V operator*(double k)const{return {x*k,y*k,z*k};}
 V cross(V v)const{return {y*v.z-z*v.y,z*v.x-x*v.z,x*v.y-y*v.x};}
 double dot(V v)const{return x*v.x+y*v.y+z*v.z;}
 V unit()const{return *this*(1/sqrt(dot(*this)));}
};
struct Tri {V a,u,v,n,c;int id;};
vector<Tri> ts;
struct Box{
 V lo{1e8,1e8,1e8},hi{-1e8,-1e8,-1e8};int l,r,mid=-1;
 void add(V p){for(int i=0;i<3;i++){lo[i]=min(lo[i],p[i]-1e-7);hi[i]=max(hi[i],p[i]+1e-7);}}
} box[6000];
int countb=0;
int make(int l,int r){
 int b=countb++;Box &q=box[b];q.l=l;q.r=r;
 for(int i=l;i<r;i++){auto&t=ts[i];q.add(t.a);q.add(t.a+t.u);q.add(t.a+t.v);}
 if(r-l>5){
 V size=q.hi-q.lo;int k=size.x>size.y?0:1;if(size.z>size[k])k=2;
 int m=(l+r)/2;
 nth_element(ts.begin()+l,ts.begin()+m,ts.begin()+r,[&](Tri&a,Tri&b){return a.c[k]<b.c[k];});
 make(l,m);q.mid=make(m,r);}
 return b;
}
struct Ray{
 V p,d,inv;double t;int hit=-1;
 Ray(V p,V d,double t):p(p),d(d),inv{1/d.x,1/d.y,1/d.z},t(t){}
 void test(int b){
  auto&q=box[b];double a=0,z=t;
  for(int j=0;j<3;j++){double x=(q.lo[j]-p[j])*inv[j],y=(q.hi[j]-p[j])*inv[j];a=max(a,min(x,y));z=min(z,max(x,y));if(a>z)return;}
  if(q.mid!=-1){test(b+1);test(q.mid);return;}
  for(int i=q.l;i<q.r;i++){
   auto& f=ts[i]; V h=d.cross(f.v); double det=f.u.dot(h);if(abs(det)<1e-12)continue;
   V rel=p-f.a; double u=rel.dot(h)/det;if(u<0||u>1)continue;
   V k=rel.cross(f.u);double v=d.dot(k)/det;if(v<0||u+v>1)continue;
   double w=f.v.dot(k)/det;if(w>1.e-5&&w<t){hit=i;t=w;}
  }
 }
};
thread_local unsigned rng=1234;
double rnd(){rng^=rng<<13;rng^=rng>>17;rng^=rng<<5;return rng*(1./4294967296.);}
V sph(){double z=2*rnd()-1,theta=6.283185307*rnd(),r=sqrt(1-z*z);return {r*cos(theta),r*sin(theta),z};}
int main(int argc,char**argv){
 bool open=atoi(argv[1]);int w=atoi(argv[2]),h=atoi(argv[3]),samples=atoi(argv[4]);
 V eye=(open?V{.50,-.90,.86}:V{.75,-1,.59}).unit(),rt=V{-eye.y,eye.x,0}.unit(),up=eye.cross(rt);
 for(int j=0;j<2;j++){
  ifstream f(j?"build/B.stl":"build/A.stl");string k;V a[3];int i=0;
  while(f>>k)if(k=="vertex"){V p;f>>p.x>>p.y>>p.z;
   if(!open&&j)p={p.x,120-p.y,120-p.z};
   p=p-V{60,60,open?40.:60.};if(open)p=p+rt*(j?92:-92);
   a[i++]=p;
   if(i==3){V u=a[1]-a[0],v=a[2]-a[0];ts.push_back({a[0],u,v,u.cross(v).unit(),(a[0]+a[1]+a[2])*(1./3),j});i=0;}
  }
 }
 make(0,ts.size());
 vector<unsigned char> img(w*h*3);
 double scale=(open?400.:228.)/w;
 V light=V{-.55,-.58,1.3}.unit();
 #pragma omp parallel for schedule(dynamic)
 for(int y=0;y<h;y++){
 rng=13546+y;
 for(int x=0;x<w;x++){
  V color{};
  for(int sample=0;sample<samples;sample++){
   V origin=rt*((x+rnd()-w*.5)*scale)+up*((h*.48-y-rnd())*scale)+eye*500.;
   Ray ray(origin,eye*(-1),1000);ray.test(0);
   bool floor=ray.hit<0;
   V n=floor?V{0,0,1}:ts[ray.hit].n;
   V p=origin-eye*(floor?(origin.z+(open?40:60))/eye.z:ray.t)+n*.0001;
   V sun=(light+sph()*.43).unit();
   Ray shadow(p,sun,270);shadow.test(0);
   Ray ambient(p,(n+sph()).unit(),60);ambient.test(0);
   double occ=ambient.hit==-1?0:pow(1-ambient.t/60,1.7);
   V albedo=floor?V{.89,.91,.92}:ts[ray.hit].id==0?V{.042,.305,.34}:V{.94,.668,.394};
   double lit=floor?(1.-.145*(shadow.hit>=0)-.46*occ):(.50+.20*n.z)*(1-.68*occ)+.54*max(0.,n.dot(sun))*(shadow.hit<0);
   double spec=floor?0:pow(1.-max(0.,n.dot(eye)),4)*.06*(1.-occ);
   color=color+albedo*lit+V{spec,spec,spec};
  }
  for(int k=0;k<3;k++)img[(y*w+x)*3+k]=min(255.,255*pow(color[k]/samples,1./2.2)+.5);
 }}
 cout.write((char*)img.data(),img.size());
}
