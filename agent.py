import os
from typing import Optional

class Agent:
    def __init__(self, name: str):
        self.name = name

    def generate_answer(self, prompt: str) -> str:
        # Try OpenAI API (>=1.0.0)
        try:
            import openai
            client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            chat_completion = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}]
            )
            return chat_completion.choices[0].message.content.strip()
        except Exception as e:
            # Fallback to HuggingFace Transformers
            try:
                from transformers import pipeline
                hf_model = os.getenv("HF_MODEL", "gpt2")
                pipe = pipeline("text-generation", model=hf_model)
                result = pipe(prompt, max_length=256, do_sample=True)
                return result[0]["generated_text"].strip()
            except Exception as e2:
                return f"[Error from {self.name}: OpenAI: {e}; HF: {e2}]"
