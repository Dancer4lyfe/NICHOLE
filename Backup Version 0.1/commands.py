import datetime
import os
from memory import load_memory, save_memory

def execute(command):

    original_command = command
    command = command.lower()

    if command == "hello":
        return "Hello Billy."

    elif command == "time":
        current = datetime.datetime.now()
        return current.strftime("%I:%M %p")

    elif command == "open notepad":
        os.system("start notepad")
        return "Opening Notepad."

    elif command == "open calculator":
        os.system("start calc")
        return "Opening Calculator."

    elif command == "memory":
        return str(load_memory())

    elif command == "save test":

        memory = load_memory()

        memory["test"] = "This was saved by Cynthia"

        save_memory(memory)

        return "Test memory saved."

    elif command.startswith("remember my "):

        memory = load_memory()

        fact = original_command[12:]

        parts = fact.split(" is ", 1)

        if len(parts) == 2:

            key = parts[0]
            value = parts[1]

            memory[key] = value

            save_memory(memory)

            return f"I will remember that your {key} is {value}."

        return "Please use: remember my ____ is ____"

    elif command.startswith("what is my "):

        memory = load_memory()

        key = command.replace("what is my ", "")

        if key in memory:
            return f"Your {key} is {memory[key]}."

        return f"I don't know your {key}."


    else:
        return "I don't understand that command yet."