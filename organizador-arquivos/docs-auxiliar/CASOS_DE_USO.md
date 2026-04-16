# Guia para organizar seus arquivos com o Organizador

## 🎯 Caso de Uso 1: Organizar Downloads

```python
from organizador_arquivos import organizar_arquivos
from pathlib import Path

pasta = Path.home() / 'Downloads'
organizar_arquivos(pasta)
```

**Resultado:**
- 📄 Documentos/
- 🖼️ Imagens/
- 🎬 Vídeos/
- 🎵 Áudio/
- 📦 Compactados/

---

## 📌 Caso de Uso 2: Organizar com Categorias Customizadas

```python
from organizador_arquivos.core import CATEGORIAS
from pathlib import Path

# Customize as categorias
CATEGORIAS_CUSTOM = {
    'Trabalho': ['.xlsx', '.docx', '.pptx'],
    'Fotos': ['.jpg', '.png', '.gif'],
    'Música': ['.mp3', '.wav'],
}

# Use normalmente
organizador_arquivos(Path.home() / 'Downloads')
```

---

## 🔄 Caso de Uso 3: Dry Run (Simulação)

```python
from organizador_arquivos.core import obter_categoria
from pathlib import Path

pasta = Path.home() / 'Downloads'

for arquivo in pasta.iterdir():
    if arquivo.is_file():
        categoria = obter_categoria(arquivo.suffix)
        print(f"{arquivo.name} → {categoria}/")
```

---

## ⏰ Caso de Uso 4: Agendar Automático

```bash
python scripts/agendar.py
# Escolha: Diária/Semanal/Mensal
# Digite a hora: 14:30
```

---

## 🧪 Caso de Uso 5: Testar com Segurança

```bash
python tests/teste_organizador.py
```

Cria 20 arquivos fictícios, organiza e mostra resultado.

---

## 📊 Caso de Uso 6: Gerar Relatório

```python
from collections import defaultdict
from organizador_arquivos import CATEGORIAS, obter_categoria
from pathlib import Path

pasta = Path.home() / 'Downloads'
contagem = defaultdict(int)

for arquivo in pasta.iterdir():
    if arquivo.is_file():
        categoria = obter_categoria(arquivo.suffix)
        contagem[categoria] += 1

for categoria, qtd in sorted(contagem.items()):
    print(f"{categoria}: {qtd}")
```

---

## 💾 Caso de Uso 7: Integrar em Seu Código

```python
import sys
from pathlib import Path

# Adicionar ao path
sys.path.insert(0, str(Path(__file__).parent / 'organizador-arquivos' / 'src'))

# Importar e usar
from organizador_arquivos import organizar_arquivos

# Seu código aqui
organizador_arquivos(Path.home() / 'Downloads')
```

---

## 🔧 Dicas Profissionais

### Usando em Produção

```python
try:
    organizar_arquivos(pasta)
    print("✅ Sucesso!")
except PermissionError:
    print("❌ Sem permissão")
except Exception as e:
    print(f"❌ Erro: {e}")
```

### Batch Processing

```python
from pathlib import Path

pastas = [
    Path.home() / 'Downloads',
    Path.home() / 'Desktop',
    Path.home() / 'Documentos',
]

for pasta in pastas:
    if pasta.exists():
        print(f"Organizando: {pasta}")
        organizar_arquivos(pasta)
```

---

**Precisa de ajuda?** Veja docs/CONCEITOS.md ou exemplos/exemplos_uso.py
