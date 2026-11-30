import requests

resposta = requests.delete(
    "http://127.0.0.1:5000/livros/1"
)

print("Status:", resposta.status_code)
print("Resposta:", resposta.json())