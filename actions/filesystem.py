"""
Módulo de Sistema de Arquivos (File Operations).
Permite criar, ler, editar e listar arquivos e executar scripts.
"""
import os
import shutil
import subprocess
import logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

def ler_arquivo(caminho_completo: str) -> Dict[str, Any]:
    """
    Lê o conteúdo de texto de um arquivo.
    """
    if not os.path.exists(caminho_completo):
        return {"sucesso": False, "erro": "Arquivo não encontrado."}
        
    try:
        with open(caminho_completo, 'r', encoding='utf-8', errors='replace') as f:
            conteudo = f.read()
        return {"sucesso": True, "conteudo": conteudo[:5000], "mensagem": "Leitura parcial (limite 5000 chars)"}
    except Exception as e:
        return {"sucesso": False, "erro": str(e)}

def escrever_arquivo(caminho_completo: str, conteudo: str, modo: str = "w") -> Dict[str, Any]:
    """
    Cria ou sobrescreve um arquivo com o conteúdo fornecido.
    
    Args:
        modo: 'w' (sobrescrever), 'a' (anexar).
    """
    try:
        with open(caminho_completo, modo, encoding='utf-8') as f:
            f.write(conteudo)
        return {"sucesso": True, "mensagem": f"Arquivo '{caminho_completo}' salvo com sucesso."}
    except Exception as e:
        return {"sucesso": False, "erro": str(e)}

def listar_diretorio(caminho_pasta: str = ".") -> Dict[str, Any]:
    """
    Lista arquivos e pastas em um diretório.
    """
    try:
        if not os.path.exists(caminho_pasta):
            return {"sucesso": False, "erro": "Pasta não encontrada."}
            
        itens = os.listdir(caminho_pasta)
        detalhes = []
        for item in itens[:50]: # Limite de segurança
            full_path = os.path.join(caminho_pasta, item)
            tipo = "DIR" if os.path.isdir(full_path) else "FILE"
            detalhes.append(f"[{tipo}] {item}")
            
        return {"sucesso": True, "itens": detalhes, "total": len(itens)}
    except Exception as e:
        return {"sucesso": False, "erro": str(e)}

def executar_script(caminho_script: str) -> Dict[str, Any]:
    """
    Executa scripts (.bat, .ps1, .py) diretamente.
    """
    if not os.path.exists(caminho_script):
        return {"sucesso": False, "erro": "Script não encontrado."}
        
    ext = os.path.splitext(caminho_script)[1].lower()
    comando = []
    
    if ext == ".bat":
        comando = [caminho_script]
    elif ext == ".ps1":
        comando = ["powershell", "-ExecutionPolicy", "Bypass", "-File", caminho_script]
    elif ext == ".py":
        comando = ["python", caminho_script]
    else:
        # Tenta executar direto
        comando = [caminho_script]
        
    try:
        # Configurar para abrir nova janela no Windows (como system.py)
        creationflags = 0
        if os.name == 'nt':
            creationflags = subprocess.CREATE_NEW_CONSOLE

        resultado = subprocess.run(
            comando, 
            capture_output=True, # Note: Com CREATE_NEW_CONSOLE, capture_output pode falhar em capturar stdout.
                                 # Mas queremos ver a janela.
            text=True, 
            shell=(ext == ".bat"),
            creationflags=creationflags
        )
        # Se abriu nova janela, stdout pode vir vazio, mas o script rodou.
        msg_extra = " (Janela Nova)" if creationflags else ""
        return {
            "sucesso": True, 
            "stdout": (resultado.stdout or "")[:1000] + msg_extra,
            "stderr": resultado.stderr
        }
    except Exception as e:
        return {"sucesso": False, "erro": str(e)}
