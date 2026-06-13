import requests
def extract(moeda):
                URLS = f'https://api.coingecko.com/api/v3/coins/{moeda}/market_chart'
                try:
                     response = requests.get(URLS, params={'vs_currency':'brl',
                                                           'days':30,
                                                           'interval':'daily'})
                     response.raise_for_status()
                     return response.json()
                except requests.exceptions.HTTPError as erro:
                         print(erro)
                         raise erro

