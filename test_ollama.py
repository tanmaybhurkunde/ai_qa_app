
from openai import OpenAI

client = OpenAI(
    api_key="ollama",
    base_url="http://localhost:11434/v1"
)

response = client.chat.completions.create(
    model="qwen3:4b-instruct",
    messages=[
        {
            "role": "user",
            "content": "/no_think Return only the word OK."
        }
    ],
    max_tokens=128,
    temperature=0
)

print("Full response:")
print(response.model_dump_json(indent=2))

print("\nGenerated content:")
print(repr(response.choices[0].message.content))
