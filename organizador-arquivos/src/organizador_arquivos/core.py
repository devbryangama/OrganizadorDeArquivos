"""
Núcleo do Organizador de Arquivos

Contém as funções principais de organização.
"""

import shutil
from pathlib import Path

# Categorias padrão de arquivos
CATEGORIAS = {
    'Imagens': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.ico', '.webp'],
    'Documentos': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.xls', '.ppt', '.pptx'],
    'Vídeos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm'],
    'Áudio': ['.mp3', '.wav', '.flac', '.aac', '.wma', '.m4a', '.ogg'],
    'Compactados': ['.zip', '.rar', '.7z', '.tar', '.gz', '.iso'],
    'Executáveis': ['.exe', '.msi', '.app', '.dmg', '.apk'],
    'Código': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.php', '.rb'],
}


def obter_pasta_downloads():
    """Retorna o caminho da pasta Downloads do usuário."""
    usuario = Path.home()
    downloads = usuario / 'Downloads'
    return downloads if downloads.exists() else usuario / 'Desktop'


def criar_pastas_categorias(pasta_base):
    """Cria as pastas de categorias se não existirem."""
    for categoria in CATEGORIAS.keys():
        caminho_categoria = pasta_base / categoria
        caminho_categoria.mkdir(exist_ok=True)


def obter_categoria(extensao):
    """
    Retorna a categoria baseada na extensão do arquivo.
    Se não encontrar, retorna 'Outros'.
    """
    extensao = extensao.lower()

    for categoria, extensoes in CATEGORIAS.items():
        if extensao in extensoes:
            return categoria

    return 'Outros'


def organizar_arquivos(pasta_alvo):
    """Organiza todos os arquivos da pasta em categorias."""
    pasta_alvo = Path(pasta_alvo)

    if not pasta_alvo.exists():
        print(f"❌ Erro: A pasta '{pasta_alvo}' não existe!")
        return

    print(f"\n📁 Organizando arquivos de: {pasta_alvo}\n")

    # Criar pastas de categorias
    print("Criando pastas de categorias...")
    criar_pastas_categorias(pasta_alvo)

    # Contar arquivos movidos
    arquivos_movidos = 0

    # Iterar sobre os arquivos da pasta
    print("\nMovendo arquivos...\n")

    for item in pasta_alvo.iterdir():
        # Ignorar diretórios
        if item.is_dir():
            continue

        # Ignorar arquivos ocultos
        if item.name.startswith('.'):
            continue

        # Obter extensão e categoria
        extensao = item.suffix
        categoria = obter_categoria(extensao)

        # Criar pasta "Outros" se necessário
        if categoria == 'Outros':
            pasta_categoria = pasta_alvo / categoria
            pasta_categoria.mkdir(exist_ok=True)
        else:
            pasta_categoria = pasta_alvo / categoria

        # Caminho de destino
        caminho_destino = pasta_categoria / item.name

        # Evitar duplicatas
        if caminho_destino.exists():
            nome_base = item.stem
            contador = 1
            while caminho_destino.exists():
                novo_nome = f"{nome_base}_{contador}{extensao}"
                caminho_destino = pasta_categoria / novo_nome
                contador += 1

        try:
            # Mover arquivo
            shutil.move(str(item), str(caminho_destino))
            print(f"  ✓ {item.name:40} → {categoria}/")
            arquivos_movidos += 1
        except Exception as e:
            print(f"  ❌ Erro ao mover {item.name}: {e}")

    # Resumo
    print(f"\n{'='*60}")
    print(f"✓ Organização concluída!")
    print(f"✓ {arquivos_movidos} arquivo(s) movido(s)")
    print(f"{'='*60}\n")
