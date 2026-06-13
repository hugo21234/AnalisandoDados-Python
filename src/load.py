from supabase import create_client
from dotenv import load_dotenv
import os
from pathlib import Path
import math

from src.extract import extract
from src.transform import transform

load_dotenv(dotenv_path=Path(__file__).parent.parent / '.env')

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

client = create_client(url, key)

extrair = extract('bitcoin')
dadotratado = transform(extrair)


def load(jsonrefinado):
    jsonrefinado['data'] = jsonrefinado['data'].dt.strftime('%Y-%m-%d %H:%M:%S')
    jsonrefinado = jsonrefinado.where(jsonrefinado.notna(), other=None)
    jsonrefinado.to_csv('dados.csv', index=False)
    dadosSupabase = jsonrefinado.to_dict(orient='records')
    dadosSupabase = [
        {k: (None if isinstance(v, float) and math.isnan(v) else v) for k, v in row.items()}
        for row in dadosSupabase
    ]
    try:
        client.table('cotacoes').insert(dadosSupabase).execute()
    except Exception as error:
        print(error)
        raise
    return jsonrefinado

print(load(dadotratado))