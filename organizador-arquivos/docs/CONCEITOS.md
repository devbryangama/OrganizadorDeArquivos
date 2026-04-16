# 📚 CONCEITOS PYTHON

## Aprenda desenvolvendo!

Este guia explica cada conceito usado no projeto.

---

## 1️⃣ MÓDULOS E PACOTES

### Estrutura profissional
```
src/organizador_arquivos/
├── __init__.py          ← Torna pasta em pacote
├── core.py              ← Lógica principal
├── main.py              ← Interface
└── scheduler.py         ← Agendamento
```

### Importar do pacote
```python
# em main.py
from .core import organizar_arquivos  # Importa do mesmo pacote
```

---

## 2️⃣ PATHLIB - Caminhos profissionais

### Antigo (string - perigoso)
```python
caminho = "C:\\Users\\nome\\Downloads"
```

### Moderno (Path - profissional)
```python
from pathlib import Path

caminho = Path.home() / 'Downloads'  # Funciona em Windows/Mac/Linux

# Operações
pasta.exists()          # Existe?
pasta.is_dir()          # É pasta?
arquivo.suffix          # Extensão
arquivo.stem            # Nome sem extensão
```

---

## 3️⃣ DICIONÁRIOS - Chave → Valor

### Conceito
```python
CATEGORIAS = {
    'Imagens': ['.jpg', '.png', '.gif'],
    'Documentos': ['.pdf', '.doc'],
}
```

### Usar
```python
# Acessar
extensoes = CATEGORIAS['Imagens']  # ['.jpg', '.png', '.gif']

# Iterar
for categoria, extensoes in CATEGORIAS.items():
    print(f"{categoria}: {extensoes}")

# Verificar
if 'Imagens' in CATEGORIAS:
    print("Existe!")
```

---

## 4️⃣ FUNÇÕES - Código reutilizável

### Básica
```python
def obter_categoria(extensao):
    """Retorna categoria da extensão."""
    extensao = extensao.lower()
    
    for categoria, extensoes in CATEGORIAS.items():
        if extensao in extensoes:
            return categoria
    
    return 'Outros'
```

### Usar
```python
cat = obter_categoria('.jpg')   # 'Imagens'
cat = obter_categoria('.xyz')   # 'Outros'
```

---

## 5️⃣ LOOPS - Repetir código

### For com lista
```python
arquivos = ['foto.jpg', 'doc.pdf', 'musica.mp3']

for arquivo in arquivos:
    print(arquivo)
```

### For com dicionário
```python
for categoria, extensoes in CATEGORIAS.items():
    #   ↓         ↓
    # chave    valor
    print(f"{categoria}: {extensoes}")
```

### For com Path
```python
pasta = Path.home() / 'Downloads'

for arquivo in pasta.iterdir():
    print(arquivo.name)
```

---

## 6️⃣ CONDICIONAIS - Lógica

### If/Elif/Else
```python
extensao = '.jpg'

if extensao in CATEGORIAS['Imagens']:
    print("É imagem!")
elif extensao in CATEGORIAS['Documentos']:
    print("É documento!")
else:
    print("Desconhecido!")
```

### Operador IN
```python
lista = ['.jpg', '.png', '.gif']

if '.jpg' in lista:
    print("Encontrado!")
```

---

## 7️⃣ F-STRINGS - Formatação moderna

### Básico
```python
nome = "Maria"
idade = 25

msg = f"Olá {nome}, você tem {idade} anos"
print(msg)  # Olá Maria, você tem 25 anos
```

### Expressões
```python
preco = 19.99
print(f"Preço: R$ {preco:.2f}")  # .2f = 2 casas decimais

numero = 7
print(f"Maior que 5? {numero > 5}")  # True
```

---

## 8️⃣ TRY/EXCEPT - Tratamento de erros

### Conceito
```python
try:
    # Tenta fazer algo arriscado
    shutil.move(arquivo, destino)
except FileExistsError:
    # Se erro específico
    print("Arquivo já existe!")
except Exception as e:
    # Se qualquer outro erro
    print(f"Erro: {e}")
```

### Fluxo
1. Executa `try`
2. Se erro → vai para `except`
3. Continua normalmente

---

## 9️⃣ SHUTIL - Operações com arquivos

### Mover
```python
import shutil

shutil.move('fonte.txt', 'destino/arquivo.txt')
```

### Copiar
```python
shutil.copy('arquivo.txt', 'cópia.txt')
```

### Remover pasta
```python
import shutil
shutil.rmtree('/caminho/da/pasta')
```

---

## 🔟 IF __NAME__ == '__MAIN__'

### Profissional
```python
def main():
    """Função principal."""
    print("Executando!")

if __name__ == '__main__':
    main()
```

### Por quê?
- Permite **importar** sem executar
- Identifica se é arquivo **principal**
- Padrão **profissional**

### Exemplo
```python
# em outro_arquivo.py
from meu_modulo import main  # Não executa main()
main()  # Agora sim executa
```

---

## 📊 FLUXO DO PROJETO

```
Usuário escolhe pasta
    ↓
Validar pasta existe
    ↓
Listar todos os arquivos
    ↓
Para cada arquivo:
    ├─ Obter extensão
    ├─ Determinar categoria
    ├─ Criar pasta (se não existe)
    ├─ Mover arquivo
    └─ Mostrar resultado
    ↓
Resumo (quantos foram movidos)
```

---

## 🎯 EXERCÍCIOS

### Fácil 🟢
1. Adicione extensão `.md` na categoria Documentos
2. Modifique mensagem de sucesso

### Médio 🟡
3. Crie função que conta arquivos por categoria
4. Adicione validação de tamanho mínimo

### Difícil 🔴
5. Implemente histórico de operações
6. Crie desfazer (mover de volta)

---

## 💡 BOAS PRÁTICAS

✅ **Faça:**
- Use nomes descritivos
- Adicione docstrings
- Trate erros
- Organize em módulos

❌ **Evite:**
- Nomes genéricos (x, y, z)
- Código duplicado
- Ignorar erros
- Tudo em um arquivo

---

## 🔗 PRÓXIMOS PASSOS

1. Entenda cada módulo
2. Modifique e experimente
3. Crie suas próprias funções
4. Compartilhe o aprendizado

**Parabéns! Você agora domina estes conceitos!** 🎉
