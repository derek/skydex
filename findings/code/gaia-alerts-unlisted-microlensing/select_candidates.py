"""Which Gaia alerts look like a gravitational lens? Applies the two rules to the fit tables.
Usage: python select_candidates.py fits.csv [zfits.csv]
fits.csv comes from fit.py (Gaia alert light curves), zfits.csv from zfit.py (ZTF light curves).
Times are JD - 2450000."""
import sys,pandas as pd
def strict(F):
    """One lens curve, flat record outside it, points on both sides, no lopsidedness (Gaia alone)."""
    return F[(F.rob_off<1.8)&(F.chi_off<4)&(F.zmax_off<4.5)&(F.chi_on<4)&(F.nbef>=2)&(F.naft>=2)&(F.non>=5)&(F.off_bef>=8)&(F.dflat>60)&(F.te>8)&(F.dskew<9)&(F.dexp>0)&(F.t0>8800)&(F.maxgap<1.6)]
def ztf_ok(Z):
    """Lens curve fits ZTF, and green and red rise by the same amount."""
    d=(Z.amp_g-Z.amp_r).abs();am=Z[['amp_g','amp_r']].max(axis=1)
    return Z[(Z.chi_on<3)&(Z.chi_off<3)&(Z.nbef>=5)&(Z.naft>=3)&(Z.non>=12)&(Z.off_bef+Z.off_aft>=30)&(Z.dflat>150)&(Z.dexp>5)&(Z.run_off<7)&(am>.12)&((d<.25*am+.08)|Z.amp_g.isna()|Z.amp_r.isna())]
def both(F,Z):
    """Looser Gaia rule, for stars where ZTF independently shows the same lens-like peak."""
    r=F[(F.rob_off<2)&(F.chi_off<5)&(F.zmax_off<5)&(F.off_bef+F.off_aft>=8)&(F.dflat>40)&(F.t0>8800)&(F.amp>.12)&(F.DecDeg>-30.5)]
    m=r.merge(ztf_ok(Z)[['name','t0','te']],on='name',suffixes=('','_z'));return m[(m.t0-m.t0_z).abs()<.4*m.te_z+15]
if __name__=='__main__':
    F=pd.read_csv(sys.argv[1]);S=strict(F);print(len(F),'fitted;',len(S),'pass the strict Gaia rule')
    if 'group' in F: print(pd.DataFrame(dict(fitted=F.group.value_counts(),passed=S.group.value_counts())).fillna(0).astype(int))
    if len(sys.argv)>2: print(len(both(F,pd.read_csv(sys.argv[2]))),'pass the two-telescope rule')
