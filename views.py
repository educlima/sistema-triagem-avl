"""
Views para o sistema de triagem de pacientes.
"""

from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .paciente import Paciente
from .arvore_avl import ArvoreAVL
from .persistencia import carregar_pacientes, salvar_pacientes
import random

def carregar_arvore():
    """Carrega pacientes do JSON para a árvore AVL."""
    arvore = ArvoreAVL()
    pacientes = carregar_pacientes()
    for paciente in pacientes:
        arvore.inserir(paciente)
    return arvore


def salvar_arvore(arvore):
    """Salva a árvore AVL de volta para o JSON."""
    pacientes = arvore.listar_em_ordem()
    salvar_pacientes(pacientes)


def index(request):
    """Página inicial com lista de pacientes."""
    arvore = carregar_arvore()
    pacientes = arvore.listar_em_ordem()
    
    return render(request, 'triagem/index.html', {
        'pacientes': pacientes
    })


def inserir_paciente(request):
    """Insere um novo paciente."""
    if request.method == 'POST':
        try:
            # Carrega árvore
            arvore = carregar_arvore()
            
            # Gera novo ID
            pacientes = arvore.listar_em_ordem()
            novo_id = max([p.id for p in pacientes], default=0) + 1
            
            # Cria paciente
            nome = request.POST.get('nome')
            idade = int(request.POST.get('idade'))
            prioridade = int(request.POST.get('prioridade'))
            
            if not nome or idade <= 0 or prioridade < 1 or prioridade > 5:
                messages.error(request, 'Dados inválidos!')
                return redirect('index')
            
            paciente = Paciente(novo_id, nome, idade, prioridade)
            
            # Insere e salva
            arvore.inserir(paciente)
            salvar_arvore(arvore)
            
            messages.success(request, f'Paciente {nome} cadastrado com sucesso!')
            return redirect('index')
        
        except Exception as e:
            messages.error(request, f'Erro ao inserir paciente: {str(e)}')
            return redirect('index')
    
    return render(request, 'triagem/inserir.html')


def buscar_paciente(request):
    """Busca um paciente por ID."""
    if request.method == 'GET' and 'id' in request.GET:
        try:
            id_busca = int(request.GET.get('id'))
            arvore = carregar_arvore()
            paciente = arvore.buscar(id_busca)
            
            if paciente:
                return render(request, 'triagem/buscar.html', {
                    'paciente': paciente,
                    'id_busca': id_busca
                })
            else:
                messages.warning(request, f'Paciente com ID {id_busca} não encontrado.')
                return render(request, 'triagem/buscar.html', {'id_busca': id_busca})
        
        except ValueError:
            messages.error(request, 'ID inválido!')
    
    return render(request, 'triagem/buscar.html')


def atender_paciente(request):
    """Atende (remove) o paciente de maior prioridade."""
    if request.method == 'POST':
        arvore = carregar_arvore()
        proximo = arvore.atender_proximo()
        
        if proximo:
            salvar_arvore(arvore)
            messages.success(request, f'Paciente {proximo.nome} (Prioridade {proximo.prioridade}) atendido!')
        else:
            messages.warning(request, 'Não há pacientes na fila.')
        
        return redirect('index')
    
    return redirect('index')


def remover_paciente(request, id_paciente):
    """Remove um paciente específico."""
    if request.method == 'POST':
        arvore = carregar_arvore()
        paciente = arvore.buscar(id_paciente)
        
        if paciente:
            arvore.remover(id_paciente)
            salvar_arvore(arvore)
            messages.success(request, f'Paciente {paciente.nome} removido!')
        else:
            messages.warning(request, f'Paciente com ID {id_paciente} não encontrado.')
        
        return redirect('index')
    
    return redirect('index')


def gerar_pacientes_exemplo(request):
    """Gera 100 pacientes de exemplo com nomes completos e situações diversas."""
    if request.method == 'POST':
        try:
            # Listas de nomes brasileiros
            primeiros_nomes = [
                'Ana', 'João', 'Maria', 'Pedro', 'Carla', 'Lucas', 'Juliana', 'Rafael',
                'Fernanda', 'Bruno', 'Camila', 'Gabriel', 'Beatriz', 'Thiago', 'Mariana',
                'Felipe', 'Larissa', 'Rodrigo', 'Amanda', 'Daniel', 'Patrícia', 'Gustavo',
                'Aline', 'Marcelo', 'Renata', 'André', 'Cristina', 'Eduardo', 'Vanessa',
                'Ricardo', 'Tatiana', 'Fernando', 'Adriana', 'Carlos', 'Simone', 'Paulo',
                'Sandra', 'Roberto', 'Débora', 'Marcos', 'Luciana', 'Jorge', 'Mônica',
                'Leonardo', 'Priscila', 'Alexandre', 'Fábio', 'Roberta', 'Vinícius', 'Letícia'
            ]
            
            sobrenomes = [
                'Silva', 'Santos', 'Oliveira', 'Souza', 'Rodrigues', 'Ferreira', 'Alves',
                'Pereira', 'Lima', 'Gomes', 'Costa', 'Ribeiro', 'Martins', 'Carvalho',
                'Rocha', 'Almeida', 'Nascimento', 'Araújo', 'Melo', 'Barbosa', 'Cardoso',
                'Correia', 'Dias', 'Fernandes', 'Garcia', 'Gonçalves', 'Lopes', 'Marques',
                'Moreira', 'Nunes', 'Pinto', 'Ramos', 'Reis', 'Rezende', 'Santana',
                'Teixeira', 'Monteiro', 'Freitas', 'Campos', 'Castro', 'Vieira', 'Mendes',
                'Cavalcanti', 'Azevedo', 'Barros', 'Moura', 'Pires', 'Soares', 'Cunha', 'Duarte'
            ]
            
            # Carrega árvore existente
            arvore = carregar_arvore()
            pacientes_existentes = arvore.listar_em_ordem()
            proximo_id = max([p.id for p in pacientes_existentes], default=0) + 1
            
            # Gera 100 pacientes
            contador = 0
            for i in range(100):
                # Nome completo aleatório
                primeiro = random.choice(primeiros_nomes)
                sobrenome1 = random.choice(sobrenomes)
                sobrenome2 = random.choice(sobrenomes)
                nome_completo = f"{primeiro} {sobrenome1} {sobrenome2}"
                
                # Idade variada (de 1 a 95 anos)
                idade = random.randint(1, 95)
                
                # Prioridade distribuída de forma realista
                # Menos emergências, mais casos não urgentes
                prioridades_pesos = [1, 1, 1, 1, 1, 2, 2, 2, 3, 3, 3, 3, 4, 4, 5]
                prioridade = random.choice(prioridades_pesos)
                
                # Cria e insere paciente
                paciente = Paciente(proximo_id, nome_completo, idade, prioridade)
                arvore.inserir(paciente)
                
                proximo_id += 1
                contador += 1
            
            # Salva todos de uma vez
            salvar_arvore(arvore)
            
            messages.success(request, f'{contador} pacientes de exemplo foram gerados com sucesso!')
            return redirect('index')
        
        except Exception as e:
            messages.error(request, f'Erro ao gerar pacientes: {str(e)}')
            return redirect('index')
    
    return redirect('index')


def visualizar_arvore(request):
    """Retorna dados da árvore AVL em formato JSON para visualização."""
    arvore = carregar_arvore()
    estrutura = arvore.obter_estrutura_arvore()
    
    return JsonResponse({
        'arvore': estrutura,
        'total_pacientes': len(arvore.listar_em_ordem())
    })


def pagina_arvore(request):
    """Página dedicada para visualização da Árvore AVL."""
    arvore = carregar_arvore()
    
    context = {
        'total_pacientes': len(arvore.listar_em_ordem()),
        'tem_pacientes': arvore.raiz is not None,
        'pre_ordem': arvore.pre_ordem(),
        'em_ordem': arvore.listar_em_ordem(),
        'pos_ordem': arvore.pos_ordem()
    }
    
    return render(request, 'triagem/arvore.html', context)
