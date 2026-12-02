def grade(score):
    if not isinstance(score, int) or not 0 <= score <= 100:
        raise ValueError("Score must be integer 0-100")
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 50:
        return "C"
    return "F"