"""
Agendador de Organização de Arquivos

Suporte para agendamento automático no Windows.
"""

import os
import subprocess
from pathlib import Path


def criar_script_silent():
    """Cria um script que executa sem exibir prompt."""
    script_content = '''"""Script silencioso para agendamento"""
from pathlib import Path
from organizador_arquivos.core import organizar_arquivos

usuario = Path.home()
pasta_downloads = usuario / 'Downloads'

if pasta_downloads.exists():
    print(f"[AUTO] Organizando: {{pasta_downloads}}")
    organizar_arquivos(pasta_downloads)
else:
    print(f"[AUTO] Pasta não encontrada: {{pasta_downloads}}")
'''

    caminho_script = Path(__file__).parent / 'organizador_silent.py'
    with open(caminho_script, 'w') as f:
        f.write(script_content)

    return caminho_script


def criar_tarefa_agendada(frequencia='diaria'):
    """
    Cria uma tarefa agendada no Windows.

    frequencia: 'diaria', 'semanal', 'mensal'
    """

    # Validar frequência
    frequencias = {
        'diaria': 'DAILY',
        'semanal': 'WEEKLY',
        'mensal': 'MONTHLY',
    }

    if frequencia.lower() not in frequencias:
        print("❌ Frequência inválida!")
        return False

    frequencia_cmd = frequencias[frequencia.lower()]
    hora = input("Que horas? (HH:MM, ex: 14:30): ").strip()

    # Tenta achar o python no PATH
    try:
        resultado = subprocess.run(['where', 'python'], capture_output=True, text=True)
        python_executavel = resultado.stdout.strip().split('\n')[0]
    except:
        python_executavel = 'python'

    nome_tarefa = 'Organizador-de-Arquivos'

    # Criar comando do Task Scheduler
    cmd = [
        'schtasks', '/create',
        '/tn', nome_tarefa,
        '/tr', f'"{python_executavel}" -m organizador_arquivos',
        '/sc', frequencia_cmd,
        '/st', hora,
        '/f'
    ]

    try:
        print(f"\n⏳ Criando tarefa agendada ({frequencia})...")
        subprocess.run(cmd, check=True, capture_output=True)
        print(f"✓ Tarefa criada com sucesso!")
        print(f"  Nome: {nome_tarefa}")
        print(f"  Frequência: {frequencia}")
        print(f"  Horário: {hora}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao criar tarefa: {e}")
        print("⚠️  Talvez seja necessário executar como Administrador")
        return False


def listar_tarefas():
    """Lista tarefas agendadas relacionadas ao organizador."""
    try:
        resultado = subprocess.run(
            ['schtasks', '/query', '/fo', 'LIST'],
            capture_output=True,
            text=True
        )

        linhas = resultado.stdout.split('\n')
        encontradas = [l for l in linhas if 'Organizador' in l]

        if encontradas:
            print("\n📋 Tarefas agendadas:")
            for linha in encontradas:
                print(f"  {linha}")
            return True
        else:
            print("\n❌ Nenhuma tarefa agendada encontrada")
            return False
    except Exception as e:
        print(f"❌ Erro ao listar tarefas: {e}")
        return False


def remover_tarefa():
    """Remove a tarefa agendada."""
    nome_tarefa = 'Organizador-de-Arquivos'

    try:
        print(f"\n⏳ Removendo tarefa '{nome_tarefa}'...")
        subprocess.run(
            ['schtasks', '/delete', '/tn', nome_tarefa, '/f'],
            check=True,
            capture_output=True
        )
        print(f"✓ Tarefa removida com sucesso!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao remover tarefa: {e}")
        return False
