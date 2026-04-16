# 🔐 Segurança

## 🛡️ Práticas de Segurança

### 1. Validação de Entrada

```python
if not pasta.exists():
    raise FileNotFoundError(f"Pasta {pasta} não existe")

if not pasta.is_dir():
    raise NotADirectoryError(f"{pasta} não é pasta")
```

### 2. Tratamento de Erros

```python
try:
    shutil.move(arquivo, destino)
except PermissionError:
    logger.error(f"Sem permissão: {arquivo}")
except Exception as e:
    logger.error(f"Erro: {e}")
```

### 3. Permissões

- Nunca use `sudo` sem necessidade
- Sempre pedir confirmação
- Logs detalhados de tudo

### 4. Backup

Recomendação: Fazer backup antes de organizar

---

## 🔒 Dados

- Nenhum dado é coletado
- Nenhum arquivo é enviado
- Tudo ocorre localmente
- Código aberto para verificação

---

## 📋 Vulnerabilidades

Encontrou vulnerabilidade? **Não abra issue pública!**

Envie email para: seu-email@exemplo.com

---

## ✅ Checklist de Segurança

- ✅ Código revisado
- ✅ Sem hard-coded passwords
- ✅ Sem coleta de dados
- ✅ Open source
- ✅ Tratamento de erros
- ✅ Validação de entrada

---

**Segurança é prioridade!**
