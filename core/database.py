import sqlite3
from config import settings

def get_connection():
    """Cria e retorna uma conexão com o banco de dados."""
    return sqlite3.connect(settings.DB_NAME)

def init_db():
    """
    Inicializa o banco de dados criando a tabela se ela não existir.
    Deve ser rodado uma vez no início da aplicação.
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    # Criamos uma tabela simples. O 'id_externo' será a URL da vaga
    # para garantir que não salvamos a mesma URL duas vezes.
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vagas_enviadas (
            id_externo TEXT PRIMARY KEY,
            data_envio TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print(f"✅ Banco de dados '{settings.DB_NAME}' verificado/inicializado.")

def vaga_ja_existe(id_externo: str) -> bool:
    """Verifica se a vaga já foi processada anteriormente."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT 1 FROM vagas_enviadas WHERE id_externo = ?', (id_externo,))
    resultado = cursor.fetchone()
    
    conn.close()
    return resultado is not None

def salvar_vaga(id_externo: str):
    """Registra uma vaga como enviada."""
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('INSERT INTO vagas_enviadas (id_externo) VALUES (?)', (id_externo,))
        conn.commit()
    except sqlite3.IntegrityError:
        # Se cair aqui, é porque tentamos salvar uma duplicata (o que o Primary Key impede)
        pass 
    finally:
        conn.close()