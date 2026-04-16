"""
Interface CLI do Organizador de Arquivos

Linha de comando interativa e amigável.
"""

from pathlib import Path
from .core import organizar_arquivos, obter_pasta_downloads


def exibir_banner():
    """Exibe banner do programa."""
    print("\n" + "="*60)
    print("  🗂️  ORGANIZADOR INTELIGENTE DE ARQUIVOS")
    print("="*60 + "\n")


def menu_principal():
    """Menu principal interativo."""
    exibir_banner()

    print("Escolha uma opção:")
    print("1 - Organizar Downloads (padrão)")
    print("2 - Organizar Desktop")
    print("3 - Organizar outra pasta")
    print("0 - Sair")

    escolha = input("\nDigite sua escolha (0-3): ").strip()

    if escolha == '1':
        pasta = Path.home() / 'Downloads'
    elif escolha == '2':
        pasta = Path.home() / 'Desktop'
    elif escolha == '3':
        caminho = input("Digite o caminho da pasta: ").strip()
        pasta = Path(caminho)
    elif escolha == '0':
        print("👋 Até logo!\n")
        return False
    else:
        print("❌ Opção inválida!\n")
        return True

    # Confirmação
    print(f"\n⚠️  Você tem certeza que deseja organizar:")
    print(f"    {pasta}")
    confirmacao = input("Digite 'sim' para confirmar: ").strip().lower()

    if confirmacao == 'sim':
        organizar_arquivos(pasta)
    else:
        print("❌ Operação cancelada!\n")

    return True


def main():
    """Função principal."""
    while menu_principal():
        pass


if __name__ == '__main__':
    main()
