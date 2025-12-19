from google import genai

client = genai.Client(api_key="API_KEY")

response = client.models.generate_content(
    model="gemma-3-27b-it",
    contents="""
    translate this scentence to persian, just give me the translation with no extra explanation : 
    
    This will print the generated text progressively as it's received from the API, rather than waiting for the complete response.
    
    """,
)

print(response.text)



with open("translation.txt", "w", encoding="utf-8") as file:
    file.write(response.text)

print("\nTranslation saved to translation.txt")