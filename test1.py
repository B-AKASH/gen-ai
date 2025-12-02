from groq import Groq
client=Groq(api_key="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")
completion=client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role":"system",
         "content":"You are look good"},
        {"role":"user",
         "content":"whow i am."}    
    ],
     temperature=2,
     stream=False,

)
print(completion.choices[0].message.content)