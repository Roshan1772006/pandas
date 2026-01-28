import pandas as pd
import numpy as np
df=pd.read_csv(r'C:\Users\APS-21\Desktop\book1.csv')
print(df.to_string())
g={'name':['roshan','aryan','king','soham'],'class':[12,5,4,6],'average mark':[234.5,778.9,675.5,999.7]}
df=pd.DataFrame(g)
df.to_csv(r'C:\\Users\APS-21\Desktop\book1.csv',index=False,header=True)
print(df)
