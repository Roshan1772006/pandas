# create s1 showing charity
import pandas as pd
SECTION=['A','B','C','D']
CONTRIBUTION=[5600,7800,4500,3500]
s1=pd.Series(data=SECTION,index=CONTRIBUTION)
print(s1)
