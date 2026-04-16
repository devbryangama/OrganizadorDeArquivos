"""
Testes - Organizador de Arquivos

Cria uma pasta de teste com arquivos fictícios para testar sem risco!

Uso:
    python tests/teste_organizador.py
"""

import sys
import shutil
from pathlib import Path
import tempfile

# Adicionar o caminho do src ao Python path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from organizador_arquivos import organizar_arquivos


def criar_pasta_teste():
    """Cria uma pasta de teste com arquivos simulados."""

    pasta_teste = Path(tempfile.gettempdir()) / 'Teste-Organizador-Arquivos'

    if pasta_teste.exists():
        resposta = input(f"Pasta de teste já existe. Deseja recriá-la? (s/n): ").lower()
        if resposta == 's':
            shutil.rmtree(pasta_teste)
        else:
            print(f"Usando pasta existente: {pasta_teste}\n")
            return pasta_teste

    pasta_teste.mkdir(parents=True, exist_ok=True)
    print(f"✓ Pasta de teste criada: {pasta_teste}\n")

    # Dicionário de arquivos fictícios
    arquivos = {
        'foto_praia.jpg': 'imagem',
        'screenshot.png': 'imagem',
        'logo.svg': 'imagem',
        'avatar.gif': 'imagem',
        'relatorio.pdf': 'documento',
        'carta.docx': 'documento',
        'planilha.xlsx': 'documento',
        'notas.txt': 'documento',
        'apresentacao.pptx': 'documento',
        'video_familia.mp4': 'video',
        'tutorial.mkv': 'video',
        'musica.mp3': 'audio',
        'podcast.m4a': 'audio',
        'arquivo.zip': 'compactado',
        'backup.rar': 'compactado',
        'dados.7z': 'compactado',
        'programa.exe': 'executavel',
        'instalador.msi': 'executavel',
        'script.py': 'codigo',
        'index.html': 'codigo',
    }

    # Criar os arquivos
    print("Criando arquivos fictícios...\n")
    for nome_arquivo, tipo in arquivos.items():
        caminho_arquivo = pasta_teste / nome_arquivo
        with open(caminho_arquivo, 'w') as f:
            f.write(f"Arquivo de teste: {tipo}\n")
        print(f"  ✓ {nome_arquivo}")

    print(f"\n{'='*60}")
    print(f"✓ {len(arquivos)} arquivos de teste criados!")
    print(f"{'='*60}\n")

    return pasta_teste


def listar_arquivos_antes(pasta_teste):
    """Lista os arquivos antes da organização."""
    print(f"📋 ARQUIVOS ANTES:\n")
    arquivos = sorted([f.name for f in pasta_teste.iterdir() if f.is_file()])
    for i, arquivo in enumerate(arquivos, 1):
        print(f"  {i:2}. {arquivo}")
    print()


def listar_estrutura_depois(pasta_teste):
    """Lista a estrutura de pastas após organização."""
    print(f"📁 ESTRUTURA APÓS ORGANIZAÇÃO:\n")

    for pasta in sorted(pasta_teste.iterdir()):
        if pasta.is_dir() and not pasta.name.startswith('.'):
            arquivos = [f.name for f in pasta.iterdir() if f.is_file()]
            if arquivos:
                print(f"  📂 {pasta.name}/")
                for arquivo in sorted(arquivos):
                    print(f"     └─ {arquivo}")

    print()


def limpar_teste(pasta_teste):
    """Remove a pasta de teste."""
    if pasta_teste.exists():
        resposta = input(f"\nDeseja remover a pasta de teste? (s/n): ").lower()
        if resposta == 's':
            shutil.rmtree(pasta_teste)
            print(f"✓ Pasta removida: {pasta_teste}\n")
        else:
            print(f"⚠️  Pasta mantida em: {pasta_teste}\n")


def main():
    """Função principal."""
    print("="*60)
    print("  ✅ TESTE SEGURO - ORGANIZADOR DE ARQUIVOS")
    print("="*60)
    print()

    # Criar pasta de teste
    pasta_teste = criar_pasta_teste()

    # Listar antes
    listar_arquivos_antes(pasta_teste)

    # Executar organizador
    print("Executando organizador...\n")
    organizar_arquivos(pasta_teste)

    # Listar depois
    listar_estrutura_depois(pasta_teste)

    # Informações úteis
    print("💡 INFORMAÇÕES ÚTEIS:")
    print(f"  • Pasta de teste: {pasta_teste}")
    print(f"  • Use esta pasta para testar sem risco!")
    print(f"  • Quando terminar, limpe a pasta")

    # Limpeza
    limpar_teste(pasta_teste)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Operação cancelada pelo usuário\n")
    except Exception as e:
        print(f"\n❌ Erro: {e}\n")
        import traceback
        traceback.print_exc()
