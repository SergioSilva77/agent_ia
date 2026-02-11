# 🤖 ESPECIFICAÇÃO COMPLETA - Sistema Agêntico com Gemini Function Calling

> **Missão**: Criar um agente autônomo que aprende processos através de screenshots anotados e executa ações chamando funções Python pré-definidas de forma inteligente e organizada.

---

## 🎯 VISÃO GERAL

### O Que É Este Sistema

Um **agente visual** que:
1. **Aprende** observando screenshots com anotações (círculos vermelhos, setas, textos explicativos)
2. **Decide** qual ação tomar baseado no que vê na tela atual
3. **Executa** chamando suas funções Python através de Function Calling
4. **Se adapta** tomando decisões inteligentes quando encontra situações inesperadas

### Como Funciona na Prática

```
┌──────────────────────────────────────────────────────────────┐
│  VOCÊ (Humano)                                               │
│  ├─ Tira screenshots do sistema                              │
│  ├─ Circula em vermelho onde clicar                          │
│  ├─ Anota em texto o que fazer                               │
│  └─ Salva com nome descritivo                                │
└──────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌──────────────────────────────────────────────────────────────┐
│  BASE DE CONHECIMENTO                                        │
│  knowledge/                                                  │
│  ├─ login/                                                   │
│  │   ├─ 01_tela_inicial.png (screenshot anotado)            │
│  │   └─ 01_tela_inicial.md  (explicação em texto)           │
│  ├─ cadastro_cliente/                                        │
│  │   ├─ 01_abrir_menu.png                                   │
│  │   ├─ 01_abrir_menu.md                                    │
│  │   ├─ 02_preencher_form.png                               │
│  │   └─ 02_preencher_form.md                                │
│  └─ processos_completos.yaml                                │
└──────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌──────────────────────────────────────────────────────────────┐
│  GEMINI AGENTE (Cérebro)                                     │
│  ├─ Vê screenshot atual                                      │
│  ├─ Compara com base de conhecimento                         │
│  ├─ Decide qual função chamar                                │
│  └─ Chama function_calling com parâmetros corretos           │
└──────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌──────────────────────────────────────────────────────────────┐
│  SUAS FUNÇÕES PYTHON (Ações)                                │
│  actions/                                                    │
│  ├─ mouse.py       → clicar(), mover(), arrastar()          │
│  ├─ keyboard.py    → digitar(), pressionar_tecla()          │
│  ├─ screen.py      → capturar_tela(), esperar_elemento()    │
│  ├─ validation.py  → verificar_popup(), obter_texto()       │
│  └─ custom.py      → suas_funcoes_especificas()             │
└──────────────────────────────────────────────────────────────┘
```

---

## 📁 ESTRUTURA DE PASTAS ORGANIZADA

```
rpa_gemini_agent/
│
├── 📂 knowledge/                    # Base de conhecimento visual
│   ├── 📂 login/
│   │   ├── 01_tela_inicial.png
│   │   ├── 01_tela_inicial.md
│   │   ├── 02_inserir_credenciais.png
│   │   └── 02_inserir_credenciais.md
│   │
│   ├── 📂 cadastro_cliente/
│   │   ├── 01_abrir_menu.png
│   │   ├── 01_abrir_menu.md
│   │   ├── 02_clicar_novo.png
│   │   ├── 02_clicar_novo.md
│   │   ├── 03_preencher_dados.png
│   │   └── 03_preencher_dados.md
│   │
│   ├── 📂 popups_erros/
│   │   ├── popup_confirmacao.png
│   │   ├── popup_confirmacao.md
│   │   ├── erro_conexao.png
│   │   └── erro_conexao.md
│   │
│   └── processos.yaml              # Índice de processos
│
├── 📂 actions/                     # Suas funções executáveis
│   ├── __init__.py
│   ├── mouse.py                   # Ações de mouse
│   ├── keyboard.py                # Ações de teclado
│   ├── screen.py                  # Captura e análise de tela
│   ├── validation.py              # Validações e verificações
│   └── registry.py                # Registro automático de funções
│
├── 📂 agent/                       # Cérebro do agente
│   ├── __init__.py
│   ├── gemini_brain.py            # Integração com Gemini
│   ├── knowledge_loader.py        # Carrega base de conhecimento
│   └── decision_engine.py         # Motor de decisões
│
├── 📂 core/                        # Orquestração
│   ├── __init__.py
│   ├── orchestrator.py            # Coordenador principal
│   └── config.py                  # Configurações
│
├── 📂 logs/                        # Logs de execução
│   └── .gitkeep
│
├── 📄 .env.example                 # Configurações de exemplo
├── 📄 requirements.txt             # Dependências
├── 📄 main.py                      # Ponto de entrada
└── 📄 README.md                    # Documentação
```

---

## 🎨 FORMATO DA BASE DE CONHECIMENTO

### Screenshot Anotado (PNG)

```
┌─────────────────────────────────────────┐
│  [Screenshot do SGU.exe]                │
│                                         │
│     ⭕ ← Círculo vermelho no campo     │
│         onde deve clicar                │
│                                         │
│     ➡️  ← Seta indicando próximo passo │
│                                         │
│     💬 "Preencher com nome do cliente" │
│                                         │
└─────────────────────────────────────────┘
```

### Explicação em Texto (MD)

```markdown
# 01 - Tela Inicial do Login

## Contexto
Esta é a primeira tela que aparece ao abrir o SGU.exe.

## O Que Fazer
1. Esperar a tela carregar completamente (logo da empresa visível)
2. Clicar no campo "Usuário" (circulado em vermelho)
3. Digitar o username
4. Pressionar TAB
5. Digitar a senha
6. Clicar no botão "Entrar" (retângulo verde)

## Funções a Chamar
- `esperar_elemento_aparecer(timeout=10)` - Aguardar tela carregar
- `clicar_coordenada(x=450, y=320)` - Clicar no campo usuário
- `digitar_texto(texto=username)` - Preencher usuário
- `pressionar_tecla(tecla="tab")` - Ir para próximo campo
- `digitar_texto(texto=password, oculto=True)` - Preencher senha
- `clicar_coordenada(x=450, y=420)` - Clicar em Entrar

## Validações
- Se aparecer mensagem "Usuário ou senha inválidos", chamar `lidar_com_erro_login()`
- Se aparecer popup de manutenção, chamar `verificar_popup_manutencao()`

## Próximo Passo
Após clicar em Entrar, ir para `dashboard/01_verificar_carregamento.png`
```

### Índice de Processos (YAML)

```yaml
# knowledge/processos.yaml

processos:
  - nome: "login_completo"
    descricao: "Processo completo de login no sistema"
    passos:
      - pasta: "login"
        arquivo: "01_tela_inicial"
      - pasta: "login"
        arquivo: "02_inserir_credenciais"
      - pasta: "login"
        arquivo: "03_validar_acesso"
    
  - nome: "cadastrar_cliente"
    descricao: "Cadastro de novo cliente"
    passos:
      - pasta: "cadastro_cliente"
        arquivo: "01_abrir_menu"
      - pasta: "cadastro_cliente"
        arquivo: "02_clicar_novo"
      - pasta: "cadastro_cliente"
        arquivo: "03_preencher_dados"
      - pasta: "cadastro_cliente"
        arquivo: "04_salvar"

funcoes_globais:
  validacao:
    - verificar_popup
    - obter_mensagem_erro
    - capturar_tela_atual
  
  navegacao:
    - voltar_menu_principal
    - fechar_janela_atual
```

---

## 🔧 SUAS FUNÇÕES PYTHON (actions/)

### mouse.py - Ações de Mouse

```python
"""
Módulo de ações de mouse.
Todas as funções aqui serão automaticamente registradas para o Gemini usar.
"""

def clicar_coordenada(x: int, y: int, botao: str = "esquerdo") -> dict:
    """
    Clica em uma coordenada específica da tela.
    
    Args:
        x: Posição X em pixels
        y: Posição Y em pixels
        botao: "esquerdo", "direito" ou "meio"
        
    Returns:
        {"sucesso": bool, "mensagem": str}
    """
    pass

def clicar_imagem(caminho_imagem: str, confianca: float = 0.8) -> dict:
    """
    Busca uma imagem na tela e clica nela.
    
    Args:
        caminho_imagem: Caminho para a imagem de referência
        confianca: Nível de confiança (0.0 a 1.0)
        
    Returns:
        {"sucesso": bool, "coordenadas": [x, y], "mensagem": str}
    """
    pass

def arrastar(x_inicial: int, y_inicial: int, x_final: int, y_final: int) -> dict:
    """
    Arrasta o mouse de um ponto a outro.
    """
    pass
```

### keyboard.py - Ações de Teclado

```python
"""
Módulo de ações de teclado.
"""

def digitar_texto(texto: str, intervalo: float = 0.05, oculto: bool = False) -> dict:
    """
    Digita um texto.
    
    Args:
        texto: Texto a ser digitado
        intervalo: Intervalo entre teclas (segundos)
        oculto: Se True, não loga o texto (para senhas)
        
    Returns:
        {"sucesso": bool, "caracteres_digitados": int}
    """
    pass

def pressionar_tecla(tecla: str) -> dict:
    """
    Pressiona uma tecla específica.
    
    Args:
        tecla: Nome da tecla (enter, tab, esc, f1, etc)
        
    Returns:
        {"sucesso": bool}
    """
    pass

def atalho(teclas: list) -> dict:
    """
    Pressiona combinação de teclas.
    
    Args:
        teclas: Lista de teclas (ex: ["ctrl", "c"])
        
    Returns:
        {"sucesso": bool}
    """
    pass
```

### screen.py - Captura e Análise de Tela

```python
"""
Módulo de captura e análise de tela.
"""

def capturar_tela_atual() -> dict:
    """
    Captura screenshot da tela atual.
    
    Returns:
        {
            "sucesso": bool,
            "caminho": str,  # Caminho onde foi salvo
            "base64": str    # Imagem em base64 para enviar ao Gemini
        }
    """
    pass

def esperar_elemento_aparecer(caminho_imagem: str, timeout: int = 10) -> dict:
    """
    Aguarda até que um elemento apareça na tela.
    
    Args:
        caminho_imagem: Imagem de referência do elemento
        timeout: Tempo máximo de espera (segundos)
        
    Returns:
        {
            "sucesso": bool,
            "encontrado": bool,
            "coordenadas": [x, y],
            "tempo_espera": float
        }
    """
    pass

def esperar_elemento_desaparecer(caminho_imagem: str, timeout: int = 10) -> dict:
    """
    Aguarda até que um elemento desapareça da tela.
    """
    pass

def obter_texto_regiao(x: int, y: int, largura: int, altura: int) -> dict:
    """
    Extrai texto de uma região específica usando OCR.
    
    Args:
        x, y: Coordenadas do canto superior esquerdo
        largura, altura: Dimensões da região
        
    Returns:
        {
            "sucesso": bool,
            "texto": str,
            "confianca": float
        }
    """
    pass
```

### validation.py - Validações

```python
"""
Módulo de validações e verificações.
"""

def verificar_popup() -> dict:
    """
    Verifica se há algum popup aberto na tela.
    
    Returns:
        {
            "popup_detectado": bool,
            "tipo": str,  # "confirmacao", "erro", "aviso", "informacao"
            "mensagem": str,
            "botoes": list  # Botões disponíveis detectados
        }
    """
    pass

def obter_mensagem_erro() -> dict:
    """
    Captura mensagem de erro visível na tela.
    
    Returns:
        {
            "erro_detectado": bool,
            "mensagem": str,
            "tipo_erro": str  # "validacao", "sistema", "conexao"
        }
    """
    pass

def verificar_tela_atual(telas_esperadas: list) -> dict:
    """
    Verifica qual tela está atualmente aberta.
    
    Args:
        telas_esperadas: Lista de nomes de telas possíveis
        
    Returns:
        {
            "tela_atual": str,
            "confianca": float,
            "estado": str  # "normal", "carregando", "erro"
        }
    """
    pass
```

### registry.py - Registro Automático

```python
"""
Sistema de registro automático de funções para o Gemini.
"""

import inspect
from typing import Dict, Callable

class FunctionRegistry:
    """Registra automaticamente todas as funções para function calling"""
    
    def __init__(self):
        self.functions: Dict[str, Callable] = {}
        self.declarations: list = []
    
    def register_module(self, module):
        """
        Registra todas as funções de um módulo automaticamente.
        
        Extrai docstring para criar a declaration do Gemini.
        """
        for name, func in inspect.getmembers(module, inspect.isfunction):
            if name.startswith('_'):
                continue  # Ignora funções privadas
            
            self.functions[name] = func
            self.declarations.append(
                self._create_declaration(name, func)
            )
    
    def _create_declaration(self, name: str, func: Callable) -> dict:
        """
        Cria a declaração de função para o Gemini baseado na assinatura e docstring.
        """
        sig = inspect.signature(func)
        doc = inspect.getdoc(func) or ""
        
        # Extrair descrição e parâmetros do docstring
        # ... implementação
        
        return {
            "name": name,
            "description": doc.split('\n')[0],  # Primeira linha
            "parameters": {
                "type": "object",
                "properties": self._extract_parameters(sig, doc),
                "required": self._extract_required(sig)
            }
        }
    
    def get_function(self, name: str) -> Callable:
        """Retorna função pelo nome"""
        return self.functions.get(name)
    
    def get_all_declarations(self) -> list:
        """Retorna todas as declarations para o Gemini"""
        return self.declarations
```

---

## 🧠 GEMINI BRAIN (agent/gemini_brain.py)

```python
"""
Cérebro do agente - integração com Gemini.
"""

from google import genai
from google.genai import types
import os

class GeminiBrain:
    """
    Cérebro do agente que toma decisões baseado em screenshots.
    """
    
    def __init__(self, function_registry, knowledge_base):
        self.client = genai.Client(
            vertexai=True,
            project=os.getenv("GOOGLE_CLOUD_PROJECT"),
            location="us-central1"
        )
        self.registry = function_registry
        self.knowledge = knowledge_base
        self.conversation_history = []
    
    def processar_com_conhecimento(
        self,
        screenshot_atual: bytes,
        processo: str,
        passo_atual: str = None
    ) -> dict:
        """
        Processa um passo do processo usando o conhecimento visual.
        
        Args:
            screenshot_atual: Screenshot atual em bytes
            processo: Nome do processo (ex: "login_completo")
            passo_atual: Nome do passo específico (opcional)
            
        Returns:
            {
                "acoes": list,  # Lista de function calls a executar
                "proximo_passo": str,
                "observacoes": str
            }
        """
        # Carregar conhecimento relevante
        conhecimento = self.knowledge.get_processo(processo)
        
        if passo_atual:
            passo_info = self.knowledge.get_passo(processo, passo_atual)
            screenshot_referencia = passo_info["imagem"]
            instrucoes = passo_info["texto"]
        else:
            # Gemini decide qual passo estamos
            screenshot_referencia = None
            instrucoes = conhecimento["descricao"]
        
        # Construir prompt
        prompt = self._build_prompt(
            processo=processo,
            conhecimento=conhecimento,
            instrucoes=instrucoes
        )
        
        # Preparar conteúdo para o Gemini
        contents = []
        
        # Se temos screenshot de referência, incluir
        if screenshot_referencia:
            contents.append(
                types.Part.from_bytes(
                    data=screenshot_referencia,
                    mime_type="image/png"
                )
            )
            contents.append("☝️ SCREENSHOT DE REFERÊNCIA (como deveria estar)")
        
        # Screenshot atual
        contents.append(
            types.Part.from_bytes(
                data=screenshot_atual,
                mime_type="image/png"
            )
        )
        contents.append("☝️ SCREENSHOT ATUAL (estado real agora)")
        
        # Instruções
        contents.append(prompt)
        
        # Chamar Gemini
        response = self.client.models.generate_content(
            model="gemini-2.5-pro",
            contents=contents,
            config=types.GenerateContentConfig(
                tools=[{
                    "function_declarations": self.registry.get_all_declarations()
                }],
                temperature=0.1,  # Baixa para ser determinístico
                system_instruction=self._get_system_instruction()
            )
        )
        
        return self._process_response(response)
    
    def _build_prompt(self, processo, conhecimento, instrucoes) -> str:
        """Constrói o prompt para o Gemini"""
        return f"""
# MISSÃO ATUAL

Você está executando o processo: **{processo}**

## Conhecimento do Processo

{conhecimento}

## Instruções para Este Passo

{instrucoes}

---

# SUA TAREFA

1. **ANALISE** os dois screenshots:
   - Screenshot de REFERÊNCIA: mostra como deve estar
   - Screenshot ATUAL: mostra como está agora

2. **COMPARE** a tela atual com a referência:
   - A tela está como esperado?
   - Há algum popup inesperado?
   - Há mensagens de erro?
   - Todos os elementos esperados estão visíveis?

3. **DECIDA** quais funções chamar:
   - Siga as instruções fornecidas
   - Se algo estiver diferente, adapte-se
   - Chame funções de validação se necessário
   - Se houver erro, chame funções de recuperação

4. **EXECUTE** através de function calling:
   - Chame as funções na ordem correta
   - Passe os parâmetros adequados
   - Aguarde confirmação antes de prosseguir

## Regras Importantes

- ✅ SEMPRE verifique popups antes de ações críticas
- ✅ Se não tiver certeza, capture mais informações
- ✅ Prefira múltiplas validações a assumir
- ✅ Documente suas observações
- ❌ NUNCA assuma que algo funcionou sem verificar
- ❌ NUNCA pule validações importantes

Qual(is) função(ões) você precisa chamar agora?
"""
    
    def _get_system_instruction(self) -> str:
        """Instrução de sistema para o Gemini"""
        return """
Você é um agente RPA visual especializado.

Seu trabalho é:
1. Observar screenshots
2. Comparar com exemplos de referência
3. Tomar decisões inteligentes
4. Executar ações chamando funções Python

Características importantes:
- Você é METÓDICO: um passo de cada vez
- Você é CUIDADOSO: sempre valida antes de prosseguir
- Você é ADAPTÁVEL: lida com situações inesperadas
- Você é TRANSPARENTE: explica suas decisões

Quando encontrar algo inesperado:
1. Capture mais informações (screenshot, texto, etc)
2. Analise o que mudou
3. Decida a melhor estratégia
4. Documente a exceção

Você tem acesso a todas as funções registradas.
Use-as sabiamente.
"""
    
    def _process_response(self, response) -> dict:
        """Processa resposta do Gemini"""
        result = {
            "acoes": [],
            "proximo_passo": None,
            "observacoes": ""
        }
        
        for part in response.candidates[0].content.parts:
            if hasattr(part, 'function_call'):
                result["acoes"].append({
                    "funcao": part.function_call.name,
                    "parametros": dict(part.function_call.args)
                })
            elif hasattr(part, 'text'):
                result["observacoes"] += part.text
        
        return result
    
    def executar_com_prompt_humano(
        self,
        screenshot_atual: bytes,
        instrucao_humana: str
    ) -> dict:
        """
        Executa baseado em instrução direta do humano.
        
        Exemplo:
            "Clique no botão verde de salvar e depois verifique se apareceu mensagem de sucesso"
        """
        response = self.client.models.generate_content(
            model="gemini-2.5-pro",
            contents=[
                types.Part.from_bytes(screenshot_atual, mime_type="image/png"),
                f"""
Veja este screenshot e execute:

{instrucao_humana}

Chame as funções necessárias para executar essa instrução.
Se precisar de mais informações, chame funções de verificação primeiro.
"""
            ],
            config=types.GenerateContentConfig(
                tools=[{
                    "function_declarations": self.registry.get_all_declarations()
                }],
                temperature=0.1
            )
        )
        
        return self._process_response(response)
```

---

## 🎮 ORQUESTRADOR (core/orchestrator.py)

```python
"""
Orquestrador principal - coordena tudo.
"""

import time
from actions import registry
from agent import gemini_brain, knowledge_loader

class Orchestrator:
    """
    Coordena a execução completa do agente.
    """
    
    def __init__(self):
        # Registrar todas as funções
        self.registry = registry.FunctionRegistry()
        self._register_all_actions()
        
        # Carregar base de conhecimento
        self.knowledge = knowledge_loader.KnowledgeBase("knowledge/")
        
        # Inicializar cérebro
        self.brain = gemini_brain.GeminiBrain(
            function_registry=self.registry,
            knowledge_base=self.knowledge
        )
        
        self.logger = self._setup_logger()
    
    def _register_all_actions(self):
        """Registra todas as funções automaticamente"""
        from actions import mouse, keyboard, screen, validation
        
        self.registry.register_module(mouse)
        self.registry.register_module(keyboard)
        self.registry.register_module(screen)
        self.registry.register_module(validation)
    
    def executar_processo(self, nome_processo: str):
        """
        Executa um processo completo.
        
        Args:
            nome_processo: Nome do processo (ex: "login_completo")
        """
        self.logger.info(f"Iniciando processo: {nome_processo}")
        
        processo = self.knowledge.get_processo(nome_processo)
        passos = processo["passos"]
        
        for idx, passo in enumerate(passos):
            self.logger.info(f"Passo {idx + 1}/{len(passos)}: {passo['nome']}")
            
            # Capturar tela atual
            screenshot = self._capturar_tela()
            
            # Gemini decide o que fazer
            decisao = self.brain.processar_com_conhecimento(
                screenshot_atual=screenshot,
                processo=nome_processo,
                passo_atual=passo["nome"]
            )
            
            # Executar ações decididas
            for acao in decisao["acoes"]:
                self._executar_acao(acao)
            
            # Log
            self.logger.info(f"Observações: {decisao['observacoes']}")
        
        self.logger.info(f"Processo {nome_processo} concluído!")
    
    def executar_com_instrucao(self, instrucao: str):
        """
        Executa baseado em instrução direta do humano.
        
        Exemplo:
            orch.executar_com_instrucao("Abra o menu de clientes e cadastre um novo")
        """
        self.logger.info(f"Executando instrução: {instrucao}")
        
        screenshot = self._capturar_tela()
        
        decisao = self.brain.executar_com_prompt_humano(
            screenshot_atual=screenshot,
            instrucao_humana=instrucao
        )
        
        for acao in decisao["acoes"]:
            self._executar_acao(acao)
        
        return decisao
    
    def _executar_acao(self, acao: dict):
        """Executa uma ação"""
        funcao = self.registry.get_function(acao["funcao"])
        parametros = acao["parametros"]
        
        self.logger.debug(f"Executando: {acao['funcao']}({parametros})")
        
        resultado = funcao(**parametros)
        
        self.logger.debug(f"Resultado: {resultado}")
        
        time.sleep(0.3)  # Pequena pausa entre ações
        
        return resultado
    
    def _capturar_tela(self) -> bytes:
        """Captura screenshot atual"""
        # Usar a função registrada
        captura_func = self.registry.get_function("capturar_tela_atual")
        resultado = captura_func()
        
        # Retornar bytes do screenshot
        import base64
        return base64.b64decode(resultado["base64"])
```

---

## 🚀 PONTO DE ENTRADA (main.py)

```python
"""
Ponto de entrada do sistema.
"""

from core.orchestrator import Orchestrator

def main():
    """Função principal"""
    
    # Criar orquestrador
    orch = Orchestrator()
    
    # Exemplos de uso:
    
    # 1. Executar processo completo registrado
    orch.executar_processo("login_completo")
    
    # 2. Executar com instrução direta
    orch.executar_com_instrucao(
        "Abra o menu de cadastros, clique em clientes, "
        "e depois clique no botão novo cliente"
    )
    
    # 3. Executar múltiplos processos em sequência
    orch.executar_processo("login_completo")
    orch.executar_processo("cadastrar_cliente")
    orch.executar_processo("gerar_relatorio")

if __name__ == "__main__":
    main()
```

---

## 📖 COMO USAR NA PRÁTICA

### 1. Preparar Base de Conhecimento

```bash
# Estrutura que você cria
knowledge/
├── login/
│   ├── 01_tela_inicial.png       # Screenshot com círculos vermelhos
│   └── 01_tela_inicial.md        # "Clicar no campo usuário circulado"
```

### 2. Registrar Suas Funções

```python
# Em actions/custom.py
def minha_funcao_especial(parametro: str) -> dict:
    """
    Descrição do que essa função faz.
    O Gemini vai ler isso para saber quando usar.
    """
    # Seu código aqui
    return {"sucesso": True}
```

### 3. Executar

```python
# Modo 1: Processo estruturado
orch.executar_processo("cadastrar_cliente")

# Modo 2: Instrução livre
orch.executar_com_instrucao(
    "Veja a tela atual e clique no botão verde de salvar"
)

# Modo 3: Gemini decide tudo
# Ele vai olhar a tela e decidir sozinho o que fazer baseado no conhecimento
```

---

## 🎯 DIFERENCIAIS DESTE SISTEMA

### ✅ Organizado
- Cada módulo tem responsabilidade única
- Fácil adicionar novas funções
- Base de conhecimento visual clara

### ✅ Flexível
- Pode executar processos completos OU instruções livres
- Gemini decide baseado no que vê
- Se adapta a mudanças na UI

### ✅ Auditável
- Todos os logs salvos
- Screenshots de cada passo
- Decisões documentadas

### ✅ Extensível
- Adicione funções em `actions/`
- Elas são registradas automaticamente
- Gemini aprende a usá-las

### ✅ Inteligente
- Gemini pode chamar funções de verificação antes de agir
- Se algo der errado, ele tenta se recuperar
- Aprende com screenshots anotados

---

## 🔧 REQUISITOS TÉCNICOS

```txt
# requirements.txt
google-genai>=1.0.0
python-dotenv>=1.0.0
pyyaml>=6.0
pyautogui>=0.9.54
pillow>=10.0.0
pytesseract>=0.3.10  # Para OCR
opencv-python>=4.8.0  # Para processamento de imagem
```

```bash
# .env.example
GOOGLE_CLOUD_PROJECT=seu-projeto-id
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_GENAI_USE_VERTEXAI=True
```

---

## 💡 EXEMPLOS DE USO REAL

### Exemplo 1: Cadastrar Cliente

```python
# Você só precisa fazer:
orch.executar_processo("cadastrar_cliente")

# O Gemini vai:
# 1. Ver screenshot atual
# 2. Comparar com knowledge/cadastro_cliente/01_abrir_menu.png
# 3. Entender que precisa clicar no menu
# 4. Chamar: clicar_coordenada(x=100, y=50)
# 5. Capturar nova tela
# 6. Ver próximo passo em knowledge/cadastro_cliente/02_preencher_form.png
# 7. Chamar: digitar_texto("João Silva")
# E assim por diante...
```

### Exemplo 2: Instrução Livre

```python
# Você fala em linguagem natural:
orch.executar_com_instrucao(
    "Se aparecer um popup de confirmação, clique em OK. "
    "Senão, clique no botão verde de salvar."
)

# O Gemini vai:
# 1. Capturar tela
# 2. Chamar: verificar_popup()
# 3. Se detectou popup, chamar: clicar_coordenada(...) no botão OK
# 4. Senão, procurar botão verde e clicar
```

### Exemplo 3: Recovery Automático

```python
# Processo normal
orch.executar_processo("gerar_relatorio")

# Se der erro no meio:
# - Gemini captura tela
# - Vê mensagem de erro
# - Chama: obter_mensagem_erro()
# - Decide: "Erro de conexão, vou tentar novamente"
# - Chama: clicar_botao_retry()
# - Continua processo
```

---

## 🎓 RESUMO PARA O GEMINI ENTENDER

**GEMINI, VOCÊ PRECISA CRIAR:**

1. **Sistema de registro automático** que lê funções Python e cria declarations
2. **Carregador de conhecimento** que lê screenshots + markdown
3. **Cérebro agêntico** que compara tela atual vs referência e decide ações
4. **Orquestrador** que coordena tudo e executa function calls
5. **Estrutura modular** onde é fácil adicionar novas funções

**CARACTERÍSTICAS OBRIGATÓRIAS:**

- ✅ Limpo e organizado (seguir vibe-coding-best-practices.md)
- ✅ Arquitetura em camadas
- ✅ Registro automático de funções
- ✅ Base de conhecimento visual
- ✅ Sistema de prompts inteligente
- ✅ Logging completo
- ✅ Type hints em tudo
- ✅ Docstrings detalhados
- ✅ Fácil de estender

**NÃO FAZER:**

- ❌ Tudo em um arquivo
- ❌ Hard-coding
- ❌ Funções sem documentação
- ❌ Código espaguete

**RESULTADO ESPERADO:**

Um sistema onde o HUMANO só precisa:
1. Tirar screenshots e anotar
2. Salvar em `knowledge/`
3. Chamar `orch.executar_processo("nome")`
4. O Gemini se vira sozinho! 🎯