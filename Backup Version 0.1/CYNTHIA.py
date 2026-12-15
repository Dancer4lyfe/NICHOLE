from commands import execute

print("CYNTHIA ONLINE")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("CYNTHIA OFFLINE")
        break

    response = execute(user_input)

    print(f"Cynthia: {response}")