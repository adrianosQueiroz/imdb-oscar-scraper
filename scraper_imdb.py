import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def coletar_oscar_imdb():
    url = "https://www.imdb.com/pt/list/ls527828888/"
    
    # Cabeçalho para o IMDb não bloquear o acesso
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
        "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7"
    }

    print("Iniciando a extração do IMDb...")
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        print(f"Erro ao acessar o site: {response.status_code}")
        return None

    soup = BeautifulSoup(response.text, 'html.parser')

    # salve isso para ver se o site não bloqueou você
    with open("teste.html", "w", encoding='utf-8') as f:
        f.write(soup.prettify())
    
    # No IMDb, cada filme da lista fica dentro de uma div 'lister-item'
    filmes = soup.find_all('div', class_='lister-item-content')
    
    lista_filmes = []

    for item in filmes:
        # Extração dos campos
        titulo = item.find('a').text
        ano = item.find('span', class_='lister-item-year').text.replace('(', '').replace(')', '')
        duracao = item.find('span', class_='runtime').text if item.find('span', class_='runtime') else "N/A"
        
        # A direção geralmente é o primeiro link após o texto "Direção:" ou "Director:"
        # O IMDb coloca Diretores e Elenco em um parágrafo específico
        p_info = item.find('p', class_='text-muted text-small')
        # Buscando o parágrafo que contém o link do diretor (normalmente o próximo <p>)
        p_direcao = item.find_all('p', class_='')[0] 
        diretor = p_direcao.find('a').text if p_direcao.find('a') else "N/A"

        lista_filmes.append({
            "Título": titulo,
            "Ano": ano,
            "Duração": duracao,
            "Direção": diretor
        })

    return pd.DataFrame(lista_filmes)

# Execução
if __name__ == "__main__":
    df_oscar = coletar_oscar_imdb()
    
    if df_oscar is not None:
        print("\n--- Sucesso! Primeiros 5 filmes: ---")
        print(df_oscar.head())
        
        # Salvando em CSV (Passo inicial antes do Banco de Dados)
        # df_oscar.to_csv("oscar_imdb.csv", index=False, encoding='utf-8-sig')
        # print("\nArquivo 'oscar_imdb.csv' gerado.")