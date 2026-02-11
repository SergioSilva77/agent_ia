"""
Módulo de Captura e Análise de Tela.
Responsável por dar 'visão' ao agente.
"""
import base64
import io
import logging
from typing import Dict, Any
from core.config import Config

try:
    import pyautogui
    from PIL import Image
    HAS_GUI = True
except ImportError:
    pyautogui = None
    HAS_GUI = False
    from PIL import Image  # Pillow geralmente está disponível mesmo sem GUI

logger = logging.getLogger(__name__)

def capturar_tela_atual() -> Dict[str, Any]:
    """
    Captura o screenshot atual do monitor principal ou do configurado.
    """
    try:
        monitor_cfg = Config.get_monitor_config()
        
        if HAS_GUI:
            if monitor_cfg:
                # Captura região específica do monitor
                region = (
                    monitor_cfg["offset_x"],
                    monitor_cfg["offset_y"],
                    monitor_cfg["largura"],
                    monitor_cfg["altura"]
                )
                screenshot = pyautogui.screenshot(region=region)
            else:
                screenshot = pyautogui.screenshot()
        else:
            # Cria imagem preta de placeholder se não houver GUI real
            logger.warning("Ambiente sem GUI detectado. Gerando imagem placeholder.")
            screenshot = Image.new('RGB', (1920, 1080), color='black')

        # Converter para Base64
        buffer = io.BytesIO()
        screenshot.save(buffer, format="PNG")
        img_str = base64.b64encode(buffer.getvalue()).decode("utf-8")
        
        return {
            "sucesso": True,
            "base64": img_str,
            "formato": "png",
            "tamanho": screenshot.size, # (width, height)
            "resolucao": {"largura": screenshot.width, "altura": screenshot.height}
        }
    except Exception as e:
        logger.error(f"Erro na captura de tela: {e}")
        return {"sucesso": False, "erro": str(e)}

def verificar_elemento_tela(caminho_imagem: str, confianca: float = 0.8) -> Dict[str, Any]:
    """
    Verifica se uma imagem de referência existe na tela atual.
    Útil para saber se uma janela abriu ou se um botão apareceu.
    
    Args:
        caminho_imagem: Path para o arquivo de imagem template.
        confianca: Nível de similaridade exigido (0.0 a 1.0).
    """
    if not HAS_GUI:
        return {"encontrado": False, "mensagem": "Ambiente sem GUI"}

    try:
        # locateOnScreen retorna Box(left, top, width, height) ou None
        posicao = pyautogui.locateOnScreen(caminho_imagem, confidence=confianca)
        
        if posicao:
            return {
                "encontrado": True,
                "posicao": {"x": posicao.left, "y": posicao.top},
                "centro": {"x": posicao.left + posicao.width//2, "y": posicao.top + posicao.height//2}
            }
        return {"encontrado": False}
    except Exception as e:
        return {"encontrado": False, "erro": str(e)}
