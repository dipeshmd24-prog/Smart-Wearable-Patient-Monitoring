"""Linear-static FEA (quadratic tetrahedra, scikit-fem) on the STEP shells. Units N, mm, MPa."""
import os, json, numpy as np, gmsh, skfem, pyamg, cadquery as cq, sys
from scipy.sparse.linalg import cg
from skfem import *
from skfem.models.elasticity import linear_elasticity, lame_parameters
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE+"/../cad")
import model
E,NU,YIELD=2200.0,0.35,40.0   # generic ABS

def mesh(solid,h):
    cq.exporters.export(solid,"/tmp/p.step")
    gmsh.initialize(); gmsh.option.setNumber("General.Verbosity",1)
    gmsh.model.occ.importShapes("/tmp/p.step"); gmsh.model.occ.synchronize()
    gmsh.option.setNumber("Mesh.MeshSizeMax",h); gmsh.option.setNumber("Mesh.MeshSizeMin",h/3)
    gmsh.option.setNumber("Mesh.MeshSizeFromCurvature",12)
    gmsh.model.mesh.generate(3); gmsh.model.mesh.optimize("Netgen")
    tags,xyz,_=gmsh.model.mesh.getNodes(); xyz=xyz.reshape(-1,3)
    _,conn=gmsh.model.mesh.getElementsByType(4); gmsh.finalize()
    idx=np.zeros(int(tags.max())+1,int); idx[tags.astype(int)]=np.arange(len(tags))
    t=idx[conn.astype(int)].reshape(-1,4)
    used,t=np.unique(t,return_inverse=True)
    return MeshTet(xyz[used].T.copy(),t.reshape(-1,4).T.copy())

def solve_case(solid,h,fix,load,F):
    m=mesh(solid,h); el=ElementVector(ElementTetP2()); b=Basis(m,el,intorder=3)
    K=linear_elasticity(*lame_parameters(E,NU)).assemble(b)
    fl=m.facets_satisfying(load,boundaries_only=True)
    fb=FacetBasis(m,el,facets=fl,intorder=3)
    area=Functional(lambda w:1.0+0*w.x[0]).assemble(FacetBasis(m,ElementTetP1(),facets=fl))
    d=np.array(F)/area
    f=LinearForm(lambda v,w:d[0]*v[0]+d[1]*v[1]+d[2]*v[2]).assemble(fb)
    D=b.get_dofs(m.facets_satisfying(fix,boundaries_only=True))
    A,rhs,x,I=condense(K,f,D=D)
    # rigid-body modes for the AMG preconditioner
    X=b.doflocs[:,I]; comp=np.zeros(b.N,int)
    for k,names in enumerate((b.nodal_dofs,b.edge_dofs)):
        for c in range(3): comp[names[c]]=c
    comp=comp[I]; B=np.zeros((len(I),6))
    for c in range(3): B[comp==c,c]=1
    px,py,pz=X
    B[comp==0,3]=-py[comp==0]; B[comp==1,3]=px[comp==1]
    B[comp==1,4]=-pz[comp==1]; B[comp==2,4]=py[comp==2]
    B[comp==2,5]=-px[comp==2]; B[comp==0,5]=pz[comp==0]
    ml=pyamg.smoothed_aggregation_solver(A.tocsr(),B=B)
    sol,info=cg(A,rhs,rtol=1e-8,maxiter=3000,M=ml.aspreconditioner())
    assert info==0
    x[I]=sol; u=x
    ub=b.interpolate(u); g=ub.grad; eps=.5*(g+g.transpose(1,0,2,3))
    lam,mu=lame_parameters(E,NU); tr=eps[0,0]+eps[1,1]+eps[2,2]
    s=2*mu*eps; 
    for i in range(3): s[i,i]+=lam*tr
    p=(s[0,0]+s[1,1]+s[2,2])/3
    vm=np.sqrt(1.5*sum((s[i,j]-(p if i==j else 0))**2 for i in range(3) for j in range(3))).mean(axis=1)
    disp=u[b.nodal_dofs]; mag=np.linalg.norm(disp,axis=0)
    X0=m.p; win=(np.abs(X0[0])<=13.4)&(np.abs(X0[1])<=9.6)&(np.abs(X0[2]-16.5)<.05)
    r=dict(h=h,elements=int(m.nelements),dof=int(b.N),umax=float(mag.max()),
        vm_p99=float(np.percentile(vm,99)),vm_max=float(vm.max()),area=float(area),
        u_over_glass=float((-disp[2][win]).max()) if win.any() else None)
    nodal=np.zeros(m.nvertices); cnt=np.zeros(m.nvertices)
    for k in range(4): np.add.at(nodal,m.t[k],vm); np.add.at(cnt,m.t[k],1)
    return r,m,disp,nodal/cnt

top=lambda x: np.abs(x[2]-18)<1e-3
rim=lambda x: np.abs(x[2]-10)<1e-3
def bore(x):
    out=np.zeros(x.shape[1],bool)
    for X,Y in model.BOSS: out|=(np.hypot(x[0]-X,x[1]-Y)<2.05)&(x[2]<8.9)
    return out
def pin(x):
    return (np.hypot(x[1]-22.5,x[2]-3.25)<.92)&(np.abs(np.abs(x[0])-13)<2.01)&(x[1]>22.3)
CASES={"lid_t1.0":(lambda:model.lid(1.0),rim,top,(0,0,-30)),
       "lid_t1.5":(lambda:model.lid(1.5),rim,top,(0,0,-30)),
       "lug_50N":(model.base_shell,bore,pin,(0,50,0))}
if __name__=="__main__":
    import pyvista as pv
    out={}
    for name,(sf,fx,ld,F) in CASES.items():
        out[name]=[]
        for h in (1.5,1.1,0.85):
            r,m,u,vm=solve_case(sf(),h,fx,ld,F); out[name].append(r); print(name,r,flush=True)
        g=pv.UnstructuredGrid({pv.CellType.TETRA:m.t.T},m.p.T)
        g["von Mises (MPa)"]=vm; g["Displacement (mm)"]=np.linalg.norm(u,axis=0); g["u"]=u.T
        g.save(f"{HERE}/{name}.vtu")
    json.dump(out,open(HERE+"/fea_results.json","w"),indent=1)
