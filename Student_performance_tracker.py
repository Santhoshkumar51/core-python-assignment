def avg_marks(m1,m2,m3):
    return (m1+m2+m3)/3
number_of_students = int(input("Enter the number of students: "))
students={}
maxmarks=0
for i in range(number_of_students):
    name = input(f"Enter the name of student {i+1}: ")
    math=int(input(f"Enter the math score of {name}: "))
    science=int(input(f"Enter the science score of {name}: "))
    english=int(input(f"Enter the english score of {name}: "))
    average=(math+science+english)/3
    students[name] = avg_marks(math,science,english)
    maxmarks=max(maxmarks,average)
print("Average Marks:", students)
top_performers=[name for name , avg in students.items() if avg==maxmarks]
print('topper performers are:',top_performers)