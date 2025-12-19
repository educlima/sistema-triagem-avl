"""
Implementação de Árvore AVL (Árvore Binária Balanceada) para organizar pacientes por prioridade.
"""

class No:
    """
    Representa um nó na árvore AVL.
    
    Atributos:
        paciente: Objeto Paciente armazenado no nó
        esquerda: Subárvore esquerda
        direita: Subárvore direita
        altura: Altura do nó na árvore
    """
    
    def __init__(self, paciente):
        self.paciente = paciente
        self.esquerda = None
        self.direita = None
        self.altura = 1


class ArvoreAVL:
    """
    Árvore AVL balanceada que organiza pacientes por prioridade (maior prioridade primeiro).
    Em caso de empate na prioridade, usa o ID como critério secundário.
    """
    
    def __init__(self):
        self.raiz = None
    
    def _altura(self, no):
        """Retorna a altura de um nó."""
        if not no:
            return 0
        return no.altura
    
    def _atualizar_altura(self, no):
        """Atualiza a altura de um nó."""
        if no:
            no.altura = 1 + max(self._altura(no.esquerda), self._altura(no.direita))
    
    def _balanceamento(self, no):
        """Calcula o fator de balanceamento de um nó."""
        if not no:
            return 0
        return self._altura(no.esquerda) - self._altura(no.direita)
    
    def _rotacao_direita(self, y):
        """Realiza rotação à direita."""
        x = y.esquerda
        T2 = x.direita
        
        x.direita = y
        y.esquerda = T2
        
        self._atualizar_altura(y)
        self._atualizar_altura(x)
        
        return x
    
    def _rotacao_esquerda(self, x):
        """Realiza rotação à esquerda."""
        y = x.direita
        T2 = y.esquerda
        
        y.esquerda = x
        x.direita = T2
        
        self._atualizar_altura(x)
        self._atualizar_altura(y)
        
        return y
    
    def _comparar(self, p1, p2):
        """
        Compara dois pacientes.
        Retorna: negativo se p1 < p2, positivo se p1 > p2, zero se iguais.
        Ordena por prioridade DECRESCENTE (maior prioridade primeiro).
        """
        if p1.prioridade != p2.prioridade:
            return p2.prioridade - p1.prioridade  # Inverte para ordem decrescente
        return p1.id - p2.id  # Critério secundário: ID crescente
    
    def inserir(self, paciente):
        """Insere um paciente na árvore."""
        self.raiz = self._inserir_recursivo(self.raiz, paciente)
    
    def _inserir_recursivo(self, no, paciente):
        """Insere recursivamente e balanceia a árvore."""
        # Inserção normal da árvore binária
        if not no:
            return No(paciente)
        
        if self._comparar(paciente, no.paciente) < 0:
            no.esquerda = self._inserir_recursivo(no.esquerda, paciente)
        else:
            no.direita = self._inserir_recursivo(no.direita, paciente)
        
        # Atualiza altura
        self._atualizar_altura(no)
        
        # Balanceia o nó
        return self._balancear(no)
    
    def _balancear(self, no):
        """Balanceia um nó se necessário."""
        balanceamento = self._balanceamento(no)
        
        # Caso esquerda-esquerda
        if balanceamento > 1 and self._balanceamento(no.esquerda) >= 0:
            return self._rotacao_direita(no)
        
        # Caso direita-direita
        if balanceamento < -1 and self._balanceamento(no.direita) <= 0:
            return self._rotacao_esquerda(no)
        
        # Caso esquerda-direita
        if balanceamento > 1 and self._balanceamento(no.esquerda) < 0:
            no.esquerda = self._rotacao_esquerda(no.esquerda)
            return self._rotacao_direita(no)
        
        # Caso direita-esquerda
        if balanceamento < -1 and self._balanceamento(no.direita) > 0:
            no.direita = self._rotacao_direita(no.direita)
            return self._rotacao_esquerda(no)
        
        return no
    
    def buscar(self, id_paciente):
        """Busca um paciente pelo ID."""
        return self._buscar_recursivo(self.raiz, id_paciente)
    
    def _buscar_recursivo(self, no, id_paciente):
        """Busca recursiva por ID."""
        if not no:
            return None
        
        if no.paciente.id == id_paciente:
            return no.paciente
        
        # Busca em ambas as subárvores pois a árvore é ordenada por prioridade
        resultado = self._buscar_recursivo(no.esquerda, id_paciente)
        if resultado:
            return resultado
        
        return self._buscar_recursivo(no.direita, id_paciente)
    
    def remover(self, id_paciente):
        """Remove um paciente pelo ID."""
        self.raiz = self._remover_recursivo(self.raiz, id_paciente)
    
    def _remover_recursivo(self, no, id_paciente):
        """Remove recursivamente e balanceia a árvore."""
        if not no:
            return None
        
        # Encontrou o nó
        if no.paciente.id == id_paciente:
            # Caso 1: Nó folha ou com um filho
            if not no.esquerda:
                return no.direita
            elif not no.direita:
                return no.esquerda
            
            # Caso 2: Nó com dois filhos
            # Encontra o sucessor (menor nó da subárvore direita)
            sucessor = self._min_no(no.direita)
            no.paciente = sucessor.paciente
            no.direita = self._remover_recursivo(no.direita, sucessor.paciente.id)
        else:
            # Continua buscando
            no.esquerda = self._remover_recursivo(no.esquerda, id_paciente)
            no.direita = self._remover_recursivo(no.direita, id_paciente)
        
        # Atualiza altura e balanceia
        self._atualizar_altura(no)
        return self._balancear(no)
    
    def _min_no(self, no):
        """Encontra o nó com o menor valor."""
        atual = no
        while atual.esquerda:
            atual = atual.esquerda
        return atual
    
    def listar_em_ordem(self):
        """Retorna lista de pacientes em ordem de prioridade."""
        resultado = []
        self._em_ordem_recursivo(self.raiz, resultado)
        return resultado
    
    def _em_ordem_recursivo(self, no, resultado):
        """Percorre a árvore em ordem."""
        if no:
            self._em_ordem_recursivo(no.esquerda, resultado)
            resultado.append(no.paciente)
            self._em_ordem_recursivo(no.direita, resultado)
    
    def atender_proximo(self):
        """
        Remove e retorna o paciente de maior prioridade (raiz ou leftmost).
        """
        if not self.raiz:
            return None
        
        # O paciente de maior prioridade é o primeiro na lista em ordem
        pacientes = self.listar_em_ordem()
        if pacientes:
            proximo = pacientes[0]
            self.remover(proximo.id)
            return proximo
        return None
    
    def obter_estrutura_arvore(self):
        """
        Retorna a estrutura da árvore em formato JSON para visualização.
        """
        def serializar_no(no):
            if not no:
                return None
            
            return {
                'id': no.paciente.id,
                'nome': no.paciente.nome,
                'prioridade': no.paciente.prioridade,
                'idade': no.paciente.idade,
                'altura': no.altura,
                'esquerda': serializar_no(no.esquerda),
                'direita': serializar_no(no.direita)
            }
        
        return serializar_no(self.raiz)
    
    def pre_ordem(self):
        """
        Retorna lista de pacientes em pré-ordem (raiz → esquerda → direita).
        Usado para mostrar hierarquia da árvore.
        """
        resultado = []
        self._pre_ordem_recursivo(self.raiz, resultado)
        return resultado
    
    def _pre_ordem_recursivo(self, no, resultado):
        """Percorre a árvore em pré-ordem."""
        if no:
            resultado.append(no.paciente)
            self._pre_ordem_recursivo(no.esquerda, resultado)
            self._pre_ordem_recursivo(no.direita, resultado)
    
    def pos_ordem(self):
        """
        Retorna lista de pacientes em pós-ordem (esquerda → direita → raiz).
        Usado para processar folhas antes dos pais.
        """
        resultado = []
        self._pos_ordem_recursivo(self.raiz, resultado)
        return resultado
    
    def _pos_ordem_recursivo(self, no, resultado):
        """Percorre a árvore em pós-ordem."""
        if no:
            self._pos_ordem_recursivo(no.esquerda, resultado)
            self._pos_ordem_recursivo(no.direita, resultado)
            resultado.append(no.paciente)
