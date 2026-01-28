import pandas as pd
import numpy as np
#program to create datframe to store weight,age and name3 of three people .print th edataframe and transpose it
s=pd.DataFrame({'Weight':[58,80,79,45],'age':[15,45,20,13],'Name':['ROSHAN','OMKAR','PAWAN','VINAY']})
print('original Dataframe')
print(s)
print('transpose')
print(s.T)
