# 🚀 INÍCIO RÁPIDO

## Comece em 3 minutos!

### Passo 1️⃣ Teste primeiro (sem risco!)
```bash
cd organizador-arquivos
python tests/teste_organizador.py
```
✅ Cria arquivos fictícios  
✅ Mostra resultado da organização  
✅ Sem risco de perder dados  

### Passo 2️⃣ Organize seus arquivos
```bash
python -m organizador_arquivos
```
💡 Escolha: Downloads, Desktop ou outra pasta  
💡 Confirme digitando `sim`  
💡 Pronto!

### Passo 3️⃣ Ver exemplos
```bash
python examples/exemplos_uso.py
```
📚 6 exemplos diferentes de uso  

### Passo 4️⃣ Agendar (Windows)
```bash
python scripts/agendar.py
```
⏰ Organize automaticamente

---

## 📁 Estrutura Profissional

```
organizador-arquivos/          ← Raiz do projeto
├── src/                       ← Código-fonte
│   └── organizador_arquivos/
│       ├── __init__.py
│       ├── core.py            ← Lógica principal
│       ├── main.py            ← Interface CLI
│       └── scheduler.py       ← Agendamento
├── tests/                     ← Testes
│   └── teste_organizador.py
├── examples/                  ← Exemplos
│   └── exemplos_uso.py
├── scripts/                   ← Utilitários
│   └── agendar.py
├── config/                    ← Configurações
│   └── config_customizado.py
├── docs/                      ← Documentação
│   ├── README.md
│   ├── CONCEITOS.md
│   └── INICIO_RAPIDO.md
└── setup.py
```

## ✨ Arquivos Principais

| Arquivo | Descrição | Quando usar |
|---------|-----------|------------|
| `organizador_arquivos/main.py` | Interface principal | `python -m organizador_arquivos` |
| `teste_organizador.py` | Teste seguro | Primeira vez sempre! |
| `exemplos_uso.py` | 6 exemplos | Aprender a usar |
| `agendar.py` | Agendamento | Automatizar no Windows |
| `config_customizado.py` | Suas categorias | Personalizar |

## 🎯 Categorias (Padrão)

```
📄 Documentos  → .pdf, .doc, .docx, .xlsx, .ppt
🖼️ Imagens     → .jpg, .png, .gif, .svg
🎬 Vídeos      → .mp4, .avi, .mkv
🎵 Áudio       → .mp3, .wav, .flac
📦 Compactados → .zip, .rar, .7z
⚙️ Executáveis → .exe, .msi, .app
💻 Código      → .py, .js, .html, .css
```

## ❓ FAQ

**P: Deleta arquivos?**  
R: Não! Apenas move para pastas organizadas.

**P: Posso desfazer?**  
R: Os arquivos estão nas pastas, pode mover de volta.

**P: Funciona em Mac/Linux?**  
R: Sim! Exceto agendamento (só Windows).

**P: Posso customizar categorias?**  
R: Sim! Use `config_customizado.py`.

## 🔧 Troubleshooting

| Erro | Solução |
|------|---------|
| `ModuleNotFoundError` | Python 3.6+ necessário |
| `Permission denied` | Execute como Admin |
| Nada acontece | Teste com `teste_organizador.py` |

## 📚 Próximos Passos

### Para Iniciantes 🟢
1. Rode `teste_organizador.py`
2. Leia `docs/CONCEITOS.md`
3. Execute `exemplos_uso.py`

### Para Intermediários 🟡
1. Customize `config_customizado.py`
2. Organize sua própria pasta
3. Agende organização automática

### Para Avançados 🔴
1. Modifique `core.py` com nova lógica
2. Crie interface gráfica (tkinter)
3. Adicione sincronização na nuvem

---

**Vamos começar? Teste primeiro!** 🚀

```bash
python tests/teste_organizador.py
```
