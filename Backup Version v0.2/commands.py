import datetime
import os
from memory import load_memory, save_memory

def execute(command):

    original_command = command

    command = command.strip()
    command = command.replace("?", "")
    command = command.replace("!", "")
    command = command.replace(".", "")
    command = command.replace(",", "")
    command = command.lower()

    if command == "hello":
        return "Hello Billy."

    elif command == "time":
        current = datetime.datetime.now()
        return current.strftime("%I:%M %p")

    elif command == "help":
        return """
Memory:
- remember my ____ is ____
- what is my ____
- who is my ____
- show memories
- forget my ____

System:
- hello
- time
- version
- open notepad
- open calculator

General:
- thanks
- good job
- who are you
"""

    elif command == "version":
        return "Cynthia v0.2"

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

    elif command.startswith("what is my ") or command.startswith("who is my "):

        memory = load_memory()

        if command.startswith("what is my "):
            key = command.replace("what is my ", "")
        else:
            key = command.replace("who is my ", "")

        if key in memory:
            return f"Your {key} is {memory[key]}."

        return f"I don't know your {key}."

    elif command.startswith("forget my "):

        memory = load_memory()

        key = command.replace("forget my ", "")

        if key in memory:

            del memory[key]

            save_memory(memory)

            return f"I have forgotten your {key}."

        return f"I don't know your {key}."


    elif command == "show memories":

        memory = load_memory()

        response = "I know:\n"

        for key, value in memory.items():
            response += f"- {key}: {value}\n"

        return response


    elif command in ["thanks", "thank you"]:
        return "You're welcome, Billy."

    elif command in ["good job", "good job!", "nice work"]:
        return "Thank you, Billy."

    elif command == "who are you":
        return "I am Cynthia, your personal assistant."


    else:
        return "I don't understand that command yet."