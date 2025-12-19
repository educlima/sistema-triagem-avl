"""
Módulo responsável pela persistência de dados em JSON.
"""

import json
import os
from .paciente import Paciente

ARQUIVO_DADOS = 'dados/pacientes.json'


def garantir_diretorio():
    """Garante que o diretório de dados existe."""
    os.makedirs('dados', exist_ok=True)


def carregar_pacientes():
    """
    Carrega pacientes do arquivo JSON.
    Retorna uma lista de objetos Paciente.
    """
    garantir_diretorio()
    
    if not os.path.exists(ARQUIVO_DADOS):
        return []
    
    try:
        with open(ARQUIVO_DADOS, 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
            return [Paciente.from_dict(p) for p in dados]
    except (json.JSONDecodeError, KeyError):
        return []


def salvar_pacientes(pacientes):
    """
    Salva uma lista de pacientes no arquivo JSON.
    Recebe uma lista de objetos Paciente.
    """
    garantir_diretorio()
    
    dados = [p.to_dict() for p in pacientes]
    
    with open(ARQUIVO_DADOS, 'w', encoding='utf-8') as arquivo:
        json.dump(dados, arquivo, indent=2, ensure_ascii=False)
