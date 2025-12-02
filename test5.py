from groq import Groq
client=Groq(api_key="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")
completion=client.chat.completions.create(
       
    model='openai/gpt-oss-20b',
    messages= 
       [
         {"role":"system",
            "content":"Implement a prompt style"
            "thought:"
            "whats your idea to solve the puzzle\n"
            "action:"
            "change any environment on the puzzle\n"
            "result:"
            "final outcome of the puzzle move"},


           {
             "role":"user",
             "content":input(" Enter your reqiurment: ")
           } ,   
        ],
     temperature=2,
     stream=False,
)
print(completion.choices[0].message.content)