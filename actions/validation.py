"""
Módulo de Validação e Lógica.
Funções auxiliares para tomada de decisão.
"""
import os
import time
from typing import Dict, Any

def esperar_segundos(segundos: float) -> Dict[str, Any]:
    """
    Pausa a execução por um determinado tempo.
    Essencial para esperar carregamentos de interface.
    
    Args:
        segundos: Tempo de espera.
    """
    time.sleep(segundos)
    return {"sucesso": True, "mensagem": f"Aguardado {segundos}s"}

def verificar_arquivo_existe(caminho: str) -> Dict[str, Any]:
    """
    Verifica se um arquivo existe no sistema de arquivos local.
    """
    existe = os.path.exists(caminho)
    return {
        "existe": existe,
        "caminho": caminho,
        "tipo": "arquivo" if os.path.isfile(caminho) else "diretorio" if existe else "desconhecido"
    }
