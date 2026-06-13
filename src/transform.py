import pandas as pd



def transform(JsonBruto):
    dadoBitcoin =  pd.DataFrame(JsonBruto['prices'], columns=['data', 'preco_brl'])
    dadoBitcoin['preco_brl'] = dadoBitcoin['preco_brl'].round(2)
    dadoBitcoin['data'] = pd.to_datetime(dadoBitcoin['data'], unit='ms')
    dadoBitcoin['variacao_pct'] = dadoBitcoin['preco_brl'].pct_change() * 100
    dadoBitcoin['media_movel_7d'] = dadoBitcoin['preco_brl'].rolling(7).mean()
    return dadoBitcoin

