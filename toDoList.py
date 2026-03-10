## creating a list

tasks = []

while True:
    print("Enter a feature \n"
          "1. Add task\n"
          "2. Remove task\n"
          "3. Mark a task success.\n"
          "4. Mark a task failure.\n"
          "5. Show list of tasks\n")
    x = int(input())
    if x == 1:
        print("Enter task")
        task = []
        task.append(input())
        print("Enter status")
        task.append(input())
        tasks.append(task)
    elif x == 2:
        print("Enter task to remove")
        task = input()
        for t in tasks:
            if t[0] == task:
                tasks.remove(t)
    elif x == 3:
        print("Enter task to mark success")
        task = input()
        for t in tasks:
            if t[0] == task:
                tasks[tasks.index(t)][1]="success"
    elif x == 4:
        print("Enter task to mark failure")
        task = input()
        for t in tasks:
            if t[0] == task:
                tasks[tasks.index(t)][1]="Failure"
    elif x == 5:
        for t in tasks:
            print(t[0], end=" ")
            print(t[1])
    else:
        break