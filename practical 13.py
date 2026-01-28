# create dataFrame 3 by 4 column and cahange the order of of column
import pandas as pd
system={'col':[10,20,30,40,50],'col2':[60,70,80,90,100],'col3':[110,120,130,140,150]}
object=pd.DataFrame(system)
print('orginal df')
print(object)
print('After altering ther column')
o=object[['col3','col2','col']]
print(o)
