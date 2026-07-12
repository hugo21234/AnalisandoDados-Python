# AnalisandoDados-Python

Pipeline ETL que extrai dados de preço do Bitcoin via API CoinGecko, transforma com Pandas e carrega no Supabase. Projeto de estudo focado em manipulação de dados com Python.

***

## Stack

| Camada | Tecnologia |
|--------|-----------|
| Extração | CoinGecko API (REST) |
| Transformação | Python + Pandas |
| Carregamento | Supabase (PostgreSQL) |
| Config | python-dotenv |

***

## Estrutura do Projeto

```
AnalisandoDados-Python/
├── main.py              # Entrypoint do pipeline
├── src/
│   ├── extract.py       # Requisição à API CoinGecko
│   ├── transform.py     # Limpeza e enriquecimento com Pandas
│   └── load.py          # Inserção no Supabase
├── .env                 # Credenciais (não versionado)
└── .gitignore
```

***

## Como Funciona

### Extract
Faz uma requisição `GET` à API da CoinGecko buscando o histórico de preços da moeda informada nos últimos 30 dias, com intervalo diário, cotado em BRL.

```
GET https://api.coingecko.com/api/v3/coins/{moeda}/market_chart
    ?vs_currency=brl&days=30&interval=daily
```

### Transform
Recebe o JSON bruto e produz um `DataFrame` com as colunas:

| Coluna | Descrição |
|--------|-----------|
| `data` | Timestamp convertido de Unix ms para `datetime` |
| `preco_brl` | Preço em reais, arredondado em 2 casas |
| `variacao_pct` | Variação percentual dia a dia (`pct_change`) |
| `media_movel_7d` | Média móvel de 7 dias (`rolling(7).mean()`) |

### Load
- Serializa `datetime` para string (`%Y-%m-%d %H:%M:%S`)
- Trata valores `NaN` → `None` para compatibilidade com JSON/PostgreSQL
- Exporta CSV local (`dados.csv`) como backup
- Insere os registros na tabela `cotacoes` do Supabase via `client.table().insert()`

***

## Configuração

### 1. Instale as dependências

```bash
pip install requests pandas supabase python-dotenv
```

### 2. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
SUPABASE_URL=https://<seu-projeto>.supabase.co
SUPABASE_KEY=<sua-anon-key>
```

### 3. Crie a tabela no Supabase

```sql
CREATE TABLE cotacoes (
    data        TIMESTAMP,
    preco_brl   NUMERIC(18, 2),
    variacao_pct NUMERIC(10, 4),
    media_movel_7d NUMERIC(18, 2)
);
```

### 4. Execute

```bash
python main.py
```

***

## O que Este Projeto Pratica

- Consumo de API REST com `requests`
- Manipulação de DataFrame com `pandas` (conversão de tipos, `pct_change`, `rolling`)
- Tratamento de `NaN` para compatibilidade com banco relacional
- Integração com Supabase via SDK Python
- Separação de responsabilidades: `extract`, `transform`, `load`

***

## Próximos Passos (Ideias)

- [ ] Adicionar suporte a múltiplas moedas além do Bitcoin
- [ ] Implementar orquestração com Airflow ou schedule simples
- [ ] Adicionar visualização dos dados com Matplotlib ou Plotly
- [ ] Criar camadas bronze/silver/gold (arquitetura medallion)
