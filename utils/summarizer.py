import ollama

def summarize_clause(clause):
    try:
        response = ollama.chat(
            model='mistral',
            messages=[{'role': 'user', 'content': f"Explain this legal clause simply:\n{clause[:500]}"}]
        )
        return response['message']['content']
    except Exception as e:

        print(f"Ollama Error: {e}")
        return "Local AI is currently offline."