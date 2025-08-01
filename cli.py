#from functions import get_todos, write_todos
from modules import functions
import time

now = time.strftime("%b %d, %Y %H:%M:%S")
print("It is", now)

while True:
    user_action = input("Type add, show, edit, complete or exit: ")
    user_action = user_action.strip()

    if user_action.startswith("add"):
        todo = user_action[4:] #list selecing

        #file = open("todos.txt", "r") #open file to read
        #todos = file.readlines() #it will read the contents of file "todos.txt" and will create list[] that will assign to variable "todos"
        #file.close() #is good to close because sometimes maybe code can make conflict and overite file

        todos = functions.get_todos()

        todos.append(todo + "\n") #it will add (to do) on the end of variable todos []

        #file = open("todos.txt", "w") # here we create a new file overwritte existing file todos.txt
        #file.writelines(todos) # and we we write the list [] with all items
        #file.close()

        functions.write_todos(todos)

    elif user_action.startswith("show"):
        todos = functions.get_todos()

        for index, item in enumerate(todos):
            row = f"{index + 1}.{item}"
            print(row.strip('\n')) #removing \n from list todos
    elif user_action.startswith("edit"):
        try:
            number = int(user_action[5:])
            number = number -1

            todos = functions.get_todos()

            new_todo = input("Enter a new todo: ")
            todos[number] = new_todo + '\n'

            functions.write_todos(todos)
        except ValueError:
            print("Your command is invalid.")

    elif user_action.startswith("complete"):
        try:
            number = int(user_action[9:])

            todos = functions.get_todos()
            index = number - 1
            todo_to_remove = todos[index].strip('\n')
            todos.pop(index) #remove index from the list

            with open('todos.txt', 'w') as file:
                file.writelines(todos)

            message = f"Todo {todo_to_remove} was removed from the list."
            print(message)
        except IndexError:
            print("There is no item with the given ID.")

    elif user_action.startswith("exit"):
        break
    else:
        print("Command not recognised")

print('Bye')