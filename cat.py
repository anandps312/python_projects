import numpy as np

students = [1,2,3,4,5,6,7,8,9,10]
avg = np.mean(students)
max= np.max(students)
print(f"Average is : {avg:.2f} and Max is : {max}")

def rt(ls):
    sum = 0
    for i in students:
        sum += i
    #print(f"Running total is : {sum:.2f}", end=' ' )
    return sum

total = rt(students)

new = []
for i in students:
    new.append(i/total)
print([f"{x*100:.2f}%" for x in new if x == np.max(new) ])

