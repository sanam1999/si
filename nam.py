from openai import OpenAI
import os

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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",
)
userinput = input("conda:")
print(userinput)
completion = client.chat.completions.create(
    model="openai/gpt-4o",
    messages=[
        {"role": "user", "content": userinput}
    ],
)

print(completion.choices[0].message.content)

