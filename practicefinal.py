from google import genai

client = genai.Client()

response = client.models.generate_content(
	model="gemini-3.5-flash-lite",
	contents="""The pinpoint pain and everything is gone which 
were the earlier symptoms just ear tickle, difficulty in swallowing 
saliva and just left side itchy pain thats it""",)

print(response.text)


