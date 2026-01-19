# 📂 Organizador de Arquivos em Python

Script desenvolvido em **Python** para organizar automaticamente arquivos em pastas de acordo com o tipo (imagens, documentos, planilhas, arquivos compactados, etc.).

Projeto criado com foco em **automação**, organização de arquivos e uso de argumentos de linha de comando.

---

## 🚀 Como Usar

### 📥 Instalação

```bash
git clone https://github.com/Pedr88/organizador_arquivos
cd organizador_arquivos
```

---

### ▶️ Execução

Organizar a pasta **Downloads** (padrão):

```bash
python main.py
```

Organizar outra pasta:

```bash
python main.py --folder "C:\Users\user\Desktop"
```

Executar em modo de simulação (sem mover arquivos):

```bash
python main.py --dry-run
```

---

## ⚙️ Opções Disponíveis

- `--folder` *`caminho`*  
  Pasta a ser organizada (padrão: `~/Downloads`)
- `--dry-run`  
  Simula a execução sem mover os arquivos
- `--log-level` *`nível`*  
  Nível de detalhamento dos logs: `DEBUG` | `INFO` | `WARNING` | `ERROR`

---

## 📦 Pastas Criadas

- **Imagens**: `.jpg`, `.png`, `.gif`
- **Documentos**: `.pdf`, `.docx`, `.txt`
- **Planilhas**: `.xlsx`, `.csv`
- **Compactados**: `.zip`, `.rar`
- *(Lista completa de extensões disponível no código)*

---

## 🛠️ Tecnologias Utilizadas

- **Python**
- Bibliotecas padrão do Python (`os`, `shutil`, `argparse`, `logging`)

---

## 📚 O que foi praticado neste projeto

- Automação de tarefas com Python
- Manipulação de arquivos e diretórios
- Uso de argumentos de linha de comando
- Organização e categorização de arquivos
- Logging e execução em modo seguro (`dry-run`)

---

## 📌 Observações

Projeto desenvolvido com fins educacionais e práticos, com foco em aprendizado e automação de tarefas do dia a dia.
