import re

def split_into_clauses(text):
    clauses = re.split(r'\.\s+|\n+', text)
    cleaned = [c.strip() for c in clauses if len(c.strip()) > 20]
    return cleaned