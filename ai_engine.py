from openai import OpenAI

client = OpenAI(
    api_key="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",
    base_url="https://openrouter.ai/api/v1"
)

def generate_soal(prompt):
    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Kamu adalah guru matematika SMA."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    return response.choices[0].message.content
