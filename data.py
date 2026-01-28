import seaborn as sns
import pandas as pd

from matplotlib import pyplot as plt
iris=pd.read_csv(r"C:\Users\srira\Downloads\AI_DATASET_SAMPLE.csv")
print(iris)
sns.scatterplot(x='shipping_charges', y='payment_value', data = iris)
plt.show()
