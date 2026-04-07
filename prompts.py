def build_prompt(topic, difficulty):
    return f"""
Create ONE {difficulty} multiple-choice question about {topic}.

STRICT FORMAT:

Question: <your question>
A) <option 1>
B) <option 2>
C) <option 3>
D) <option 4>
Answer: <A or B or C or D>

Do NOT add extra symbols.
"""