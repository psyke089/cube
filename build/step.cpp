#include <TopoDS_Face.hxx>
#include <TopoDS_Shell.hxx>
#include <TopoDS_Solid.hxx>
#include <BRepBuilderAPI_MakePolygon.hxx>
#include <BRepBuilderAPI_MakeFace.hxx>
#include <BRepBuilderAPI_MakeSolid.hxx>
#include <BRepBuilderAPI_Sewing.hxx>
#include <BRepAlgoAPI_Common.hxx>
#include <BRepCheck_Analyzer.hxx>
#include <ShapeUpgrade_UnifySameDomain.hxx>
#include <BRepGProp.hxx>
#include <GProp_GProps.hxx>
#include <STEPControl_Writer.hxx>
#include <STEPControl_Reader.hxx>
#include <TopoDS.hxx>
#include <TopExp_Explorer.hxx>
#include <fstream>
#include <iostream>
using namespace std;
double vol(TopoDS_Shape s) {
 GProp_GProps props; BRepGProp::VolumeProperties(s,props); return props.Mass();
}
TopoDS_Shape part(string file,bool flip){
 ifstream f(file); string k; int i=0; gp_Pnt pts[3]; double x,y,z;
 BRepBuilderAPI_Sewing sew(1.e-5);
 while(f>>k)if(k=="vertex"){
  f>>x>>y>>z;
  pts[i++]=gp_Pnt(x,flip?120-y:y,flip?120-z:z);
  if(i==3){
   BRepBuilderAPI_MakePolygon p(pts[0],pts[1],pts[2],true);
   sew.Add(BRepBuilderAPI_MakeFace(p.Wire()).Face()); i=0;
  }
 }
 sew.Perform();
 auto shell=TopoDS::Shell(sew.SewedShape());
 if(!shell.Closed())throw runtime_error("Open shell");
 auto s=BRepBuilderAPI_MakeSolid(shell).Solid();
 ShapeUpgrade_UnifySameDomain uni(s,true,true,false);
 uni.Build();auto a=uni.Shape();
 if(!BRepCheck_Analyzer(a).IsValid())throw runtime_error("Invalid solid");
 cout<<file<<" volume "<<vol(a)<<endl;
 return a;
}
int main(){
 auto a=part("build/A.stl",false), b=part("build/B.stl",true);
 BRepAlgoAPI_Common common(a,b);
 if(!common.IsDone() || abs(vol(common.Shape()))>1.e-4)return 1;
 cout<<"Overlap mm3 "<<vol(common.Shape())<<endl;
 STEPControl_Writer w;
 for(auto s:{a,b})if(w.Transfer(s,STEPControl_ManifoldSolidBrep)!=IFSelect_RetDone)return 2;
 const char* file="Spiegelwuerfel/Spiegelwuerfel.step";
 if(w.Write(file)!=IFSelect_RetDone)return 3;
 STEPControl_Reader r; if(r.ReadFile(file)!=IFSelect_RetDone)return 4;
 r.TransferRoots(); auto both=r.OneShape();
 int n=0;
 for(TopExp_Explorer it(both,TopAbs_SOLID);it.More();it.Next()){
  if(!BRepCheck_Analyzer(it.Current()).IsValid())return 5;
  cout<<"STEP solid "<<++n<<" volume "<<vol(it.Current())<<endl;
 }
 return n!=2||abs(vol(both)-vol(a)-vol(b))>0.01;
}
