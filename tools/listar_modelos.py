"""
Ferramenta para listar modelos do Vertex AI Model Garden (Dinâmico).
Usa a API v1beta1 (onde ListPublisherModelsRequest está disponível).
"""
import sys
import os
from pathlib import Path

# Adiciona a raiz do projeto ao path
ROOT_DIR = Path(__file__).parent.parent
sys.path.append(str(ROOT_DIR))

from core.config import Config
# MUDANÇA CRÍTICA: Importar da versão beta onde ListPublisherModelsRequest existe
from google.cloud import aiplatform_v1beta1

# Cores
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"
BOLD = "\033[1m"

def main():
    print(f"\n{CYAN}📡 Conectando ao Google Cloud Vertex AI...{RESET}")
    print(f"   Projeto: {BOLD}{Config.PROJECT_ID}{RESET}")
    print(f"   Região:  {BOLD}{Config.LOCATION}{RESET}")
    print("-" * 60)
    
    # Cliente para a região específica
    client_options = {"api_endpoint": f"{Config.LOCATION}-aiplatform.googleapis.com"}
    
    try:
        # MUDANÇA: Usar cliente da versão beta
        client = aiplatform_v1beta1.ModelGardenServiceClient(client_options=client_options)
        
        # Listar modelos do publisher 'google'
        parent = "publishers/google"
        print(f"   Consultando catálogo em: {parent}...\n")
        
        # MUDANÇA: Usar request da versão beta
        request = aiplatform_v1beta1.ListPublisherModelsRequest(
            parent=parent,
            # Parâmetros opcionais úteis:
            # page_size=100,        # Máximo de resultados por página
            # filter="",            # Filtrar por labels, etc.
            # order_by="update_time desc"  # Ordenar por data
        )
        
        # Faz a requisição paginada
        page_result = client.list_publisher_models(request=request)
        
        count = 0
        print(f"{GREEN}✅ MODELOS DISPONÍVEIS (Vindos da API):{RESET}\n")
        
        for model in page_result:
            # O nome completo é tipo: publishers/google/models/gemini-1.5-pro-001
            full_name = model.name
            model_id = full_name.split('/')[-1]
            
            # Filtro visual: Destacar Geminis
            if "gemini" in model_id.lower():
                prefix = "✨"
                color = GREEN
            elif "claude" in model_id.lower():
                prefix = "🤖"
                color = CYAN
            else:
                prefix = "🔹"
                color = RESET
            
            # Verifica se é o modelo selecionado no config
            status = ""
            if model_id == Config.MODEL_NAME:
                status = f"{YELLOW} <--- EM USO{RESET}"
            
            print(f" {prefix} {color}{model_id:<45}{RESET} {status}")
            count += 1
            
        print("-" * 60)
        print(f"Total de modelos encontrados: {count}")
        
        # Dica sobre paginação se houver muitos resultados
        if count >= 100:
            print(f"\n{YELLOW}💡 Dica: Mostrando apenas primeiros 100 resultados.")
            print(f"   Para ver mais, use o parâmetro 'page_size' na requisição.{RESET}")

    except Exception as e:
        print(f"\n{YELLOW}❌ ERRO DE API:{RESET}")
        print(f"   {e}")
        print(f"\n   Causas comuns:")
        print(f"   1. API 'Vertex AI API' não habilitada no console")
        print(f"   2. Credenciais do Google Cloud não configuradas")
        print(f"   3. Projeto '{Config.PROJECT_ID}' não existe ou sem acesso")
        print(f"\n   Soluções:")
        print(f"   • Execute: gcloud auth application-default login")
        print(f"   • Verifique: https://console.cloud.google.com/vertex-ai")
        print(f"   • Habilite a API Vertex AI no seu projeto")

if __name__ == "__main__":
    main()