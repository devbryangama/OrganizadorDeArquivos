"""
Setup - Instalação do Projeto

Permite instalar o pacote no sistema:
    pip install -e .

Ou em produção:
    pip install .
"""

from setuptools import setup, find_packages

with open('README.md', 'r', encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='organizador-arquivos',
    version='1.0.0',
    author='Seu Nome',
    description='Organizador inteligente de arquivos',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/seu-usuario/organizador-arquivos',
    package_dir={'': 'src'},
    packages=find_packages('src'),
    python_requires='>=3.6',
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: End Users/Desktop',
        'Topic :: System :: File Systems',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
    ],
    entry_points={
        'console_scripts': [
            'organizador-arquivos=organizador_arquivos.main:main',
        ],
    },
)
