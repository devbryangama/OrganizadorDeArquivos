# 🎓 Conceitos Python Explicados

## 1. Módulos e Pacotes

```python
# Estrutura
src/organizador_arquivos/
├─ __init__.py       # Torna em pacote
├─ core.py           # Módulo de lógica
└─ main.py           # Módulo de interface
```

**Importação:**
```python
from organizador_arquivos import organizar_arquivos
```

---

## 2. Pathlib (Caminhos Profissionais)

```python
from pathlib import Path

# Moderno
caminho = Path.home() / 'Downloads'

# vs Antigo
caminho = "C:\\Users\\nome\\Downloads"  # Problemático
```

---

## 3. Dicionários

```python
CATEGORIAS = {
    'Imagens': ['.jpg', '.png'],
    'Documentos': ['.pdf', '.doc'],
}

# Acessar
CATEGORIAS['Imagens']  # ['.jpg', '.png']

# Iterar
for categoria, extensoes in CATEGORIAS.items():
    print(categoria, extensoes)
```

---

## 4. Funções

```python
def obter_categoria(extensao):
    """Retorna categoria da extensão."""
    # ... lógica ...
    return 'Categoria'
```

---

## 5. Loops

```python
# Com listas
for arquivo in pasta.iterdir():
    print(arquivo)

# Com dicionários
for chave, valor in dic.items():
    print(chave, valor)
```

---

## 6. Condicionais

```python
if extensao in CATEGORIAS['Imagens']:
    print("É imagem!")
elif extensao in CATEGORIAS['Documentos']:
    print("É documento!")
else:
    print("Desconhecido!")
```

---

## 7. F-Strings

```python
nome = "Maria"
msg = f"Olá {nome}!"  # "Olá Maria!"
```

---

## 8. Try/Except

```python
try:
    shutil.move(arquivo, destino)
except FileExistsError:
    print("Arquivo existe!")
except Exception as e:
    print(f"Erro: {e}")
```

---

## 9. Shutil (Operações com Arquivos)

```python
import shutil

shutil.move('arquivo.txt', 'pasta/')
shutil.copy('arquivo.txt', 'cópia.txt')
```

---

## 10. If __name__ == '__main__'

```python
def main():
    print("Executando!")

if __name__ == '__main__':
    main()
```

Permite importar sem executar.

---

**Para mais detalhes, veja:** docs/CONCEITOS.md
