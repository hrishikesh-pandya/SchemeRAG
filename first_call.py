import os
from dotenv import load_dotenv
from sarvamai import SarvamAI

load_dotenv()

client = SarvamAI(api_subscription_key=os.getenv("SARVAM_API_KEY"))
MODEL="sarvam-105b"
response = client.chat.completions(
    model=MODEL,
    messages=[
        {"role": "user", "content": "PM-Kisan योजना के बारे में दो वाक्यों में बताइए।" }
    ],
    temperature=0.5,
    max_tokens=1000,
)

print(response.choices[0].message.content)