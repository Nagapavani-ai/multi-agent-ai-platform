def analyze_health(query):
    q = (query or '').lower()
    if 'fever' in q or 'temperature' in q:
        return "Possible fever — stay hydrated, rest and monitor. If high fever persists, consult a doctor."
    if 'headache' in q:
        return "Headache tips: rest, hydration, and avoid screen strain. If severe, seek medical advice."
    return f"Health AI (basic) analyzed: '{query}'. For accurate diagnosis, integrate a model later."