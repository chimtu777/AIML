import matplotlib.pyplot as plt
from sklearn import datasets
from sklearn.cluster import KMeans
import pandas as pd
import numpy as np

iris = datasets.load_iris()

X = pd.DataFrame(iris.data, columns=['Sepal_Length','Sepal_Width','Petal_Length','Petal_Width'])
y = pd.DataFrame(iris.target, columns=['target'])

colormap = np.array(['red','lime','black'])

model = KMeans(n_clusters=3)
model.fit(X)

plt.scatter(X.Petal_Length, X.Petal_Width, c=colormap[y.target])
plt.title("Real Classification")
plt.show()

plt.scatter(X.Petal_Length, X.Petal_Width, c=colormap[model.labels_])
plt.title("K-Means Classification")
plt.show()