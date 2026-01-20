from abc import ABC, abstractmethod
from typing import List
from models.vaga import Vaga

class BaseScraper(ABC):
    """
    Interface (Classe Abstrata) para todos os scrapers.
    Isso obriga qualquer novo scraper a seguir o padrão.
    """

    @abstractmethod
    def buscar_vagas(self, termo: str) -> List[Vaga]:
        """
        Recebe um termo de busca (ex: 'Java') e retorna uma lista de objetos Vaga.
        
        Args:
            termo (str): Palavra-chave para busca.
            
        Returns:
            List[Vaga]: Lista contendo as vagas encontradas.
        """
        pass