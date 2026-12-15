"""15 exemples pédagogiques déterministes. Aucune connexion externe."""
import numpy as np
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

def demo(i, value, condition):
    if not condition or not np.isfinite(value):
        raise AssertionError(i)
    print(f"{i:02}  {value:.6f}")

# 1. VECM de rang 1, sans retard supplémentaire et sans innovation
x = np.array([102.,100.])
beta = np.array([1.,-1.])
dx = np.array([-.2,.1]) * (beta @ x)
demo(1, beta @ (x+dx), np.isclose(beta @ (x+dx),1.4))

# 2. Un facteur AR(1) et deux charges connues
factor = .8 * .5
pred = np.array([1.,-.5])*factor
demo(2,pred[1],np.allclose(pred,[.4,-.2]))

# 3. Correction conditionnelle sur une grille synthétique de deux états.
# Q conserve le prix médian, R donne les probabilités des sauts +tick et -tick.
# Après un saut, état réinitialisé symétriquement (correction future moyenne nulle).
Q = np.array([[.4,.1],[.1,.4]])
R = np.array([[.4,.1],[.1,.4]])
g = np.linalg.solve(np.eye(2)-Q,R @ np.array([.01,-.01]))
demo(3,.5+g[0],np.allclose((Q+R).sum(1),1) and np.allclose(g,Q@g+R@[.01,-.01]) and g[0]>0)

# 4. Demi-vie pour une vitesse par jour
k = .25
h = np.log(2)/k
demo(4,h,np.isclose(np.exp(-k*h),.5))

# 5. Volatilité à une période, rendement centré
v = .94*.01**2+.06*.03**2
demo(5,np.sqrt(v),.01<np.sqrt(v)<.03)

# 6, 7, 9. Classification binaire avec séparation chronologique
rng = np.random.default_rng(42)
X = rng.normal(size=(500,3))
y = (X[:,0]-.5*X[:,1]+rng.normal(size=500)>0).astype(int)
def classify(i,clf):
    clf.fit(X[:350],y[:350])
    p = clf.predict(X[350:])
    demo(i,(p==y[350:]).mean(),p.shape==(150,) and set(p)=={0,1})
classify(6,RandomForestClassifier(n_estimators=60,min_samples_leaf=8,random_state=42))
classify(7,GradientBoostingClassifier(n_estimators=30,max_depth=2,random_state=42))

# 8. Allocation de variance minimale, deux actifs non corrélés
S = np.diag([.04,.09])
w = np.linalg.solve(S,np.ones(2))
w /= w.sum()
demo(8,w[0],np.isclose(w.sum(),1) and w@S@w < .04)
classify(9,make_pipeline(StandardScaler(),SVC(kernel='rbf')))

# 10. Un pas de DCC avec marges GARCH(1,1)
prev = np.array([.0001,.0004])
e = np.array([.012,-.018])
z = e/np.sqrt(prev)
var = .000001+.08*e**2+.90*prev
A = .03*np.eye(2)+.05*np.outer(z,z)+.92*np.eye(2)
corr = A/np.sqrt(np.outer(A.diagonal(),A.diagonal()))
cov = corr*np.sqrt(np.outer(var,var))
demo(10,corr[0,1],np.all(np.linalg.eigvalsh(cov)>0) and np.allclose(cov.diagonal(),var))

# 11. Kalman scalaire, marche aléatoire
prior_var = .02+.01
gain = prior_var/(prior_var+.06)
estimate = .5+gain*(.56-.5)
demo(11,estimate,np.isclose(estimate,.52))

# 12. Impact relatif
impact = lambda q: .8*.02*np.sqrt(q/100000)
demo(12,impact(1000),np.isclose(impact(4000),2*impact(1000)))

# 13. Une vue absolue sur le premier actif
pi = 2*S@np.array([.5,.5])
T = .05*S
P = np.array([[1.,0.]])
post = pi+T@P.T@np.linalg.solve(P@T@P.T+np.array([[.002]]),np.array([.06])-P@pi)
demo(13,post[0],np.allclose(post,[.05,.09]))

# 14. Filtrage HMM à deux états, vraisemblances données
p = np.array([.8,.2])@np.array([[.9,.1],[.2,.8]])
p *= [.1,.7]
p /= p.sum()
demo(14,p[1],np.isclose(p.sum(),1) and p[1]>.5)

# 15. Inventaire optimal discret, impact temporaire linéaire et risque quadratique
n = 8
def schedule(risk):
    B = np.diag(np.full(n-1,2.+risk))-np.eye(n-1,k=1)-np.eye(n-1,k=-1)
    return np.r_[1.,np.linalg.solve(B,np.eye(n-1)[0]),0.]
path = schedule(.1)
demo(15,1-path[1],np.all(np.diff(path)<0) and np.allclose(schedule(0),np.linspace(1,0,n+1)) and 1-path[1]>1/n)
