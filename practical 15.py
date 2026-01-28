import pandas as pd
df1=pd.DataFrame({'Marks1':[30,40,15,40],'Marks2':[20,45,30,70]})
print(df1)
df2=pd.DataFrame({'Marks1':[10,20,20,50],'Marks2':[15,25,30,30]})
print(df2)
df3=df1+df2
df4=df1-df2
df5=df1*df2
df6=df1/df2
print(df3)
print(df4)
print(df5)
print(df6)
