# Independent review check: run after generating the original outputs.
import pandas as pd, numpy as np, scipy.stats as st, json, sqlite3, hashlib
from pathlib import Path
r=Path(__file__).resolve().parents[1]
orig=r/'outputs'
d=pd.read_csv(r/'outputs/clean_housing_data.csv')
with sqlite3.connect(r/'outputs/housing_research.db') as conn:
    sql=pd.read_sql_query("SELECT * FROM housing",conn)
pd.testing.assert_frame_equal(d,sql)
assert not d.duplicated(['local_authority_code','year']).any()
assert d.annual_earnings.isna().equals(d.affordability_ratio.isna())
def regression(df,x,y,area=False,year=False):
    n=len(df); controls=[np.ones(n)]
    if area:
        controls.extend(pd.get_dummies(df.local_authority_code,drop_first=True,dtype=float).to_numpy().T)
    if year:
        controls.extend(pd.get_dummies(df.year,drop_first=True,dtype=float).to_numpy().T)
    C=np.column_stack(controls)
    a=df[x].to_numpy(); b=df[y].to_numpy()
    residuals=np.column_stack([a,b])-C@np.linalg.lstsq(C,np.column_stack([a,b]),rcond=None)[0]
    xres,yres=residuals.T
    coef=xres@yres/(xres@xres)
    err=yres-coef*xres
    cl=pd.Series(xres*err).groupby(df.local_authority_code.reset_index(drop=True)).sum()
    G=len(cl); k=C.shape[1]+1
    se=np.sqrt((cl@cl)/(xres@xres)**2*(G/(G-1))*((n-1)/(n-k)))
    p=2*st.norm.sf(abs(coef/se))
    low,high=coef+np.array([-1,1])*st.norm.ppf(.975)*se
    r2=1-(err@err)/np.sum((b-b.mean())**2)
    return [n,coef,p,low,high,se,r2]
q=d.query('year>=2003').dropna(subset=['house_price','annual_earnings']).copy()
q['log_price']=np.log(q.house_price); q['log_earnings']=np.log(q.annual_earnings)
z=q.sort_values(['local_authority_code','year']).copy(); g=z.groupby('local_authority_code');z['price_growth']=g.log_price.diff();z['earnings_growth']=g.log_earnings.diff();z=z[g.year.diff()==1].copy()
regs=[regression(q,'log_earnings','log_price'),regression(q,'log_earnings','log_price',True,True),regression(q[q.year<2025],'log_earnings','log_price',True,True),regression(z,'earnings_growth','price_growth',False,True)]
reg=pd.DataFrame(regs,columns=['observations','coefficient','p_value','ci_lower','ci_upper','standard_error','r2'])
reg.insert(0,'model',pd.read_csv(orig/'econometric_results.csv').model)
pd.testing.assert_frame_equal(reg.iloc[:,:6],pd.read_csv(orig/'econometric_results.csv'),check_exact=False,rtol=1e-7,atol=1e-10)
print(reg.to_string(index=False))
print('Verified: original coefficients, p-values and confidence intervals match; CSV and SQLite records agree.')
