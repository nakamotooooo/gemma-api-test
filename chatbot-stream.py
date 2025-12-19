from google import genai

client = genai.Client(api_key="API_KEY")

# 1. Use 'generate_content_stream' instead of 'generate_content'
response = client.models.generate_content_stream(
    model="gemma-3-27b-it",
    contents="which country in the world have the weakest currency ?",
)

# 2. Iterate through the chunks and print them immediately
for chunk in response:
    # end="" prevents Python from adding a new line after every chunk
    # flush=True ensures the text appears instantly on the screen
    print(chunk.text, end="", flush=True)