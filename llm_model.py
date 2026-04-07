from transformers import pipeline

# Load model
generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)

def generate_question(prompt):
    result = generator(prompt, max_length=120, temperature=0.3)
    text = result[0]["generated_text"]

    # Debug print (optional)
    print("RAW OUTPUT:\n", text)

    return format_output(text)


def format_output(text):
    lines = text.split("\n")

    question = ""
    options = []
    answer = ""

    for line in lines:
        line = line.strip()

        if line.lower().startswith("question"):
            question = line.split(":", 1)[-1].strip()

        elif line.startswith(("A)", "B)", "C)", "D)")):
            options.append(line[2:].strip())

        elif line.lower().startswith("answer"):
            answer = line.split(":", 1)[-1].strip()

    # Fallback if model output bad
    if len(options) < 4:
        options = [
            "Option A",
            "Option B",
            "Option C",
            "Option D"
        ]

    if not question:
        question = text

    if not answer:
        answer = options[0]

    return {
        "question": question,
        "options": options,
        "answer": answer
    }