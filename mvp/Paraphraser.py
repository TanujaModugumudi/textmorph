import requests

class Paraphraser:
    """
    Paraphrasing using GROQ API with LLaMA 3.1 models.
    Recommended models:
      - llama-3.1-8b-instant (fast)
      - llama-3.1-70b-versatile (high quality)
    """

    def __init__(self, api_key, model_name="llama-3.1-8b-instant"):
        if not api_key:
            raise ValueError("❌ GROQ_API_KEY is required for Paraphraser.")
        
        self.api_key = api_key
        self.api_url = "https://api.groq.com/openai/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        self.model_name = model_name

    def paraphrase(self, text, num_return_sequences=3):
        """
        Generate multiple paraphrased versions of input text using GROQ API.
        """
        if not text.strip():
            return ["⚠️ Please provide valid text."]

        prompt = f"""
You are a skilled paraphrasing assistant.
Rewrite the following text into {num_return_sequences} unique and complete paraphrased versions.
Each version should preserve meaning but vary sentence structure, phrasing, and tone naturally.

Text:
\"\"\"{text}\"\"\" 

Output format:
Version 1:
Version 2:
Version 3:
"""

        payload = {
            "model": self.model_name,
            "messages": [
                {"role": "system", "content": "You are a helpful AI that paraphrases text naturally and clearly."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.8,
            "top_p": 0.9,
            "max_tokens": 800
        }

        try:
            response = requests.post(self.api_url, headers=self.headers, json=payload, timeout=90)
            if response.status_code == 200:
                data = response.json()
                text_response = data["choices"][0]["message"]["content"]

                # Split by "Version X:" to get each paraphrased version
                parts = [p.strip() for p in text_response.split("Version ") if p.strip()]
                paraphrases = [p[p.find(':')+1:].strip() for p in parts if ':' in p]

                # Fallback in case splitting fails
                if not paraphrases:
                    paraphrases = [text_response]

                return paraphrases[:num_return_sequences]
            else:
                return [f"❌ API Error {response.status_code}: {response.text}"]
        except Exception as e:
            return [f"❌ Error: {str(e)}"]
