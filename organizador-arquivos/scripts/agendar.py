"""
Script de Agendamento

Uso:
    python scripts/agendar.py
"""

import os
import sys
from pathlib import Path

# Adicionar o caminho do src ao Python path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from organizador_arquivos.scheduler import (
    criar_tarefa_agendada,
    listar_tarefas,
    remover_tarefa,
)


def main():
    """Função principal."""
    print("="*60)
    print("  ⏰ AGENDADOR - ORGANIZADOR DE ARQUIVOS")
    print("="*60)

    print("\nOpções:")
    print("1 - Agendar organização diária")
    print("2 - Agendar organização semanal")
    print("3 - Agendar organização mensal")
    print("4 - Ver tarefas agendadas")
    print("5 - Remover agendamento")
    print("0 - Sair")

    escolha = input("\nDigite sua escolha (0-5): ").strip()

    if escolha == '1':
        criar_tarefa_agendada('diaria')
    elif escolha == '2':
        criar_tarefa_agendada('semanal')
    elif escolha == '3':
        criar_tarefa_agendada('mensal')
    elif escolha == '4':
        listar_tarefas()
    elif escolha == '5':
        remover_tarefa()
    elif escolha == '0':
        print("Até logo! 👋\n")
    else:
        print("❌ Opção inválida!\n")


if __name__ == '__main__':
    if os.name != 'nt':
        print("❌ Este script funciona apenas no Windows!")
        print("Para Linux/Mac, use cron ou equivalente\n")
    else:
        try:
            main()
        except KeyboardInterrupt:
            print("\n\n❌ Operação cancelada pelo usuário\n")
        except Exception as e:
            print(f"\n❌ Erro: {e}\n")
