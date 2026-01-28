import pandas as pd
import numpy as np
#write a pandas to create firstr series object and display only value as
#10 in that particular series , create sersies object 2  as s2 and display only category names1
s1 =pd.Series(10,index=range(0,5))
print(s1)
s2 =pd.Series(['maths','hindi','science','ip','physic'],index=s1)
print(s2)
