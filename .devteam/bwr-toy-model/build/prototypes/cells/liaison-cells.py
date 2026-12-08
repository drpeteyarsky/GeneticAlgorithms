import numpy as np, sys
from toybwr import ToyBWR
import toybwr, os
L='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
for f in ['bwr_toy_data.json','bwr_toy_data_560.json','bwr_toy_data_764.json']:
    m=ToyBWR(os.path.join(os.path.dirname(toybwr.__file__),'data',f))
    n=m.nodes; R=n.max()+1
    old=m.cell
    # proposed: blade at core centre -> blocks offset by one
    bl=np.stack([(n[:,0]+1)//2,(n[:,1]+1)//2],1)
    keys,new=np.unique(bl[:,0]*1000+bl[:,1],return_inverse=True)
    q=np.bincount(new)
    mult=np.array([ (4 if (k//1000==0 and k%1000==0) else 2 if (k//1000==0 or k%1000==0) else 1) for k in keys])
    full=q*mult
    bladed=full==4
    print(f, 'quarter nodes',m.n_pos,'old cells',m.n_cells,'old partial',int((m.cell_size<4).sum()),
          '| new cells',len(keys),'with blade',int(bladed.sum()),'without',int((~bladed).sum()),
          'unrodded nodes',int((~bladed[new]).sum()))
    if f=='bwr_toy_data.json':
        for lab,c,b in (('CURRENT',old,np.ones(m.n_cells,bool)),('PROPOSED',new,bladed)):
            g=np.full((R,R),' .',dtype=object)
            for (r,cc),ce in zip(n,c): g[r,cc]=' '+(L[ce] if b[ce] else '-')
            print(lab); [print(''.join(x)) for x in g]
