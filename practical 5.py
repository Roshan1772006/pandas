import pandas as pd
import numpy as np
data={'Name':['pratika','arya','aditi','Aman','Aman'],'sales':[5000,8000,100000,7000,7000]}
sales=pd.DataFrame(data)
duplicated=sales[sales.duplicated(keep=False)]
print("duplicated Row:\n"+str(duplicated))
print(sales)
print()
