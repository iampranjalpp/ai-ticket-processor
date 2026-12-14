from google import genai

client = genai.Client()

response=client.models.generate_content(
	model="gemini-3.5-flash-lite",
	contents="Give me a one sentence tip for learning Python",
	)
print(response.text)

