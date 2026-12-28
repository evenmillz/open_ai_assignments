import os
from openai import OpenAI

# Set up client with your API key
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Get user input
raw_data = input("Enter raw data: ")

# Generate response using ChatGPT model
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": raw_data}
    ],
    temperature=0.7,
    max_tokens=50,
)

# Output result
generated_output = response.choices[0].message.content.strip()
print("Generated output:")
print(generated_output)