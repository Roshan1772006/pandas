import pandas as pd
import numpy as np
d={'item category':['ac','Washing powder','computer','mobile'],'item Name':['LG','samsung','Dell','Iphone'],'expenditure':[100000,120000,150000,130000]}
Quarterly_sale=pd.DataFrame(d)
print(Quarterly_sale)
qs=Quarterly_sale.groupby('item category')
print('result alter Filtering DataFrame')
print(qs['expenditure'].sum())
