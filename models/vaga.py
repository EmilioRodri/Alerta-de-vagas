from dataclasses import dataclass

@dataclass
class Vaga:
    """
    DTO (Data Transfer Object) que representa uma vaga padronizada.
    """
    id_externo: str
    titulo: str
    empresa: str
    link: str
    localizacao: str = "Remoto" # <--- O CAMPO QUE FALTAVA
    
    def __str__(self):
        return f"[{self.empresa}] {self.titulo}"