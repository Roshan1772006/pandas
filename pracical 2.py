import pandas as pd
import numpy as np
data={'name':['vinay','roshan','cyan','willamson'],'per':[]}
s1=pd.Series(np.array([70.6,80.3,45.4,65.58,78.3]))
res=s1.quantile(q=0.75)
print("the student above 75% are")
print(res)
print(s1[s1>75])
