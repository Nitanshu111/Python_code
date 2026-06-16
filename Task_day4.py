# fruit = ["apple", "banana", "mango", "orange", "grapes"]
# print(fruit[0:3])

# fruit.append("pineapple")
# fruit.remove("banana")
# print(fruit)

# ---------2-------
# student = ["Rishu","Priya","Rishu","Sneha"]
# student[0] = "Amit"
# print(student)
# student.pop['Sneha']
# print(student)

# ---------3--------
dic = {
    "Ravi" : 85,
    "Priya" : 90,
    "Rohan" : 65
}

for name,marks in dic.items():              
    if marks > 75:
        print(f"{name} : pass")

    else:
        print(f"{name} : fail")



