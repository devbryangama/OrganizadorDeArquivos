"""
CONFIGURAÇÃO CUSTOMIZÁVEL - Organizador de Arquivos

Use este arquivo para definir categorias personalizadas.
"""

# Dicionário com categorias CUSTOMIZADAS
CATEGORIAS_CUSTOM = {
    'Imagens': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.ico', '.webp', '.tiff'],
    'Documentos': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.xls', '.ppt', '.pptx', '.odt'],
    'Vídeos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm', '.m4v'],
    'Áudio': ['.mp3', '.wav', '.flac', '.aac', '.wma', '.m4a', '.ogg', '.aiff'],
    'Compactados': ['.zip', '.rar', '.7z', '.tar', '.gz', '.iso', '.bak'],
    'Executáveis': ['.exe', '.msi', '.app', '.dmg', '.apk', '.sh', '.bat'],
    'Código': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.php', '.rb', '.go', '.rs'],
    'Projetos': ['.psd', '.ai', '.sketch', '.xd', '.fig'],
    'Dados': ['.json', '.xml', '.csv', '.sql', '.db', '.sqlite'],
}

# Configurações adicionais
CONFIG = {
    'fazer_backup': False,
    'tamanho_minimo': 0,
    'verbose': True,
    'dias_antigo': 30,
}
