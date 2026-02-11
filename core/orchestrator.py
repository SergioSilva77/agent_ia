"""
Orquestrador Principal do Sistema.
Coordena a interação entre Cérebro, Ações e Conhecimento.
"""
import time
import logging
import base64
from typing import Dict, Any, Optional

from actions import registry, mouse, keyboard, screen, validation, window, system, filesystem, autoit_tool
from agent import gemini_brain, knowledge_loader
from core.config import Config

# Configuração de Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(Config.LOGS_DIR / "agent.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# CORES ANSI
GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"

class Orchestrator:
    """
    Fachada principal para uso do sistema RPA.
    """
    
    def __init__(self):
        logger.info("Inicializando Orquestrador RPA...")
        self.janela_ativa = None
        
        # 1. Registrar Ferramentas (Actions)
        self.registry = registry.FunctionRegistry()
        self._register_default_actions()
        
        # 2. Carregar Conhecimento (Knowledge)
        self.knowledge = knowledge_loader.KnowledgeBase(Config.KNOWLEDGE_DIR)
        
        # 3. Inicializar Cérebro (Brain)
        self.brain = gemini_brain.GeminiBrain(
            function_registry=self.registry,
            knowledge_base=self.knowledge
        )
        logger.info("Sistema pronto para operar.")

    def _register_default_actions(self):
        """Registra os módulos de ação padrão."""
        self.registry.register_module(mouse)
        self.registry.register_module(keyboard)
        self.registry.register_module(screen)
        self.registry.register_module(validation)
        self.registry.register_module(window)
        self.registry.register_module(system)
        self.registry.register_module(filesystem)
        self.registry.register_module(autoit_tool)

    def executar_processo(self, nome_processo: str):
        """Executa um processo definido na base de conhecimento."""
        logger.info(f">>> INICIANDO PROCESSO: {nome_processo}")
        
        try:
            processo = self.knowledge.get_processo(nome_processo)
            passos = processo.get("passos", [])
            
            if not passos:
                logger.warning(f"Processo '{nome_processo}' não tem passos definidos.")
                return

            for i, passo in enumerate(passos):
                nome_passo = passo["nome"]
                logger.info(f"--- Passo {i+1}/{len(passos)}: {nome_passo} ---")
                
                # 1. Capturar estado atual
                estado_visual = screen.capturar_tela_atual()
                if not estado_visual.get("sucesso"):
                    logger.error("Falha crítica: Não foi possível capturar a tela.")
                    return

                # SALVAR DEBUG
                with open("debug_last_screen.png", "wb") as f:
                    f.write(base64.b64decode(estado_visual["base64"]))
                    
                screenshot_bytes = base64.b64decode(estado_visual["base64"])
                resolucao = estado_visual.get("resolucao")
                monitor_config = Config.get_monitor_config()
                
                # 2. Consultar o Cérebro
                decisao = self.brain.processar_com_conhecimento(
                    screenshot_atual=screenshot_bytes,
                    processo=nome_processo,
                    passo_atual=nome_passo,
                    resolucao=resolucao,
                    monitor_config=monitor_config,
                    janela_focada=self.janela_ativa
                )
                
                if decisao.get("erro"):
                    logger.error(f"Erro no pensamento do agente: {decisao.get('observacoes')}")
                    break
                
                # 3. Executar Ações
                self._executar_plano_acao(decisao["acoes"])
                
                # 4. Feedback
                if decisao.get("observacoes"):
                    texto = decisao['observacoes'].strip()
                    print(f"{GREEN}🤖 AGENTE: {texto}{RESET}")
                    logger.info(f"Pensamento: {texto}")
                
                time.sleep(1)

            logger.info(f"<<< PROCESSO {nome_processo} CONCLUIDO")

        except Exception as e:
            logger.critical(f"Falha na execução do processo: {e}", exc_info=True)

    def executar_instrucao_livre(self, instrucao: str):
        """Executa uma instrução em linguagem natural com até 3 tentativas de auto-correção."""
        logger.info(f">>> INSTRUÇÃO LIVRE: {instrucao}")
        
        historico_erros = ""
        max_tentativas = 3
        
        for tentativa in range(1, max_tentativas + 1):
            if tentativa > 1:
                logger.warning(f"🔄 Tentativa {tentativa}/{max_tentativas} de recuperação...")
            
            # 1. Capturar Tela
            estado_visual = screen.capturar_tela_atual()
            if not estado_visual.get("sucesso"): return
            
            # SALVAR DEBUG
            with open("debug_last_screen.png", "wb") as f:
                f.write(base64.b64decode(estado_visual["base64"]))
                
            screenshot_bytes = base64.b64decode(estado_visual["base64"])
            resolucao = estado_visual.get("resolucao")
            monitor_config = Config.get_monitor_config()
            
            # 2. Consultar Cérebro (com histórico de erros se houver)
            prompt_ajustado = instrucao
            if historico_erros:
                prompt_ajustado += f"\n\n[HISTÓRICO DE FALHAS ANTERIORES - EVITE REPETIR]:\n{historico_erros}"

            decisao = self.brain.executar_com_instrucao(
                screenshot_atual=screenshot_bytes,
                instrucao=prompt_ajustado,
                resolucao=resolucao,
                monitor_config=monitor_config,
                janela_focada=self.janela_ativa
            )
            
            # 3. Executar e coletar resultados
            resultados = self._executar_plano_acao(decisao["acoes"])
            
            # 4. Verificar Sucesso
            erros = [r for r in resultados if not r.get("sucesso", False)]
            
            # Feedback Visual
            if decisao.get("observacoes"):
                texto = decisao['observacoes'].strip()
                print(f"{GREEN}🤖 AGENTE: {texto}{RESET}")

            if not erros:
                logger.info(f"Sucesso na tentativa {tentativa}!")
                break
            else:
                # 5. Aprender com o erro
                msg_erro = f"Tentativa {tentativa} falhou. Erros: {erros}"
                logger.error(msg_erro)
                historico_erros += f"- {msg_erro}\n"
                time.sleep(1)

    def _executar_plano_acao(self, acoes: list) -> list:
        """Executa uma lista sequencial de function calls."""
        resultados = []
        
        if not acoes:
            logger.info("Nenhuma ação física necessária neste passo.")
            return []

        for acao in acoes:
            nome_func = acao["funcao"]
            params = acao["parametros"]
            
            # Print Bonito
            print(f"{YELLOW}🔧 AÇÃO: {nome_func}({params}){RESET}")
            
            # INTERCEPTAR FOCUS
            if nome_func == "focar_janela":
                resultado = window.focar_janela(**params)
                self.janela_ativa = resultado if resultado.get("sucesso") else None
                resultados.append(resultado)
                continue

            # INTERCEPTAR CLIQUES (MATEMÁTICA DE JANELA)
            if self.janela_ativa and "x" in params and "y" in params:
                bounds = self.janela_ativa["bounds"]
                params["x"] += bounds["left"]
                params["y"] += bounds["top"]
                logger.info(f"Coord Local->Global: ({params['x']},{params['y']})")

            logger.info(f"Executando: {nome_func}({params})")
            
            funcao = self.registry.get_function(nome_func)
            if funcao:
                try:
                    res = funcao(**params)
                    logger.debug(f"Resultado: {res}")
                    resultados.append(res)
                except Exception as e:
                    erro_msg = f"Erro ao executar {nome_func}: {e}"
                    logger.error(erro_msg)
                    resultados.append({"sucesso": False, "erro": erro_msg})
            else:
                msg = f"Função '{nome_func}' não encontrada!"
                logger.error(msg)
                resultados.append({"sucesso": False, "erro": msg})
            
            time.sleep(0.5) 
            
        return resultados
