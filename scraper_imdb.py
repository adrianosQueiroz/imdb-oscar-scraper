import requests
from bs4 import BeautifulSoup
import json
import pandas as pd
import sqlite3

def coletar_dados_oscar():
    url = "https://www.imdb.com/pt/list/ls527828888/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
        "Accept-Language": "pt-BR,pt;q=0.9"
    }

    print("🛰️ Conectando ao IMDb...")
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')

    # Extração via JSON-LD (Fonte mais estável)
    script_json = soup.find('script', type='application/ld+json')
    if not script_json:
        print("❌ Erro ao localizar JSON de dados.")
        return None
    
    dados_brutos = json.loads(script_json.text)
    itens_json = dados_brutos.get('itemListElement', [])

    # Extração de Anos via HTML (Complemento)
    tags_anos = soup.find_all('span', class_='dli-title-metadata-item')
    # O IMDb costuma colocar [Ano, Duração, Classificação] em sequência
    anos_html = [tag.text for tag in tags_anos if len(tag.text) == 4 and tag.text.isdigit()]

    lista_filmes = []

    for i, item in enumerate(itens_json):
        info = item.get('item', {})
        titulo = info.get('alternateName') or info.get('name')
        
        # Pegamos o ano da lista extraída do HTML se disponível
        ano_filme = anos_html[i] if i < len(anos_html) else "N/A"
        
        # Limpeza da duração (de PT2H19M para 2h 19m)
        duracao_iso = info.get('duration', 'N/A')
        duracao_limpa = duracao_iso.replace('PT', '').replace('H', 'h ').replace('M', 'm').strip()

        lista_filmes.append({
            "titulo": titulo,
            "ano": ano_filme,
            "duracao": duracao_limpa,
            # Como o diretor não vem no JSON de lista, salvamos como 'IMDb List' 
            # ou você pode adicionar a lógica de scraping específica para o diretor se desejar.
            "fonte": "IMDb Oscar List"
        })

    return pd.DataFrame(lista_filmes)

def salvar_no_banco(df):
    """Realiza o INSERT dos dados no SQLite"""
    print("💾 Iniciando carga no banco de dados...")
    
    # Cria a conexão (se o arquivo não existir, o Python cria na hora)
    conn = sqlite3.connect('oscar_winners.db')
    
    try:
        # O pandas facilita muito o INSERT com o to_sql
        # if_exists='replace' garante que você possa rodar o script várias vezes sem duplicar
        df.to_sql('vencedores', conn, if_exists='replace', index=False)
        print("✅ Dados salvos com sucesso no arquivo 'oscar_winners.db'!")
    except Exception as e:
        print(f"❌ Erro ao salvar no banco: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    df_final = coletar_dados_oscar()
    
    if df_final is not None and not df_final.empty:
        salvar_no_banco(df_final)
        print("\n--- Amostra do Banco de Dados ---")
        print(df_final.head())
    else:
        print("⚠️ Falha na coleta de dados.")