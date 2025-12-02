from groq import Groq
client=Groq(api_key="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")
completion=client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role":"system",
         "content":"email writing for the "
         "jobs:"
         "developer,bussness manager,teatcher\n"
         "students:"
         "leave letter, cultural fest,specal days\n"
        
         "polictal:"
         "election campaigns,manadu let,public speach\n"
         "goverment:"
         "road realted,power related,water related\n"},


        {"role":"user",
         "content":input(" Enter your reqiurment: ")}    
    ],
     temperature=2,
     stream=False,

)
print(completion.choices[0].message.content)