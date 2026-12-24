# Organizador de Arquivos em Python

Ferramenta de linha de comando que organiza os arquivos de uma pasta em subpastas por tipo, como imagens, documentos, planilhas, vídeos e arquivos compactados. O objetivo do projeto é praticar automação de tarefas, manipulação de arquivos, logging e testes com Python.

## Funcionalidades

- Classificação por extensão, incluindo `.tar.gz`, sem distinguir maiúsculas e minúsculas.
- Simulação com `--dry-run` antes de mover arquivos.
- Preservação de arquivos quando já existe um destino com o mesmo nome; o conflito é registrado no log.
- Arquivos ocultos, links simbólicos e subpastas são ignorados.
- Logs de execução e resumo das operações.
- Cinco testes unitários com pastas temporárias.

## Requisitos

Python 3 e Git. Não há dependências externas.

## Instalação

```bash
git clone https://github.com/Pedr88/organizador-de-arquivos.git
cd organizador-de-arquivos
```

## Como usar

Por padrão, o programa organiza a pasta Downloads do usuário. **Comece sempre pela simulação, revise os destinos e mantenha um backup de arquivos importantes.**

```bash
python main.py --dry-run
```

Para especificar uma pasta:

```bash
python main.py --folder "C:\Users\user\Desktop" --dry-run
python main.py --folder ~/Downloads --dry-run
```

Após conferir o resultado, remova `--dry-run` para efetuar os movimentos:

```bash
python main.py --folder ~/Downloads
```

| Opção | Descrição |
| --- | --- |
| `--folder` | Pasta de origem (padrão: Downloads) |
| `--dry-run` | Simula os movimentos sem alterar os arquivos da pasta de origem |
| `--log-level` | Nível de log: DEBUG, INFO, WARNING ou ERROR |

Os arquivos sem extensão reconhecida vão para `others`. Se já houver um arquivo com o mesmo nome no destino, ambos permanecem onde estão. A execução cria ou atualiza `file_organizer.log` no diretório do script, inclusive em modo de simulação. Não compartilhe logs que contenham caminhos ou nomes de arquivos pessoais.

## Testes

```bash
python -m unittest -v
```

Os testes verificam classificação de extensões, colisões de nomes, simulação, pasta de destino inválida e arquivos ocultos/subpastas.

## Autor

Pedro Teixeira — [GitHub](https://github.com/Pedr88) · [LinkedIn](https://www.linkedin.com/in/pedro-teixeira-0833003a7/)
