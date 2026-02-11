"""
Ponto de Entrada do Agente RPA.
Use este arquivo para iniciar seus robôs.
"""
import sys
from pathlib import Path
from core.orchestrator import Orchestrator
from core.config import Config

def main():
    print("Inicializando Agent IA - Visual RPA System")
    print("---------------------------------------------")
    
    try:
        agent = Orchestrator()
        
        if len(sys.argv) > 1:
            # Pega o argumento (ex: "notas" ou "abra o chrome")
            argumento = " ".join(sys.argv[1:])
            
            # Verifica se existe uma PASTA com esse nome em knowledge/
            caminho_processo = Config.KNOWLEDGE_DIR / argumento
            
            if caminho_processo.exists() and caminho_processo.is_dir():
                print(f"📂 Pasta '{argumento}' encontrada em knowledge/")
                print(f"🚀 Iniciando processo estruturado: {argumento}")
                agent.executar_processo(argumento)
            else:
                print(f"🗣️ Nenhuma pasta encontrada para '{argumento}'")
                print(f"🧠 Executando como instrução livre...")
                agent.executar_instrucao_livre(argumento)
                
        else:
            # Modo Interativo / Demo
            print("\nNenhum argumento passado. Executando modo de demonstração.")
            print("Tentando executar processo 'exemplo_login' se existir...")
            
            try:
                agent.executar_processo("exemplo_login")
            except Exception as e:
                print(f"\n💡 Dica: Crie uma pasta 'knowledge/exemplo_login' com screenshots para testar.")
                print(f"Erro: {e}")
                
            print("\nVocê também pode rodar: python main.py 'Abra o bloco de notas'")

    except KeyboardInterrupt:
        print("\n🛑 Execução interrompida pelo usuário.")
    except Exception as e:
        print(f"\n❌ Erro fatal: {e}")

if __name__ == "__main__":
    main()
