import sys; sys.path.insert(0,'/tmp/personagem')
from lp import *; import anima as A,pickle
from scipy.ndimage import gaussian_filter1d as gf
def suave(cab=.6):
    m=pickle.load(open('mov.pkl','rb')); n=pickle.load(open('neutros.pkl','rb'))[2]
    a=gf(np.array([x['a'] for x in m]),1.2,axis=0); t=gf(np.array([x['t'] for x in m]),1.5,axis=0); s=gf(np.array([x['s'] for x in m]),2); am,tm,sm=a.mean(0),t.mean(0),s.mean()
    out=[dict(a=n['a']+(a[i]-am)*cab/.75,t=n['t']+(t[i]-tm)*.6,s=n['s']*(1+(s[i]/sm-1)*.5),e=x['e'],k=x['k']) for i,x in enumerate(m)]
    # em repouso no começo: cabeça volta à pose do desenho
    return out+[n]
if __name__=='__main__':
    A.mv=Mov(); mov=suave(); A.anima(sys.argv[1],mov,eval(sys.argv[3]) if len(sys.argv)>3 else range(228),228,sys.argv[2])
