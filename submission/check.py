"""Symbolic normalizations and independent quadrature checks. Python 3, SymPy, mpmath."""
import sympy as s
from mpmath import mp

def equal(a,b):
    d=s.trigsimp(s.expand(a-b))
    if s.simplify(d)!=0: raise ValueError(d)

def symbolic():
    g,T,y,x,z,t,u=s.symbols("g T y x z t u",positive=True)
    a=s.symbols("a0:8",real=True)
    norm=sum(c*c for c in a)
    drift=y*(s.sin(t)-g)-g*norm**2/2
    dx=2*y*x*(s.sin(t)-g)+g*(T-x**3)
    def gen(f):
        return sum(drift*c*s.diff(f,c)+g*T/16*s.diff(f,c,2) for c in a)
    # Radial generator checked on two powers via all eight Cartesian variables.
    for p in [1,2]:
        f=x**p
        image=s.diff(f,x)*dx+g*T*x/4*s.diff(f,x,2)
        equal(gen(norm**p),image.subs(x,norm))
    log_density=-4*norm**3/(3*T)
    for c in a:
        equal(g*T/16*s.diff(log_density,c),-g*norm**2*c/2)
    B=-x-2*x*s.cos(t)-2*z*s.cos(u)
    C=-z-2*x*s.cos(t)-2*z*s.cos(u)
    h=x*s.sin(t)+z*s.sin(u)
    equal(s.diff(B,t)+s.diff(C,u),2*h)
    equal(s.diff(1+2*s.cos(t),t),-2*s.sin(t))
    equal(s.diff(1/x,x)*dx+g*T*x/4*s.diff(1/x,x,2),
        -g*T/(2*x*x)-2*y*(s.sin(t)-g)/x+g*x)
    dz=dx.xreplace({x:z,t:u})
    equal(dx+dz-2*y*h,g*(2*T-2*y*(x+z)-x**3-z**3))
    # Arbitrary polynomial jets through second order verify the rescaling.
    def full(f):
        return (dx*s.diff(f,x)+g*T*x/4*s.diff(f,x,2)-2*y*h*s.diff(f,y)+
                (y*(1+2*s.cos(t))+B)*s.diff(f,t)+g*y/2*s.diff(f,t,2))
    r=s.Symbol("r",positive=True)
    for i in range(5):
        for j in range(4):
            f=r**i*t**j
            projected=f.subs(r,x*y)/y
            aux=((1+2*s.cos(t))*s.diff(f,t)+g/2*s.diff(f,t,2)+
                (g*T+2*(s.sin(t)-g)*r)*s.diff(f,r)+g*T*r/4*s.diff(f,r,2))
            correction=-g*x**3*s.diff(f,r)+(B*s.diff(f,t)-2*h*(r*s.diff(f,r)-f))/y
            equal(full(projected),(aux+correction).subs(r,x*y))
    print("Lift moments, Gibbs gradient, both divergences, reciprocal drift and 20 rescaling jets passed")
    for left,right in [(g*T*7/8,g*T), (g*T*x/2,g*T*x/4), (2*h,-2*h),
                       (full(1/y),-2*h/y), (s.diff(B,t),-2*x*s.sin(t))]:
        try:equal(left,right)
        except ValueError:continue
        raise ValueError("changed coefficient accepted")
    print("Rejected 5 changes of dimension, normalization or sign")

def circle():
    mp.dps=55
    # Integrate a stationary flux solution by first integrating in the angle.
    for gamma in map(mp.mpf,["0.2","1","2","10","100"]):
        def integral(j):
            def f(d):
                b=mp.sin(d/2)
                return mp.exp(-2*d/gamma)*b**j*mp.besseli(j,8*b/gamma)
            return mp.quad(f,[0,mp.pi,2*mp.pi])
        m=integral(1)/integral(0)
        if not 0<m<1: raise ValueError
        # gamma integral_0^S exp(2(m-gamma)t) dt must exceed 1/2.
        S=1/gamma
        while True:
            delta=2*(m-gamma)
            term=mp.expm1(delta*S)/delta if delta else S
            if gamma*term>mp.mpf("0.5"): break
            S*=2
        print("gamma",mp.nstr(gamma,5),"sine mean",mp.nstr(m,18),
              "S",mp.nstr(S,6),"excess",mp.nstr(gamma*term-mp.mpf(".5"),10))

if __name__=="__main__":
    symbolic()
    circle()
