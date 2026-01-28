#sort of data
import pandas as pd
df=pd.Series(data=[300,560,485,7875],index=['A','B','C','D'])
print(df)
print(df.sort_index(ascending=False))
