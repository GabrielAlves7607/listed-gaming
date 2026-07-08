import requests

# Substitua com as suas chaves reais da Twitch
CLIENT_ID = "gjumaxh3kkko9yxkj1pn8hzymb52s6"  # O ID que aparece no seu erro
CLIENT_SECRET = "4xq22oy4lwtnjlpjoz5svmw9k86xy1"

url = "https://id.twitch.tv/oauth2/token"

# No Python, passamos os parâmetros de forma limpa usando um dicionário
params = {
    "client_id": CLIENT_ID,
    "client_secret": CLIENT_SECRET,
    "grant_type": "client_credentials"
}

response = requests.post(url, params=params)

if response.status_code == 200:
    dados = response.json()
    print("\n--- TOKEN GERADO COM SUCESSO ---")
    print(f"Seu Access Token é:\n{dados['access_token']}\n")
    print("Copie o código acima e use no seu script principal!")
else:
    print(f"\n[ERRO] Falha ao gerar o token. Status: {response.status_code}")
    print(response.json())