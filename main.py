import time
from openai import OpenAI
from config import API_KEY

client = OpenAI(
    api_key=API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    max_retries=2,
    timeout=60
)

print("===== My AI ChatBot =====")
print("Type 'exit' to quit.\n")

messages = [
    {
        "role": "system",
        "content": "Tum ek interview coach ho. User ek fresher hai jo Data Analyst ya Python developer ki job dhoondh raha hai. Ek baar mein ek sawal poochho, jawab ke baad uski galtiyan aur behtar jawab batao. Jawab simple Hinglish mein do. Agar user koi aur topic (Python se related na ho) ka sawal pooche, to uska bhi jawab do."
    }
]

while True:
    user = input("You : ")

    if user.lower() == "exit":
        break

    messages.append({"role": "user", "content": user})
    
    try:
        t = time.time()
        stream = client.chat.completions.create(
            model="gemini-3.5-flash-lite",
            reasoning_effort="low",
            messages=messages,
            stream=True
        )
        print("\nAI : ", end="", flush=True)
        reply = ""
        for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                text = chunk.choices[0].delta.content
                print(text, end="", flush=True)
                reply += text
        print("\n")
        print(f"({time.time() - t:.1f} sec)")
    except Exception as e:
        print("Error:", e)
        messages.pop()
        continue

    messages.append({"role": "assistant", "content": reply})