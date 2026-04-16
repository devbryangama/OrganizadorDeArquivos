"""
Exemplos de Uso - Organizador de Arquivos

Este arquivo mostra diferentes formas de usar o organizador!
"""

import sys
from pathlib import Path
from collections import defaultdict

# Adicionar o caminho do src ao Python path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from organizador_arquivos import (
    organizar_arquivos,
    obter_categoria,
    CATEGORIAS,
)


# ============================================================================
# EXEMPLO 1: Uso Básico - Organizar Downloads
# ============================================================================
def exemplo_1_basico():
    """Forma mais simples: organizar a pasta Downloads"""
    print("EXEMPLO 1: Organização básica")
    print("-" * 50)

    pasta_downloads = Path.home() / 'Downloads'
    organizar_arquivos(pasta_downloads)


# ============================================================================
# EXEMPLO 2: Organizar Desktop
# ============================================================================
def exemplo_2_desktop():
    """Organizar a Desktop"""
    print("EXEMPLO 2: Organizar Desktop")
    print("-" * 50)

    pasta_desktop = Path.home() / 'Desktop'
    organizar_arquivos(pasta_desktop)


# ============================================================================
# EXEMPLO 3: Ver categorias disponíveis
# ============================================================================
def exemplo_3_listar_categorias():
    """Mostra todas as categorias e suas extensões"""
    print("EXEMPLO 3: Categorias disponíveis")
    print("-" * 50)

    for categoria, extensoes in CATEGORIAS.items():
        print(f"\n📁 {categoria}")
        print(f"   Extensões: {', '.join(extensoes)}")


# ============================================================================
# EXEMPLO 4: Criar função personalizada
# ============================================================================
def exemplo_4_funcao_personalizada():
    """Cria uma função que organiza com lógica customizada"""
    print("EXEMPLO 4: Função personalizada")
    print("-" * 50)

    arquivos_teste = [
        'documento.pdf',
        'foto.jpg',
        'musica.mp3',
        'programa.exe',
        'codigo.py',
    ]

    print("\nClassificação de arquivos:\n")
    for arquivo in arquivos_teste:
        extensao = Path(arquivo).suffix
        categoria = obter_categoria(extensao)
        print(f"  {arquivo:20} → {categoria}")


# ============================================================================
# EXEMPLO 5: Dry Run (simulação)
# ============================================================================
def exemplo_5_dry_run():
    """Simula a organização sem mover arquivos"""
    print("EXEMPLO 5: Simulação (Dry Run)")
    print("-" * 50)

    pasta_alvo = Path.home() / 'Downloads'

    print(f"\nSimulando organização de: {pasta_alvo}\n")

    for arquivo in pasta_alvo.iterdir():
        if arquivo.is_file():
            extensao = arquivo.suffix
            categoria = obter_categoria(extensao)
            print(f"  Moveria: {arquivo.name:40} → {categoria}/")


# ============================================================================
# EXEMPLO 6: Relatório de antes/depois
# ============================================================================
def exemplo_6_relatorio():
    """Gera um relatório da organização"""
    print("EXEMPLO 6: Relatório detalhado")
    print("-" * 50)

    pasta = Path.home() / 'Downloads'

    print(f"\n📊 Analisando: {pasta}\n")

    # Contar arquivos por categoria
    contagem = defaultdict.from_keys(CATEGORIAS.keys(), 0)
    contagem['Outros'] = 0

    for arquivo in pasta.iterdir():
        if arquivo.is_file():
            extensao = arquivo.suffix
            categoria = obter_categoria(extensao)
            contagem[categoria] += 1

    # Mostrar relatório
    print("Arquivos por categoria:")
    for categoria, quantidade in sorted(contagem.items()):
        if quantidade > 0:
            print(f"  {categoria:15} : {quantidade:3} arquivo(s)")

    total = sum(contagem.values())
    print(f"\n  {'TOTAL':15} : {total:3} arquivo(s)")


# ============================================================================
# MAIN - Execute o exemplo desejado
# ============================================================================
def main():
    """Função principal."""
    print("="*60)
    print("  📚 EXEMPLOS DE USO - ORGANIZADOR DE ARQUIVOS")
    print("="*60)

    print("\nEscolha um exemplo:")
    print("1 - Básico (Downloads)")
    print("2 - Desktop")
    print("3 - Listar categorias")
    print("4 - Função personalizada")
    print("5 - Simulação (sem mover)")
    print("6 - Relatório detalhado")
    print("0 - Sair")

    escolha = input("\nDigite o número do exemplo (0-6): ").strip()

    print("\n")

    if escolha == '1':
        exemplo_1_basico()
    elif escolha == '2':
        exemplo_2_desktop()
    elif escolha == '3':
        exemplo_3_listar_categorias()
    elif escolha == '4':
        exemplo_4_funcao_personalizada()
    elif escolha == '5':
        exemplo_5_dry_run()
    elif escolha == '6':
        exemplo_6_relatorio()
    elif escolha == '0':
        print("Até logo! 👋\n")
    else:
        print("❌ Opção inválida!\n")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Operação cancelada pelo usuário\n")
    except Exception as e:
        print(f"\n❌ Erro: {e}\n")
        import traceback
        traceback.print_exc()
