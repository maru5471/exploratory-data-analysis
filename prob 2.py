from sklearn.datasets import load_iris
iris = load_iris()
X = iris.data  
y = iris.target  
sepal_length =X[:, 0]
sepal_width = X[:, 1]
petal_width = X[:, 3]   
species = y             

sizes = petal_width * 100

scatter = plt.scatter(sepal_length, sepal_width, 
                     c=species, s=sizes, 
                     alpha=0.7, cmap='viridis', 
                     edgecolors='black', linewidth=0.5)
plt.show()