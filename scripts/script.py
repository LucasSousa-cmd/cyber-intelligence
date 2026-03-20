import requests
import json
from datetime import datetime

URL = "https://feodotracker.abuse.ch/downloads/ipblocklist.json"

def coletar_dados():
    try:
        response = requests.get(URL)
        if response.status_code == 200:
            return response.json()
        else:
            print("Erro ao acessar API")
            return []
    except Exception as e:
        print(f"Erro: {e}")
        return []

def salvar_json(dados):
    data_atual = datetime.now().strftime("%Y-%m-%d")
    nome_arquivo = f"dados_{data_atual}.json"
    
    with open(nome_arquivo, "w") as f:
        json.dump(dados, f, indent=4)
    
    print(f"Dados salvos em {nome_arquivo}")

def extrair_ips(dados):
    ips = []
    for item in dados:
        if "ip_address" in item:
            ips.append(item["ip_address"])
    return ips

if __name__ == "__main__":
    dados = coletar_dados()
    
    if dados:
        salvar_json(dados)
        ips = extrair_ips(dados)
        print(f"Total de IPs coletados: {len(ips)}")