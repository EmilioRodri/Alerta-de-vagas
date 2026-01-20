import requests
from bs4 import BeautifulSoup
from typing import List
from models.vaga import Vaga
from scrapers.base_scraper import BaseScraper

class ProgramathorScraper(BaseScraper):
    def buscar_vagas(self, termo: str) -> List[Vaga]:
        print(f"📡 Consultando Programathor por: {termo}...")
        
        # URL de busca do Programathor
        base_url = "https://programathor.com.br"
        url = f"{base_url}/jobs?term={termo.lower()}"
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            # Aqui começa a mágica do HTML Parsing
            soup = BeautifulSoup(response.content, 'html.parser')
            vagas_encontradas = []
            
            # O Programathor lista as vagas dentro de divs com a classe 'cell-list'
            # Dentro, há um link <a> que contém toda a info da vaga
            cards_vaga = soup.select('.cell-list > a') 

            for card in cards_vaga:
                try:
                    # 1. Título (está dentro de um h3)
                    titulo_tag = card.find('h3')
                    if not titulo_tag: continue
                    titulo = titulo_tag.get_text(strip=True)
                    
                    # 2. Link (está no atributo href do próprio card)
                    link_relativo = card.get('href')
                    link_completo = f"{base_url}{link_relativo}"
                    
                    # 3. Empresa (geralmente é o primeiro span dentro do card)
                    # O Programathor não usa classes muito claras para empresa, 
                    # então pegamos o texto do span que sobra
                    empresa_tag = card.find('span')
                    empresa = empresa_tag.get_text(strip=True) if empresa_tag else "Empresa Confidencial"
                    
                    # 4. ID Único (usamos o link como ID)
                    id_externo = link_completo

                    # Criando o objeto
                    vaga = Vaga(
                        id_externo=id_externo,
                        titulo=titulo,
                        empresa=empresa,
                        link=link_completo,
                        localizacao="Brasil (Verificar Link)" # Programathor varia muito a estrutura de local
                    )
                    
                    vagas_encontradas.append(vaga)
                    
                except Exception as e_item:
                    print(f"⚠️ Erro ao processar um item: {e_item}")
                    continue
            
            print(f"✅ Encontradas {len(vagas_encontradas)} vagas no Programathor.")
            return vagas_encontradas

        except Exception as e:
            print(f"❌ Erro ao buscar no Programathor: {e}")
            return []