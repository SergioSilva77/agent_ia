"""
Módulo de Ações de Mouse.
Implementa interações físicas com a interface gráfica.
"""
import time
import logging
from typing import Optional, Dict, Any
from core.config import Config

# Tenta importar pyautogui, mas cria fallback se não existir (ambiente headless)
try:
    import pyautogui
    # Configurações de segurança do PyAutoGUI
    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = 0.5
    HAS_GUI = True
except ImportError:
    pyautogui = None
    HAS_GUI = False

logger = logging.getLogger(__name__)

def clicar_coordenada(x: int, y: int, botao: str = "left", clicks: int = 1) -> Dict[str, Any]:
    """
    Move o mouse para uma coordenada (X, Y) e realiza um clique.
    Aplica offset se estiver usando monitor secundário.
    """
    if not HAS_GUI:
        logger.warning(f"[SIMULAÇÃO] Clicando em ({x}, {y}) com botão {botao}")
        return {"sucesso": True, "mensagem": "Ambiente sem GUI - Ação simulada"}

    try:
        # Aplicar Offset do Monitor
        monitor_cfg = Config.get_monitor_config()
        if monitor_cfg:
            x_real = x + monitor_cfg.get("offset_x", 0)
            y_real = y + monitor_cfg.get("offset_y", 0)
        else:
            x_real, y_real = x, y
            
        # Move suavemente para parecer humano
        pyautogui.moveTo(x_real, y_real, duration=0.2)
        pyautogui.click(button=botao, clicks=clicks)
        
        return {
            "sucesso": True, 
            "mensagem": f"Clique realizado em ({x_real}, {y_real})"
        }
    except Exception as e:
        logger.error(f"Erro ao clicar em ({x}, {y}): {e}")
        return {"sucesso": False, "erro": str(e)}

def arrastar_elemento(x_origem: int, y_origem: int, x_destino: int, y_destino: int) -> Dict[str, Any]:
    """
    Realiza uma operação de 'Drag and Drop' (arrastar e soltar).
    
    Args:
        x_origem: X inicial onde o mouse vai clicar e segurar.
        y_origem: Y inicial.
        x_destino: X final onde o mouse vai soltar.
        y_destino: Y final.
        
    Returns:
        Status da operação.
    """
    if not HAS_GUI:
        return {"sucesso": True, "mensagem": "Simulação de Drag&Drop"}

    try:
        pyautogui.moveTo(x_origem, y_origem)
        pyautogui.dragTo(x_destino, y_destino, duration=0.5, button='left')
        
        return {
            "sucesso": True,
            "mensagem": f"Arrastado de ({x_origem},{y_origem}) para ({x_destino},{y_destino})"
        }
    except Exception as e:
        logger.error(f"Erro ao arrastar: {e}")
        return {"sucesso": False, "erro": str(e)}

def rolar_tela(quantidade: int) -> Dict[str, Any]:
    """
    Rola a roda do mouse (scroll).
    
    Args:
        quantidade: Quantidade de 'clicks' da roda. Positivo=Cima, Negativo=Baixo.
    """
    if not HAS_GUI:
        return {"sucesso": True, "mensagem": f"Scroll simulado: {quantidade}"}
        
    try:
        pyautogui.scroll(quantidade)
        return {"sucesso": True, "mensagem": f"Scroll de {quantidade} realizado"}
    except Exception as e:
        return {"sucesso": False, "erro": str(e)}
