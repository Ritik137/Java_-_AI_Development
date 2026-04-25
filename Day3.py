from openai import OpenAI

# API key ko string ke andar rakho
client = OpenAI(api_key)

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": "Hello AI, how are you?"}
    ]
)

print(response.choices[0].message.content)
