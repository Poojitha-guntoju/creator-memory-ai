from evaluator import evaluate_memory
from database import save_memory

def process_memory(user_input, assistant_response):

    memory_data = evaluate_memory(
        user_input,
        assistant_response
    )

    score = memory_data["importance"]

    if score >= 8:

        print(
            f"\n[KEEP] Memory Saved "
            f"(Score: {score})"
        )

        save_memory(memory_data)

    elif score >= 5:

        print(
            f"\n[COMPRESS] Memory "
            f"(Score: {score})"
        )

        memory_data["memory"] = (
            memory_data["memory"][:100]
        )

        save_memory(memory_data)

    else:

        print(
            f"\n[DELETE] Low Value Memory "
            f"(Score: {score})"
        )