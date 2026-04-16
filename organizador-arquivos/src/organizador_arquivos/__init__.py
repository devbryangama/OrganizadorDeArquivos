"""
Organizador Inteligente de Arquivos

Um script Python profissional que organiza automaticamente arquivos em pastas por tipo.

Versão: 1.0.0
Autor: Seu Nome
Licença: MIT
"""

__version__ = '1.0.0'
__author__ = 'Desenvolvedor'
__description__ = 'Organizador Inteligente de Arquivos'

from .core import (
    CATEGORIAS,
    obter_categoria,
    criar_pastas_categorias,
    organizar_arquivos,
    obter_pasta_downloads,
)

__all__ = [
    'CATEGORIAS',
    'obter_categoria',
    'criar_pastas_categorias',
    'organizar_arquivos',
    'obter_pasta_downloads',
]
