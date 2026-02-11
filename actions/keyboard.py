"""
Módulo de Ações de Teclado.
Permite entrada de texto e comandos de sistema.
"""
import time
import logging
import subprocess
from typing import List, Dict, Any, Union

try:
    import pyautogui
    HAS_GUI = True
except ImportError:
    pyautogui = None
    HAS_GUI = False

logger = logging.getLogger(__name__)

def _definir_clipboard(texto: str):
    """Define o conteúdo da área de transferência usando comando nativo do Windows."""
    try:
        # Usa o comando 'clip' do Windows
        p = subprocess.Popen(['clip'], stdin=subprocess.PIPE, close_fds=True)
        p.communicate(input=texto.encode('utf-16le')) # UTF-16LE é padrão Windows
    except Exception as e:
        logger.error(f"Erro ao definir clipboard: {e}")

def colar_texto(texto: str) -> Dict[str, Any]:
    """
    Cola um texto instantaneamente (Ctrl+V).
    Muito mais confiável que digitar tecla por tecla.
    
    Args:
        texto: String a ser colada.
    """
    if not HAS_GUI:
        return {"sucesso": True, "mensagem": f"Colar simulado: {texto}"}

    try:
        # 1. Coloca na memória
        _definir_clipboard(texto)
        time.sleep(0.1)
        
        # 2. Cola (Ctrl + V)
        pyautogui.hotkey('ctrl', 'v')
        
        return {"sucesso": True, "mensagem": f"Texto colado ({len(texto)} chars)"}
    except Exception as e:
        return {"sucesso": False, "erro": str(e)}

def digitar_texto(texto: str, intervalo: float = 0.05) -> Dict[str, Any]:
    """
    Simula a digitação de um texto no teclado.
    """
    if not HAS_GUI:
        return {"sucesso": True, "mensagem": f"Digitação simulada: {texto}"}

    try:
        # Se o texto for longo ou tiver caracteres especiais, prefira colar
        if len(texto) > 20 or any(c in texto for c in "@!#$%^&*()"):
            return colar_texto(texto)

        pyautogui.write(texto, interval=intervalo)
        return {"sucesso": True, "mensagem": f"Texto '{texto}' digitado"}
    except Exception as e:
        logger.error(f"Erro ao digitar: {e}")
        return {"sucesso": False, "erro": str(e)}

def pressionar_tecla(tecla: str) -> Dict[str, Any]:
    """
    Pressiona uma tecla única (ex: 'enter', 'tab', 'esc').
    
    Args:
        tecla: Nome da tecla conforme documentação do pyautogui.
    """
    if not HAS_GUI:
        return {"sucesso": True, "mensagem": f"Tecla simulada: {tecla}"}

    try:
        pyautogui.press(tecla)
        return {"sucesso": True, "mensagem": f"Tecla '{tecla}' pressionada"}
    except Exception as e:
        return {"sucesso": False, "erro": str(e)}

def atalho_teclado(teclas: List[str]) -> Dict[str, Any]:
    """
    Executa uma combinação de teclas (atalho).
    Exemplo: ['ctrl', 'c'] para copiar.
    
    Args:
        teclas: Lista de strings com as teclas a serem pressionadas simultaneamente.
    """
    if not HAS_GUI:
        return {"sucesso": True, "mensagem": f"Atalho simulado: {teclas}"}

    try:
        # Hotkey funciona pressionando em ordem e soltando na ordem inversa
        pyautogui.hotkey(*teclas)
        return {"sucesso": True, "mensagem": f"Atalho {teclas} executado"}
    except Exception as e:
        return {"sucesso": False, "erro": str(e)}
