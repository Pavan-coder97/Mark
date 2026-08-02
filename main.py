import assistant
import commands
import memory


data = memory.load_memory()

if "name" not in data:
    name = input("Mark: Hello! What is your name? ")
    data["name"] = name
    memory.save_memory(data)
    print(f"Mark: Nice to meet you, {name}!")
else:
    print(f"Mark: Welcome back, {data['name']}!")

assistant.greet()


while True:
    command = input("\nYou: ").lower().strip()
    commands.execute(command)

   