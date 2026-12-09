from utils.gemini_client import client, MODEL

response = client.models.generate_content(
    model=MODEL,
    contents="Explain requirement analysis in software testing in 3 points."
)

print("Model:", MODEL)
print(response.text)