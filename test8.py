from groq import Groq

prompt=""" h=[hello,world,python,java,c++,css]




      for loop in python
        for i in h:
               ( a=0
                if a<5
            
                  a=i++
                 print(sent the prompts in groq)
            
        else
         print(prompt null)"""
client=Groq(api_key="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")
completion=client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role":"system",
         "content":prompt},

         {"role":"user",
         "content":input(" Enter your reqiurment: ")}    
    ],
     temperature=2,
     stream=False,

)
print(completion.choices[0].message.content)