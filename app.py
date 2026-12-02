from evaluator import answer_query
from memory import process_memory

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    response = answer_query(user_input)

    print(f"\nAssistant: {response}")

    process_memory(user_input, response)
