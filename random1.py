from google import genai

client = genai.Client()


response = client.models.generate_content(
	model = "gemini-3.5-flash-lite",
	contents = "How to cure healthy anxiety in 4 lines",

)

print(response.text)


