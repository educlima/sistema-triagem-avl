"""
Modelo de dados para representar um paciente.
"""

class Paciente:
    """
    Classe que representa um paciente no sistema de triagem.
    
    Atributos:
        id (int): Identificador único do paciente
        nome (str): Nome completo do paciente
        idade (int): Idade do paciente
        prioridade (int): Prioridade de atendimento (1-5, onde 5 é mais urgente)
    """
    
    def __init__(self, id: int, nome: str, idade: int, prioridade: int):
        self.id = id
        self.nome = nome
        self.idade = idade
        self.prioridade = prioridade
    
    def to_dict(self):
        """Converte o paciente para dicionário (para JSON)."""
        return {
            'id': self.id,
            'nome': self.nome,
            'idade': self.idade,
            'prioridade': self.prioridade
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Cria um paciente a partir de um dicionário."""
        return cls(
            id=data['id'],
            nome=data['nome'],
            idade=data['idade'],
            prioridade=data['prioridade']
        )
    
    def __str__(self):
        return f"Paciente {self.id}: {self.nome} (Idade: {self.idade}, Prioridade: {self.prioridade})"
    
    def __repr__(self):
        return self.__str__()
