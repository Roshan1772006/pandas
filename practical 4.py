import pandas as pd
import numpy as np
s={'class':['i','iv','vii','viii'],'passing percentage':[85.2,75.5,94.5,69.5]}
data={'physic':89,'maths':98,'English':99,'chemistry':84,'IP':100}
df=pd.DataFrame(data,index=[1])
print(df)
df.labels='student'
df.colunms='king'
print(df.ndim)
print(df.shape)
print(df.columns)
print(df.size)
