import unittest

# Simulando as listas do seu sistema para testar a lógica isolada
TERMOS_IGNORADOS = ["senior", "lead"]
TERMOS_OBRIGATORIOS = ["junior", "estágio"]

class TestLogicaFiltros(unittest.TestCase):
    
    def test_deve_aprovar_vaga_ideal(self):
        """Testa se uma vaga perfeita passa pelos filtros"""
        titulo = "Desenvolvedor Java Junior"
        titulo_lower = titulo.lower()
        
        # 1. Não pode ser Senior
        e_senior = any(t in titulo_lower for t in TERMOS_IGNORADOS)
        self.assertFalse(e_senior, "Erro: Identificou Junior como Senior")
        
        # 2. Tem que ser Junior
        e_junior = any(t in titulo_lower for t in TERMOS_OBRIGATORIOS)
        self.assertTrue(e_junior, "Erro: Não identificou vaga Junior")

    def test_deve_bloquear_senior_disfarcado(self):
        """Testa se bloqueia 'Senior Java Developer'"""
        titulo = "Senior Java Developer"
        titulo_lower = titulo.lower()
        
        e_senior = any(t in titulo_lower for t in TERMOS_IGNORADOS)
        self.assertTrue(e_senior, "Erro: Deixou passar vaga Senior")

    def test_deve_ignorar_vaga_sem_nivel(self):
        """Testa se ignora 'Programador Java' (sem Junior/Estagio no nome)"""
        titulo = "Programador Java"
        titulo_lower = titulo.lower()
        
        tem_nivel = any(t in titulo_lower for t in TERMOS_OBRIGATORIOS)
        self.assertFalse(tem_nivel, "Erro: Aprovou vaga sem nível definido")

if __name__ == '__main__':
    unittest.main()