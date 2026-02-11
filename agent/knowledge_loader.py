"""
Carregador da Base de Conhecimento.
Lê a estrutura de pastas knowledge/ e monta o índice de processos.
"""
import os
import logging
import yaml
from pathlib import Path
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)

class KnowledgeBase:
    """
    Gerencia o acesso aos dados de conhecimento (screenshots + md).
    """
    
    def __init__(self, knowledge_dir: Path):
        self.base_dir = knowledge_dir
        self.processos_cache: Dict[str, Any] = {}
        self._carregar_indice()
    
    def _carregar_indice(self):
        """Carrega o arquivo processos.yaml se existir."""
        indice_path = self.base_dir / "processos.yaml"
        if indice_path.exists():
            try:
                with open(indice_path, 'r', encoding='utf-8') as f:
                    self.indice = yaml.safe_load(f) or {}
            except Exception as e:
                logger.error(f"Erro ao carregar índice de processos: {e}")
                self.indice = {}
        else:
            self.indice = {}
            logger.warning("Arquivo knowledge/processos.yaml não encontrado.")

    def get_processo(self, nome_processo: str) -> Dict[str, Any]:
        """
        Retorna as informações de um processo completo.
        Se não estiver no yaml, tenta inferir pela estrutura de pastas.
        """
        # Tenta pegar do cache/yaml primeiro
        if self.indice and "processos" in self.indice:
            for proc in self.indice["processos"]:
                if proc["nome"] == nome_processo:
                    return proc
        
        # Fallback: Procurar pasta com o nome do processo
        processo_dir = self.base_dir / nome_processo
        if processo_dir.exists() and processo_dir.is_dir():
            return self._escanear_pasta_processo(processo_dir, nome_processo)
            
        raise ValueError(f"Processo '{nome_processo}' não encontrado na base de conhecimento.")

    def _escanear_pasta_processo(self, pasta: Path, nome: str) -> Dict[str, Any]:
        """Escaneia uma pasta e cria estrutura de processo automaticamente."""
        passos = []
        arquivos = sorted(os.listdir(pasta))
        
        # Agrupa pares de .png e .md
        pares = {}
        for arq in arquivos:
            base_name = os.path.splitext(arq)[0]
            ext = os.path.splitext(arq)[1].lower()
            
            if base_name not in pares:
                pares[base_name] = {}
            
            if ext in ['.png', '.jpg', '.jpeg']:
                pares[base_name]['imagem'] = arq
            elif ext == '.md':
                pares[base_name]['texto'] = arq
        
        # Cria lista de passos ordenada
        for base_name in sorted(pares.keys()):
            dados = pares[base_name]
            if 'imagem' in dados: # Um passo precisa ter imagem pelo menos
                passos.append({
                    "nome": base_name,
                    "pasta": nome, # Relativo a knowledge/
                    "arquivo": base_name
                })
        
        return {
            "nome": nome,
            "descricao": f"Processo detectado automaticamente em {nome}",
            "passos": passos
        }

    def get_passo(self, processo_nome: str, passo_nome: str) -> Dict[str, Any]:
        """
        Carrega os dados binários e textuais de um passo específico.
        """
        # Localizar arquivo
        pasta_processo = self.base_dir / processo_nome
        
        # Busca imagem
        img_path = None
        for ext in ['.png', '.jpg']:
            p = pasta_processo / f"{passo_nome}{ext}"
            if p.exists():
                img_path = p
                break
                
        # Busca texto
        txt_path = pasta_processo / f"{passo_nome}.md"
        
        resultado = {
            "nome": passo_nome,
            "imagem": None,
            "texto": "Sem instruções específicas."
        }
        
        if img_path:
            with open(img_path, "rb") as f:
                resultado["imagem"] = f.read()
        
        if txt_path.exists():
            with open(txt_path, "r", encoding="utf-8") as f:
                resultado["texto"] = f.read()
                
        return resultado
