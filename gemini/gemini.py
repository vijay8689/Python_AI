from google import genai
#AIzaSyCJK7z9xgz3xcf0tvopP9M2HrpbX0tlfzc
client = genai.Client(
    api_key="AIzaSyCJK7z9xgz3xcf0tvopP9M2HrpbX0tlfzc"
)

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    #model='gemini-2.5-pro',
    contents="Explain me about java programming language in brief.",
)

print(response.text)