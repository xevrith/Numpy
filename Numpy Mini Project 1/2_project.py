import numpy as np

import numpy as np

marks = np.array([
    [85, 78, 92, 88, 76],
    [67, 75, 80, 72, 69],
    [90, 95, 88, 92, 94],
    [55, 62, 70, 65, 58],
    [78, 82, 85, 80, 77],
    [45, 50, 60, 55, 48],
    [92, 89, 95, 91, 87],
    [72, 68, 75, 80, 74],
    [88, 85, 90, 86, 92],
    [60, 65, 58, 70, 63],
    [81, 79, 84, 88, 82],
    [95, 92, 98, 94, 96],
    [52, 48, 55, 60, 57],
    [76, 80, 73, 78, 82],
    [89, 91, 85, 88, 90],
    [64, 70, 68, 72, 66],
    [83, 87, 80, 85, 89],
    [40, 45, 50, 48, 42],
    [97, 94, 96, 99, 93],
    [70, 74, 78, 72, 76]
])


print(f"Total Marks Obtained by each student : \n{np.sum(marks,axis=1)}")
print(f"Average Marks Obtained by each student : \n{np.mean(marks,axis=1)}")
print(f"Highest marks in the entire data set : \n{np.max(marks)}")
print(f"Lowest marks in the entire data set : \n{np.min(marks)}")
print(f"Average Marks for each subjects : \n{np.mean(marks,axis=0)}")
print()
print(f"students who scored more than 80 marks in their average.: \n{marks[np.mean(marks,axis=1) > 80]}")
print(f"students whose average marks are below 50. : \n{marks[np.mean(marks,axis=1) < 50]}")
print(f"the highest-scoring student based on total marks. :{np.max(np.sum(marks,axis=1))}")
print(f"the lowest-scoring student based on total marks. :{np.min(np.sum(marks,axis=1))}")
print()
avg = np.mean(marks,axis=1)
result = np.where(avg > 90, 'Excellent',np.where((avg > 75) & (avg < 89), 'Good',np.where((avg > 65) & (avg < 74),'Average',np.where((avg > 50) & (avg < 59),'Need Improvement','Poor'))))
print(f"Student with Excellent : {result[result == 'Excellent']}")
print(f"Student with Excellent : {np.count_nonzero(result[result == 'Excellent'])}")
print(f"Student with Good : {np.count_nonzero(result[result == 'Good'])}")
print(f"Student with Average : {np.count_nonzero(result[result == 'Average'])}")
print(f"Student with Need Improvement : {np.count_nonzero(result[result == 'Need Improvement'])}")
print(f"Student with Poor : {np.count_nonzero(result[result == 'Poor'])}")
