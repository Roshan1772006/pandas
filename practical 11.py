import pandas as pd
import numpy as np
df=pd.DataFrame({'Population':[123127,756423,741236],
                 'Hostipal':[20,40,10],'School':[35,67,48]},index=['Mumbai','Dholakpur','delhi'])
print(df)
print('after adding new row')
df.loc['nagpur']=[1200,4500,6000]
print(df)
df.loc['kolkata']=[1200,4500,6000]
df.loc['pune']=[1200,4500,6000]
df.School['pune']=50
print(df)
