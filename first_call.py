import os
from dotenv import load_dotenv
from sarvamai import SarvamAI

load_dotenv()

client = SarvamAI(api_subscription_key=os.getenv("SARVAM_API_KEY"))
MODEL="sarvam-105b"
QUESTION="Mai ek 22 varsh ka B. Tech chhatra hu, mujhe kaunsi schemes mil sakti hai?"

response = client.chat.completions(
    model=MODEL,
    messages=[{"role": "user", "content": QUESTION}],
    temperature=0.5,
    reasoning_effort=None,
    max_tokens=3000,
)
choice = response.choices[0]

if choice.finish_reason != "stop":
    print("WARNING: reply may be cut off:", choice.finish_reason)
print(choice.message.content)