import ollama

response = ollama.chat(model='llama3.2', messages=[
    {'role': 'user', 'content': 'Bonjour, qui es-tu ?'}
])

print(response['message']['content'])