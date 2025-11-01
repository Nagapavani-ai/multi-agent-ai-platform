def get_financial_advice(query):
    q = (query or '').lower()
    if 'invest' in q or 'investment' in q:
        return "Consider diversifying across index funds and keeping an emergency fund."
    if 'save' in q or 'saving' in q:
        return "Aim to save at least 10-20% of your monthly income; automate transfers."
    return f"Finance AI (basic) processed: '{query}'. Replace with model for stronger recommendations."