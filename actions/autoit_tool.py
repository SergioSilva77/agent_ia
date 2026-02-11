"""
Módulo de Integração com AutoIt.
Fornece automação de baixo nível para Windows.
"""
import logging
import time
from typing import Dict, Any

logger = logging.getLogger(__name__)

try:
    import autoit
    HAS_AUTOIT = True
except ImportError:
    HAS_AUTOIT = False
    logger.warning("Biblioteca 'pyautoit' não encontrada. Comandos AutoIt falharão.")

def autoit_run(comando: str) -> Dict[str, Any]:
    """
    Executa um programa ou comando usando AutoIt.Run().
    
    Args:
        comando: O comando a ser executado (ex: "notepad.exe", "calc.exe").
    """
    if not HAS_AUTOIT:
        return {"sucesso": False, "erro": "AutoIt não disponível. Instale pyautoit."}
        
    try:
        pid = autoit.run(comando)
        return {"sucesso": True, "pid": pid, "mensagem": f"AutoIt Run executado: {comando}"}
    except Exception as e:
        return {"sucesso": False, "erro": str(e)}

def autoit_send(texto_ou_atalho: str) -> Dict[str, Any]:
    """
    Envia toques de tecla usando sintaxe AutoIt.
    
    Sintaxe Especial:
    - ^ = Ctrl (Ex: "^c" para Copiar)
    - ! = Alt (Ex: "!{F4}" para Fechar)
    - + = Shift (Ex: "+{TAB}")
    - # = Win (Ex: "#r" para Executar)
    """
    if not HAS_AUTOIT:
        return {"sucesso": False, "erro": "AutoIt não disponível."}

    try:
        autoit.send(texto_ou_atalho)
        return {"sucesso": True, "mensagem": f"AutoIt Send: {texto_ou_atalho}"}
    except Exception as e:
        return {"sucesso": False, "erro": str(e)}

def autoit_win_wait(titulo: str, timeout: int = 5) -> Dict[str, Any]:
    """
    Aguarda uma janela aparecer (WinWait).
    
    Args:
        titulo: Título da janela (ou parte dele).
        timeout: Tempo máximo em segundos.
    """
    if not HAS_AUTOIT:
        return {"sucesso": False, "erro": "AutoIt não disponível."}
        
    try:
        # AutoIt retorna 1 se achou, 0 se timeout
        handle = autoit.win_wait(titulo, timeout=timeout)
        if handle:
            return {"sucesso": True, "mensagem": f"Janela '{titulo}' detectada!"}
        else:
            return {"sucesso": False, "erro": "Timeout aguardando janela."}
            
    except Exception as e:
        return {"sucesso": False, "erro": str(e)}
