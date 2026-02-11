"""
Módulo de Comandos do Sistema Operacional.
Permite abrir programas e executar comandos diretamente.
"""
import subprocess
import logging
import shutil
import os
from typing import Dict, Any

logger = logging.getLogger(__name__)

def abrir_programa(nome_ou_caminho: str) -> Dict[str, Any]:
    """
    Abre um programa ou arquivo diretamente pelo sistema operacional.
    Tenta verificar se o comando existe antes de rodar.
    """
    # 1. Tentar verificar se existe no PATH (apenas se for nome simples)
    if os.sep not in nome_ou_caminho:
        if not shutil.which(nome_ou_caminho):
            # Tentar adicionar .exe se nao tiver
            if not nome_ou_caminho.lower().endswith(".exe"):
                 if not shutil.which(nome_ou_caminho + ".exe"):
                     return {
                         "sucesso": False, 
                         "erro": f"Comando '{nome_ou_caminho}' não encontrado no PATH. Tente o caminho completo ou outro nome."
                     }

    try:
        # Configuração para Windows: Forçar criação de nova janela
        creationflags = 0
        if os.name == 'nt':
            creationflags = subprocess.CREATE_NEW_CONSOLE

        # Popen é não-bloqueante
        subprocess.Popen(
            nome_ou_caminho, 
            shell=True, 
            creationflags=creationflags
        )
        return {
            "sucesso": True, 
            "mensagem": f"Comando de abertura enviado para: {nome_ou_caminho} (Nova Janela)"
        }
    except Exception as e:
        logger.error(f"Erro ao abrir programa: {e}")
        return {"sucesso": False, "erro": str(e)}

def executar_comando_shell(comando: str) -> Dict[str, Any]:
    """
    Executa um comando no terminal (CMD/PowerShell) e retorna a saída.
    
    Args:
        comando: O comando a ser executado (ex: 'dir', 'ipconfig').
    """
    try:
        resultado = subprocess.run(
            comando, 
            shell=True, 
            capture_output=True, 
            text=True, 
            timeout=5
        )
        return {
            "sucesso": True,
            "stdout": resultado.stdout[:500], # Limita tamanho do log
            "stderr": resultado.stderr
        }
    except Exception as e:
        return {"sucesso": False, "erro": str(e)}
