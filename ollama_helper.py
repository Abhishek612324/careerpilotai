import requests

def ask_ollama(prompt, model="gemma3:4b"):

    try:

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            },
            timeout=600
        )

        data = response.json()

        return data.get(
            "response",
            "No response received"
        )

    except Exception as e:

        return f"ERROR: {str(e)}"