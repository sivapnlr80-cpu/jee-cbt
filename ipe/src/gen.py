import json,sys
sys.path.insert(0,__import__('os').path.dirname(__file__))
from ipe_bank1 import M
from ipe_bank2 import P
from ipe_bank3 import C
CH={'M':["Relations & Functions","Inverse Trigonometric Functions","Matrices","Determinants","Continuity & Differentiability","Application of Derivatives","Integrals","Application of Integrals","Differential Equations","Vector Algebra","Three Dimensional Geometry","Linear Programming","Probability"],
'P':["Electric Charges & Fields","Electrostatic Potential & Capacitance","Current Electricity","Moving Charges & Magnetism","Magnetism & Matter","Electromagnetic Induction","Alternating Current","Electromagnetic Waves","Ray Optics","Wave Optics","Dual Nature of Radiation & Matter","Atoms","Nuclei","Semiconductor Electronics"],
'C':["Solutions","Electrochemistry","Chemical Kinetics","d- and f-Block Elements","Coordination Compounds","Haloalkanes & Haloarenes","Alcohols, Phenols & Ethers","Aldehydes, Ketones & Carboxylic Acids","Amines","Biomolecules"]}
BP={'M':{'name':'Mathematics','total':100,'time':180,'secs':[[1,12,12],[2,10,10],[4,10,7],[8,8,5]]},
    'P':{'name':'Physics','total':85,'time':180,'secs':[[1,9,9],[2,14,14],[4,10,8],[8,4,2]]},
    'C':{'name':'Chemistry','total':85,'time':180,'secs':[[1,9,9],[2,14,14],[4,10,8],[8,4,2]]}}
Q=[]
for L in (M,P,C):
  n={}
  for q in L:
    k=q['s']; n[k]=n.get(k,0)+1; q['k']='%s%02d'%(k,n[k]); Q.append(q)
# check model paper counts
for s,b in BP.items():
  for m,g,a in b['secs']:
    c=len([q for q in Q if q['s']==s and q['m']==m and not q.get('x')])
    assert c==g,(s,m,c,g)
open(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','ipe-data.js'),'w').write('window.IPE='+json.dumps({'ch':CH,'bp':BP,'q':Q},ensure_ascii=False)+';\n')
print(len(Q), {s:len([q for q in Q if q['s']==s]) for s in 'MPC'}, {s:len([q for q in Q if q['s']==s and q['m']==8]) for s in 'MPC'})
