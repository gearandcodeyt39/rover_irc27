"""Closed-loop check of the differential linkage (bar pin -> M8 rod -> rocker pin).
Usage: python3 diff_linkage_check.py [theta_rad ...]
Reports, for the symmetric rocker motion (left=+t, right=-t), the bar angle and the worst
rod-end ball misalignment needed, with the whole 12 mm eye staying on both 8 mm pins.
Geometry numbers are read off the STL meshes (rod 130 mm eye-to-eye, bar pin radius 243.5 mm,
bar pin z 92..123.5 mm, rocker pin 104.6..125 mm along its axis).
"""
import numpy as np
from scipy.optimize import minimize
LR=0.130; L=0.2435; PIV=np.array([-0.109875,-0.000063]); HALF=0.006
BZ0,BZ1=0.092,0.1235            # bar pin z range (base_link)
RS0,RS1=0.1046,0.125            # rocker pin range along its own axis (rocker frame)
RP={'L':(0.020125,0.243437,0.0),'R':(0.020125,-0.239563,-0.004)}
def pin_axis(th): return np.array([np.sin(th),0,np.cos(th)])
def Apt(side,th,s):
    px,py,yo=RP[side]; return np.array([px,py+yo,0])+s*pin_axis(th)
def Bpt(side,phi,zb):
    sg=1 if side=='L' else -1
    return np.array([PIV[0]-sg*L*np.sin(phi),PIV[1]+sg*L*np.cos(phi),zb])
def solve(thL,thR,amax,margin,tol=0.0):
    """find phi,sL,sR,zL,zR s.t. rod lengths=LR(+-tol), eyes on pins (centre ±margin inside), misalign<=amax. minimise max misalign"""
    def unpack(x): return x
    def f(x):
        phi,sL,sR,zL,zR,t=x
        return t
    def cons(x):
        phi,sL,sR,zL,zR,t=x
        out=[]
        for side,th,s,z in (('L',thL,sL,zL),('R',thR,sR,zR)):
            A=Apt(side,th,s); B=Bpt(side,phi,z); d=B-A; n=np.linalg.norm(d); u=d/n
            aR=np.arcsin(abs(u@pin_axis(th))); aB=np.arcsin(abs(u[2]))
            out+= [tol-abs(n-LR), t-aR, t-aB]   # tol-|len err|>=0
        return np.array(out)
    x0=[-0.456*thL+0.0,0.111,0.111,0.1078,0.1078,0.1]
    bnds=[(-0.4,0.4),(RS0+margin,RS1-margin),(RS0+margin,RS1-margin),(BZ0+margin,BZ1-margin),(BZ0+margin,BZ1-margin),(0,1)]
    best=None
    for phi0 in np.linspace(-0.3,0.3,7):
        x0[0]=phi0
        r=minimize(f,x0,bounds=bnds,constraints=[{'type':'ineq','fun':cons}],method='SLSQP',options={'maxiter':300,'ftol':1e-12})
        if cons(r.x).min()>-1e-7 and (best is None or r.fun<best.fun): best=r
    return best

if __name__ == '__main__':
    import sys
    ths = [float(a) for a in sys.argv[1:]] or [-0.35,-0.30,-0.2,-0.1,0.1,0.2,0.30,0.35,0.5]
    for th in ths:
        r = solve(th, -th, 1, HALF, tol=0.0002)
        if r is None: print('theta %+.2f rad: NO closed solution with eyes fully on pins'%th); continue
        phi,sL,sR,zL,zR,t = r.x
        print('theta %+.2f rad (%+5.1f deg): bar phi %+.4f rad (ratio %.3f), worst rod-end tilt %.1f deg'%(th,np.degrees(th),phi,phi/th,np.degrees(t)))
