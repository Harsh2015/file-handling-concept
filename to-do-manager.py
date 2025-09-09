print("------ Simple To-Do Manager ------")

user = str(input('Enter a new task --> '))

file = open("manager.txt", "x")
# x - creating new file and writing new task # 
file.write(user)
print(file)
file.close()

# append operation #
file = open("manager.txt", "a")
file.write(f'{user}\n')
file.close()

 # read operation #
file = open('manager.txt',"r")
r= file.read()
print(f'TO-DO-LIST \n {r}')
file.close()