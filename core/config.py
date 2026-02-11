import os
from pathlib import Path
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

class Config:
    """Centraliza configurações do sistema seguindo 12-Factor App"""
    
    # Caminhos Base
    BASE_DIR = Path(__file__).parent.parent
    KNOWLEDGE_DIR = BASE_DIR / "knowledge"
    LOGS_DIR = BASE_DIR / "logs"
    CREDENTIALS_PATH = BASE_DIR / "key_gemini.json"

    # Google Cloud / Gemini
    PROJECT_ID = "gen-lang-client-0426566045" # Extraído do seu JSON
    LOCATION = "global"
    MODEL_NAME = "gemini-2.5-computer-use-preview-10-2025" # Modelo solicitado pelo usuário
    
    # Config Monitor
    MONITOR_CONFIG_PATH = BASE_DIR / "config_monitores.json"
    
    # Configurações de Retry/Timeouts
    DEFAULT_TIMEOUT = 30
    MAX_RETRIES = 3

    @classmethod
    def get_monitor_config(cls) -> dict:
        """Lê a configuração do monitor selecionado."""
        if cls.MONITOR_CONFIG_PATH.exists():
            try:
                import json
                with open(cls.MONITOR_CONFIG_PATH, "r") as f:
                    data = json.load(f)
                    return data.get("monitor_selecionado", {})
            except Exception:
                pass
        return {}

    @classmethod
    def setup_google_credentials(cls):
        """Configura credenciais para o ambiente atual"""
        if cls.CREDENTIALS_PATH.exists():
            os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = str(cls.CREDENTIALS_PATH)
            os.environ["GOOGLE_CLOUD_PROJECT"] = cls.PROJECT_ID
        else:
            raise FileNotFoundError(f"Arquivo de credenciais não encontrado em: {cls.CREDENTIALS_PATH}")

# Executar setup ao importar
Config.setup_google_credentials()
