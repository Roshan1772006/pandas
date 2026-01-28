import pandas as pd
import numpy as np
#create a dataframe df showing population ,hostipal and schools in 4 cities and add a city density to the dataframe!!!
df=pd.DataFrame({'Population':[123127,756423,741236],
                 'Hostipal':[20,40,10],'School':[35,67,48]},index=['Mumbai','Dholakpur','delhi'])
print(df)
print('after adding new columns')
df['Density']=[1200,4500,6000]
print(df)
