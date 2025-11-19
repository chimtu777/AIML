from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn import datasets
from sklearn.metrics import classification_report, confusion_matrix
import pandas as pd

iris = datasets.load_iris()

X = pd.DataFrame(iris.data, columns=['Sepal_Length','Sepal_Width','Petal_Length','Petal_Width'])
y = pd.DataFrame(iris.target, columns=['Targets'])

x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.1)

classifier = KNeighborsClassifier(n_neighbors=3)
classifier.fit(x_train, y_train.values.ravel())

y_pred = classifier.predict(x_test)

print("Accuracy:", classifier.score(x_test, y_test))
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))
