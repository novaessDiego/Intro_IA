from openai import OpenAI

#PENEAI_API_KEY = "your_api_key_here"

client = OpenAI(api_key=OPENEAI_API_KEY)

response = client.responses.create(
    model="gpt-5.2",
    max_tokens=50,
    temperature=0.1,
    message_format="text",
    messages=[
        {
            "role": "user",
            "content": "Write a one-sentence bedtime story about a unicorn."
        }
    ],
    input="Write a one-sentence bedtime story about a unicorn."
)

print(response.output_text)