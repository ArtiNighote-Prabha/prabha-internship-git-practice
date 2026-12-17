tasks = []

task = input("Enter a task: ")
tasks.append(task)

print("Your Tasks:")
print(tasks)

while True:
    task = input("Enter task (or type exit): ")

    if task.lower() == "exit":
        break

    tasks.append(task)

print("Your Tasks:")
for i, task in enumerate(tasks, 1):
    print(i, task)

if tasks:
    number = int(input("Enter task number to delete: "))
    if 1 <= number <= len(tasks):
        tasks.pop(number - 1)

print("Updated Tasks:", tasks)