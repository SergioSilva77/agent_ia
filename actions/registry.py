"""
Sistema de Registro Automático de Funções para Gemini Function Calling.
Seguindo padrão de reflexão para extração de schema.
"""
import inspect
import logging
from typing import Dict, Callable, List, Any, get_type_hints, Optional

logger = logging.getLogger(__name__)

class FunctionRegistry:
    """
    Gerencia o registro e descoberta de funções disponíveis para o agente.
    Transforma funções Python em schemas compatíveis com Gemini Function Calling.
    """
    
    def __init__(self):
        self._functions: Dict[str, Callable] = {}
        self._declarations: List[Dict[str, Any]] = []
    
    def register_module(self, module: Any) -> None:
        """
        Registra todas as funções públicas de um módulo.
        
        Args:
            module: O módulo Python importado contendo as funções.
        """
        functions = inspect.getmembers(module, inspect.isfunction)
        
        for name, func in functions:
            if name.startswith("_"):
                continue
                
            self._register_function(name, func)
            logger.debug(f"Função registrada: {name}")

    def _register_function(self, name: str, func: Callable) -> None:
        """Registra uma única função e cria seu schema."""
        self._functions[name] = func
        schema = self._create_function_schema(name, func)
        self._declarations.append(schema)

    def _create_function_schema(self, name: str, func: Callable) -> Dict[str, Any]:
        """
        Cria o schema JSON para o Gemini baseado em type hints e docstrings.
        """
        doc = inspect.getdoc(func) or "Sem descrição disponível."
        description = doc.split("\n\n")[0]  # Pega o primeiro parágrafo
        
        type_hints = get_type_hints(func)
        parameters = {"type": "object", "properties": {}, "required": []}
        
        sig = inspect.signature(func)
        
        for param_name, param in sig.parameters.items():
            if param_name == "return":
                continue
                
            param_type = self._map_python_type_to_json(type_hints.get(param_name, Any))
            param_desc = "Parâmetro da função" # Idealmente extrairíamos do docstring com regex
            
            parameters["properties"][param_name] = {
                "type": param_type,
                "description": param_desc
            }
            
            if param.default == inspect.Parameter.empty:
                parameters["required"].append(param_name)
                
        return {
            "name": name,
            "description": description,
            "parameters": parameters
        }

    def _map_python_type_to_json(self, python_type: Any) -> str:
        """Mapeia tipos Python para tipos JSON Schema."""
        if python_type == str: return "string"
        if python_type == int: return "integer"
        if python_type == float: return "number"
        if python_type == bool: return "boolean"
        if python_type == list: return "array"
        if python_type == dict: return "object"
        return "string"  # Fallback seguro

    def get_function(self, name: str) -> Optional[Callable]:
        """Retorna a função executável pelo nome, ou None se não existir."""
        return self._functions.get(name)

    def get_all_declarations(self) -> List[Dict[str, Any]]:
        """Retorna a lista de todas as declarações para o Gemini."""
        return self._declarations
