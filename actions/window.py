"""
Módulo de Gerenciamento de Janelas (Win32 API).
Permite focar em programas específicos e obter suas coordenadas.
"""
import ctypes
import time
import logging
from typing import List, Dict, Any, Optional

logger = logging.getLogger(__name__)

# Definições da API do Windows
user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32

class RECT(ctypes.Structure):
    _fields_ = [
        ("left", ctypes.c_long),
        ("top", ctypes.c_long),
        ("right", ctypes.c_long),
        ("bottom", ctypes.c_long)
    ]

def listar_janelas() -> List[Dict[str, Any]]:
    """Lista todas as janelas visíveis com título."""
    janelas = []
    
    def enum_handler(hwnd, ctx):
        if user32.IsWindowVisible(hwnd):
            length = user32.GetWindowTextLengthW(hwnd)
            if length > 0:
                buff = ctypes.create_unicode_buffer(length + 1)
                user32.GetWindowTextW(hwnd, buff, length + 1)
                title = buff.value
                if title:
                    janelas.append({"hwnd": hwnd, "titulo": title})
        return True

    CMPFUNC = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_int, ctypes.c_int)
    user32.EnumWindows(CMPFUNC(enum_handler), 0)
    return janelas

def focar_janela(parte_titulo: str) -> Dict[str, Any]:
    """
    Busca uma janela que contenha o texto no título, traz para frente e foca.
    Retorna as coordenadas da janela para o sistema usar.
    
    Args:
        parte_titulo: Parte do nome da janela (ex: "Notas", "Chrome").
    """
    janelas = listar_janelas()
    alvo = None
    
    # Busca case-insensitive
    for j in janelas:
        if parte_titulo.lower() in j["titulo"].lower():
            alvo = j
            break
    
    if not alvo:
        return {
            "sucesso": False, 
            "erro": f"Janela contendo '{parte_titulo}' não encontrada."
        }
    
    hwnd = alvo["hwnd"]
    
    try:
        # Traz para frente
        # Restaurar se estiver minimizada
        if user32.IsIconic(hwnd):
            user32.ShowWindow(hwnd, 9) # SW_RESTORE
            
        # Forçar foco (Hack do Alt key as vezes necessário no Windows)
        user32.SetForegroundWindow(hwnd)
        time.sleep(0.2) # Tempo para animação do Windows
        
        # Pegar dimensões
        rect = RECT()
        user32.GetWindowRect(hwnd, ctypes.byref(rect))
        
        largura = rect.right - rect.left
        altura = rect.bottom - rect.top
        
        return {
            "sucesso": True,
            "titulo_completo": alvo["titulo"],
            "bounds": {
                "left": rect.left,
                "top": rect.top,
                "width": largura,
                "height": altura
            },
            "mensagem": f"Focado em '{alvo['titulo']}'"
        }
        
    except Exception as e:
        return {"sucesso": False, "erro": str(e)}

def obter_janela_focada_info() -> Dict[str, Any]:
    """Retorna info da janela que está atualmente no topo."""
    hwnd = user32.GetForegroundWindow()
    length = user32.GetWindowTextLengthW(hwnd)
    buff = ctypes.create_unicode_buffer(length + 1)
    user32.GetWindowTextW(hwnd, buff, length + 1)
    
    rect = RECT()
    user32.GetWindowRect(hwnd, ctypes.byref(rect))
    
    return {
        "titulo": buff.value,
        "bounds": {
            "left": rect.left,
            "top": rect.top,
            "width": rect.right - rect.left,
            "height": rect.bottom - rect.top
        }
    }
