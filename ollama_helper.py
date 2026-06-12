import requests

def ask_ollama(prompt, model="llama3:latest"):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            },
            timeout=300
        )

        # 🔴 check HTTP errors
        if response.status_code != 200:
            return f"OLLAMA ERROR {response.status_code}: {response.text}"

        # 🔴 ensure JSON is valid
        data = response.json()

        return data.get("response", "No response field returned from Ollama")

    except requests.exceptions.ConnectionError:
        return "ERROR: Cannot connect to Ollama. Is 'ollama serve' running?"

    except requests.exceptions.Timeout:
        return "ERROR: Request timed out. Model is taking too long."

    except Exception as e:
        return f"UNKNOWN ERROR: {str(e)}"