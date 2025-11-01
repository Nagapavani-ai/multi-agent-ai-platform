def get_learning_tip(query):
    q = (query or '').lower()
    if 'math' in q:
        return "Study tip: break problems into small steps and practice 20 problems daily."
    if 'exam' in q or 'prepare' in q:
        return "Start with a study plan, active recall, and spaced repetition."
    return f"Education AI (basic) received: '{query}'. Expand with NLP model later."