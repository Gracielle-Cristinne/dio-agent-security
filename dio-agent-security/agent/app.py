import sqlite3


def fazer_login(usuario, senha):
    query = """
        SELECT 1
        FROM usuarios
        WHERE username = ? AND password = ?
        LIMIT 1
    """

    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        resultado = conexao.execute(query, (usuario, senha)).fetchone()
    finally:
        conexao.close()

    return "Acesso Permitido" if resultado else "Acesso Negado"

#Comando modificado pelo Hermes após a seguinte solicitação:
#"Atue como um especialista em AppSec. Leia o arquivo app.py nesta pasta, 
#identifique possíveis vulnerabilidades críticas, explique como poderiam ser exploradas, 
#cite a técnica correspondente no MITRE ATT&CK e reescreva o código, corrigindo as falhas de forma segura."
