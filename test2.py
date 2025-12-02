from groq import Groq
client=Groq(api_key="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")

prompt=""" json file
        {
  "summary": "",
  "keywords": [],
  "difficulty": ""
}

          Validate the JSON in Python."""

completion=client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role":"system",
         "content":prompt},
        {"role":"user",
         "content":"If it fails → reprompt for correction"}    
    ],
     temperature=2,
     stream=False,
)
print(completion.choices[0].message.content)