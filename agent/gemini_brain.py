"""
Cérebro do Agente RPA usando Google Cloud Vertex AI.
"""
import logging
import traceback
from typing import Dict, Any, List, Optional

# Importando SDK oficial do Vertex AI
import vertexai
from vertexai.generative_models import (
    GenerativeModel,
    GenerationConfig,
    Part,
    Tool,
    FunctionDeclaration
)

from core.config import Config

logger = logging.getLogger(__name__)

class GeminiBrain:
    """
    Controlador da inteligência artificial usando Vertex AI.
    """
    
    def __init__(self, function_registry, knowledge_base):
        self.registry = function_registry
        self.knowledge = knowledge_base
        
        try:
            # Inicializa Vertex AI com o projeto e localização definidos na config
            vertexai.init(
                project=Config.PROJECT_ID,
                location=Config.LOCATION
            )
            
            self.model = GenerativeModel(
                model_name=Config.MODEL_NAME,
                system_instruction=self._get_system_instruction()
            )
            logger.info(f"Cérebro inicializado com Vertex AI: {Config.MODEL_NAME}")
            
        except Exception as e:
            logger.critical(f"Falha ao inicializar Vertex AI: {e}")
            logger.debug(traceback.format_exc())
            raise

    def processar_com_conhecimento(
        self,
        screenshot_atual: bytes,
        processo: str,
        passo_atual: str,
        resolucao: Optional[Dict[str, int]] = None,
        monitor_config: Optional[Dict[str, Any]] = None,
        janela_focada: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Analisa a situação atual comparando com o conhecimento base."""
        
        # Carregar dados
        dados_passo = self.knowledge.get_passo(processo, passo_atual)
        ref_image_bytes = dados_passo.get("imagem")
        instrucoes = dados_passo.get("texto")
        
        prompt = self._build_prompt(processo, passo_atual, instrucoes, resolucao, monitor_config, janela_focada)
        
        contents = []
        
        # 1. Imagem Referência
        if ref_image_bytes:
            contents.append(Part.from_data(data=ref_image_bytes, mime_type="image/png"))
            contents.append("SCREENSHOT DE REFERENCIA (Objetivo)")
            
        # 2. Imagem Atual
        contents.append(Part.from_data(data=screenshot_atual, mime_type="image/png"))
        contents.append("SCREENSHOT ATUAL (Estado real)")
        
        # 3. Prompt
        contents.append(prompt)
        
        # Ferramentas
        tools = self._get_tools()

        try:
            response = self.model.generate_content(
                contents,
                generation_config=GenerationConfig(temperature=0.1),
                tools=tools
            )
            return self._process_response(response)
        except Exception as e:
            logger.error(f"Erro na chamada ao Vertex AI: {e}")
            logger.debug(traceback.format_exc())
            return {"acoes": [], "observacoes": f"Erro: {str(e)}", "erro": True}

    def executar_com_instrucao(
        self, 
        screenshot_atual: bytes, 
        instrucao: str, 
        resolucao: Optional[Dict[str, int]] = None,
        monitor_config: Optional[Dict[str, Any]] = None,
        janela_focada: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Executa instrução livre."""
        prompt_tecnico = self._build_technical_header(resolucao, monitor_config, janela_focada)
        
        contents = [
            Part.from_data(data=screenshot_atual, mime_type="image/png"),
            f"{prompt_tecnico}\n\nINSTRUCAO: {instrucao}"
        ]
        
        tools = self._get_tools()

        try:
            response = self.model.generate_content(
                contents,
                generation_config=GenerationConfig(temperature=0.1),
                tools=tools
            )
            return self._process_response(response)
        except Exception as e:
            logger.error(f"Erro na instrução livre: {e}")
            logger.debug(traceback.format_exc())
            return {"acoes": [], "observacoes": f"Erro: {str(e)}", "erro": True}

    def _get_tools(self) -> List[Tool]:
        """Converte o registro de funções para o formato do Vertex AI."""
        declarations = []
        
        for schema in self.registry.get_all_declarations():
            # Vertex AI exige FunctionDeclaration objects
            # O schema vem como dict do nosso registry
            
            # Converte os tipos do JSON Schema para tipos simples se necessário
            # Mas o Vertex SDK espera um dicionário na propriedade parameters
            
            f_decl = FunctionDeclaration(
                name=schema["name"],
                description=schema["description"],
                parameters=schema["parameters"]
            )
            declarations.append(f_decl)
            
        if not declarations:
            return []
            
        return [Tool(function_declarations=declarations)]

    def _process_response(self, response) -> Dict[str, Any]:
        """Extrai chamadas de função da resposta do Vertex AI."""
        result = {
            "acoes": [],
            "observacoes": "",
            "erro": False
        }
        
        try:
            candidates = response.candidates
            if not candidates:
                logger.error(f"⚠️ RESPOSTA VAZIA DO GEMINI! Possível bloqueio de segurança ou erro interno. Raw: {response}")
                result["erro"] = True
                result["observacoes"] = "Erro: O modelo recusou responder (Bloqueio de Segurança ou Falha Interna)."
                return result
                
            content = candidates[0].content
            finish_reason = candidates[0].finish_reason
            
            if finish_reason > 1: # 0=Unspecified, 1=Stop. Outros são erro/safety
                logger.warning(f"⚠️ Finish Reason suspeito: {finish_reason} (Safety/Recitation/Other)")

            for part in content.parts:
                if part.function_call:
                    # Vertex AI retorna function_call como objeto, args como dict
                    result["acoes"].append({
                        "funcao": part.function_call.name,
                        "parametros": dict(part.function_call.args)
                    })
                elif part.text:
                    result["observacoes"] += part.text + "\n"
                    
        except Exception as e:
            logger.error(f"Erro processando resposta: {e}")
            result["erro"] = True
            
        return result

    def _build_prompt(self, processo, passo, instrucoes, resolucao=None, monitor_config=None, janela_focada=None) -> str:
        header = self._build_technical_header(resolucao, monitor_config, janela_focada)
        return f"""
{header}

CONTEXTO: Processo '{processo}', passo '{passo}'.

INSTRUCOES DO USUARIO:
{instrucoes}

TAREFA:
1. Compare a IMAGEM ATUAL com a IMAGEM DE REFERENCIA.
2. Execute as acoes necessarias usando as ferramentas disponiveis.
"""

    def _build_technical_header(self, resolucao, monitor_config, janela_focada=None) -> str:
        """Constrói o cabeçalho técnico com contexto do monitor."""
        header = "[AMBIENTE TÉCNICO]\n"
        
        if janela_focada:
            header += f"🎯 MODO JANELA ATIVO: '{janela_focada['titulo_completo']}'\n"
            header += f"- Bounds: {janela_focada['bounds']}\n"
            header += "- COORDENADAS: Use valores RELATIVOS À JANELA (0,0 = topo esquerdo da janela).\n"
            header += "- O sistema fará a conversão para global automaticamente.\n"
        elif monitor_config:
            header += f"- Monitor Ativo: ID {monitor_config.get('id', 0)}\n"
            header += "- Coordenadas: RELATIVAS (0,0 é o topo esquerdo desta imagem)\n"
            
        if resolucao:
            header += f"- Resolução Visual da Imagem: {resolucao['largura']}x{resolucao['altura']} pixels\n"
            
        return header

    def _get_system_instruction(self) -> str:
        return """
Voce e um Agente RPA Visual de Alta Precisao.

REGRAS DE OURO:
1. JAMAIS assuma coordenadas padrao (ex: menu Arquivo no topo esquerdo).
2. Janelas podem estar MOVIDAS ou REDIMENSIONADAS. Use 'window.focar_janela'.
3. ABRIR PROGRAMAS: Use SEMPRE 'system.abrir_programa'. Ele garante nova janela isolada. NÃO use 'autoit_run' para abrir notepad/cmd.
4. AUTOIT INTERACTION: Use 'autoit_tool' para interagir: 'autoit_send' (atalhos), 'autoit_win_wait'.
5. ARQUIVOS: Para ler/escrever, use 'filesystem' DIRETAMENTE.
6. SEQUÊNCIA COMPLETA: Se o usuário pedir "Abra X e faça Y", gere TODAS as ações na lista: [abrir_programa, esperar, focar, digitar]. Não pare na metade.
7. SE FALHAR: Tente outra estrategia (ex: se autoit falhar, use system.abrir_programa).
8. DIGITAÇÃO SEGURA: Se precisar digitar texto longo (>20 chars) ou com simbolos (@, !, #), PREFIRA 'keyboard.colar_texto' (Ctrl+V).
"""
