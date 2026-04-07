def update_difficulty(current, is_correct):
    if is_correct:
        if current == "easy":
            return "medium"
        elif current == "medium":
            return "hard"
    else:
        if current == "hard":
            return "medium"
        elif current == "medium":
            return "easy"
    return current