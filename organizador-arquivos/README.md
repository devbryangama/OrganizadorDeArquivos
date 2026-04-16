# 🚀 Organizador Inteligente de Arquivos

Um projeto Python profissional que organiza automaticamente seus arquivos em pastas por tipo!

## 📦 Características

✨ **Organização Automática** - Move arquivos por extensão  
🎯 **7 Categorias Padrão** - Imagens, Documentos, Vídeos, Áudio, Código, etc.  
🛡️ **100% Seguro** - Não deleta arquivos, apenas move  
⚙️ **Configurável** - Customize categorias e extensões  
🖥️ **Interface Amigável** - Menu interativo e intuitivo  
⏰ **Agendamento** - Execute automaticamente no Windows  
📚 **Bem Documentado** - Guias e exemplos inclusos  

## 🏗️ Estrutura do Projeto

```
organizador-arquivos/
├── src/organizador_arquivos/       # Código-fonte
│   ├── __init__.py
│   ├── core.py                     # Lógica principal
│   ├── main.py                     # Interface CLI
│   └── scheduler.py                # Agendamento
├── examples/                       # Exemplos de uso
│   └── exemplos_uso.py
├── tests/                          # Testes
│   └── teste_organizador.py
├── scripts/                        # Scripts utilitários
│   └── agendar.py
├── config/                         # Configurações
│   └── config_customizado.py
├── docs/                           # Documentação
│   ├── README.md
│   ├── INICIO_RAPIDO.md
│   └── CONCEITOS.md
├── setup.py                        # Instalação
├── requirements.txt                # Dependências
└── .gitignore
```

## ⚡ Início Rápido

### 1️⃣ Testar com segurança
```bash
cd organizador-arquivos
python tests/teste_organizador.py
```

### 2️⃣ Organizar seus arquivos
```bash
python -m organizador_arquivos
```

### 3️⃣ Ver exemplos
```bash
python examples/exemplos_uso.py
```

### 4️⃣ Agendar (Windows)
```bash
python scripts/agendar.py
```

## 📋 Categorias Padrão

| Categoria | Extensões |
|-----------|-----------|
| 📄 Documentos | .pdf, .doc, .docx, .xlsx, .ppt |
| 🖼️ Imagens | .jpg, .png, .gif, .svg, .ico |
| 🎬 Vídeos | .mp4, .avi, .mkv, .mov |
| 🎵 Áudio | .mp3, .wav, .flac, .aac |
| 📦 Compactados | .zip, .rar, .7z, .tar |
| ⚙️ Executáveis | .exe, .msi, .app, .dmg |
| 💻 Código | .py, .js, .html, .css, .java |

## 🎓 Aprender

Ótimo projeto para aprender Python!

- **Manipulação de arquivos** com `pathlib` e `shutil`
- **Estruturas de dados** (dicionários, listas)
- **Loops e condicionais**
- **Funções e módulos**
- **Tratamento de erros**
- **Interfaces CLI**

Veja [CONCEITOS.md](docs/CONCEITOS.md) para um guia detalhado!

## ⚙️ Instalação

### Opção 1: Direto (sem instalação)
```bash
cd organizador-arquivos
python -m organizador_arquivos
```

### Opção 2: Instalar no sistema
```bash
cd organizador-arquivos
pip install -e .
```

Depois execute em qualquer lugar:
```bash
organizador-arquivos
```

## 🔧 Configuração

Customize em `config/config_customizado.py`:

```python
CATEGORIAS_CUSTOM = {
    'Minha Categoria': ['.ext1', '.ext2'],
    'Outra Categoria': ['.ext3', '.ext4'],
}
```

## 📞 Documentação

- **[INICIO_RAPIDO.md](docs/INICIO_RAPIDO.md)** - Comece em 3 minutos
- **[CONCEITOS.md](docs/CONCEITOS.md)** - Guia educativo
- **[exemplos_uso.py](examples/exemplos_uso.py)** - 6 exemplos práticos
- **[teste_organizador.py](tests/teste_organizador.py)** - Teste seguro

## ⚠️ Importante

- ✅ Arquivos são apenas **movidos**, não deletados
- ✅ Se houver duplicata, adiciona número automaticamente
- ✅ Ignora diretórios e arquivos ocultos
- ✅ Pede confirmação antes de organizar

## 🐛 Problemas?

| Problema | Solução |
|----------|---------|
| "ModuleNotFoundError" | Instale Python 3.6+ |
| "Permission denied" | Execute como Administrador |
| Arquivos não movidos | Verifique com `teste_organizador.py` |

## 📄 Licença

MIT License

## 🤝 Contribuir

Sugestões e melhorias são bem-vindas!

---

**Divirta-se organizando seus arquivos!** 🎉
