import pandas
from supabase import create_client
from dotenv import load_dotenv
import os

def load(jsonrefinado):
    dados = jsonrefinado
    dados.to_csv('dados.csv', index=False)
    dados['data'] =  dados['data'].dt.strftime('%Y-%m-%d %H:%M:%S')
    dadosSupabase = df.to_dict(orient= 'records')
    try:
        client = create_client()
        supabase.table('cotacoes').insert(dadosSupabase).execute()
    except:
        print(erro)
    return dados
