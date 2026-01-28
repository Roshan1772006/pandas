#create a another dataFrame from df and it
#must not contain population and the  row value dehupau
import pandas as pd
df=pd.DataFrame({'Population':[123127,756423,741236],
                 'Hostipal':[20,40,10],'School':[35,67,48]},index=['Mumbai','Dholakpur','delhi'])
print(df)
df1=pd.DataFrame(df)
print(df1)
del(df1['Population'])
print(df1)
df1=df1.drop(['Mumbai'])
print(df1)
