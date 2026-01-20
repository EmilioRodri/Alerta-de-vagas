import requests
from typing import List
from models.vaga import Vaga
from scrapers.base_scraper import BaseScraper

class RemoteOkScraper(BaseScraper):
    """
    Implementação concreta que busca vagas no site RemoteOK via API.
    """

    def buscar_vagas(self, termo: str) -> List[Vaga]:
        print(f"📡 Consultando RemoteOK por: {termo}...")
        
        # A API do RemoteOK aceita tags na URL. Ex: remoteok.com/api?tag=java
        url = f"https://remoteok.com/api?tag={termo.lower()}"
        
        # É CRÍTICO enviar um User-Agent. 
        # Sem isso, muitos sites bloqueiam a requisição achando que é um ataque.
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            
            # Se der erro (ex: 404, 500), levanta uma exceção
            response.raise_for_status()
            
            dados = response.json()
            
            vagas_encontradas = []

            # O primeiro item da lista do RemoteOK geralmente é um aviso legal, ignoramos ele.
            # Iteramos do segundo item em diante.
            for item in dados[1:]:
                # Filtro de segurança: garante que temos os dados mínimos
                if 'position' not in item or 'company' not in item:
                    continue

                # Mapeamento: JSON da API -> Nosso Objeto Vaga
                vaga = Vaga(
                    id_externo=str(item.get('id', item.get('url'))), # Garante ID único
                    titulo=item.get('position'),
                    empresa=item.get('company'),
                    link=item.get('url'),
                    localizacao=item.get('location', 'Remoto')
                )
                
                vagas_encontradas.append(vaga)
            
            print(f"✅ Encontradas {len(vagas_encontradas)} vagas no RemoteOK.")
            return vagas_encontradas

        except Exception as e:
            print(f"❌ Erro ao buscar no RemoteOK: {e}")
            return []