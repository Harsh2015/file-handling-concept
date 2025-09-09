print("------Python File Handling Program------")

name = str(input("Enter name of student"))
roll = str(input("Enter name of roll number"))
city = str(input("Enter name of city"))

res = f'{name}, {roll}, {city}'
file= open("students.txt", "a")
file.write(f'{res}\n')
file.close()

file = open("students.txt", "r")
r = file.read()
content = file.readlines()
print(f'File Content \n {r}')
file.close()


