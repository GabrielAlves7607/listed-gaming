from requests import post

urls = 'https://api.igdb.com/v4/games'

access_token = '4dpucvflm7o0yt6u5dmugi0q9n7c7y'
client_id = 'gjumaxh3kkko9yxkj1pn8hzymb52s6'

headers = {
    "Client-ID": client_id,
    "Authorization": f'Bearer {access_token}',
}

termo_busca = input(str('digite o nome do jogo: '))

query = f'search "{termo_busca}"; fields name, rating; limit 10;'

response = post(urls, headers=headers, data=query)