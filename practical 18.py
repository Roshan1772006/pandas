import matplotlib.pyplot as plt
import numpy as np
s=["1","2","3","4"]
percentage_Science=[56,89,78,98]
percentage_humality=[55,88,68,99]
percentage_commerce=[75,85,95,85]
x=np.arange(len(s))
plt.bar(x,percentage_Science,label='science',width=0.25,color='b')
plt.bar(x+0.25,percentage_humality,label='humanity',width=0.50,color='y')
plt.bar(x+0.50,percentage_commerce,label='commerce',width=0.75,color='c')
plt.legend()
plt.show()
