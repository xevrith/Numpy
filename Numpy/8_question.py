import numpy as np

random_array = np.random.rand(2,3)
print(random_array)

random_array2 = np.random.randn(8)
print(random_array2)

random_array3   = np.random.randint(3,9,size=(3,2))
print(random_array3)

random_array4 = np.random.random((2,2))
print(random_array4)

random_array5   = np.random.choice([10,20,30,40,50,60,70],size=3)
print(random_array5)

random_array6 = np.array([1,2,3,4,5,6,7,8,9])
np.random.shuffle(random_array6)
print(random_array6)
