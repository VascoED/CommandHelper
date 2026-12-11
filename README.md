# Command Helper (`chelper`)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20FreeBSD-blue.svg)](README.md#ambientes-suportados)
[![Python](https://img.shields.io/badge/Python-3.7%2B-green.svg)](README.md#instalação-a-partir-do-source)
[![Commands](https://img.shields.io/badge/commands-13000%2B-orange.svg)](data/commands)

> O seu "manual de bolso" para a linha de comando. Escreva `chelper <comando>`
> e veja o que faz, como se usa e exemplos prontos a copiar — para
> **mais de 13 000 comandos** em vários sistemas e ferramentas.

Funciona em **Windows 10/11**, **Linux** (Fedora, Debian, Arch, FreeBSD) e em
sessões **SSH**. macOS não é suportado oficialmente.

```bash
chelper                         # lista todos os comandos disponíveis
chelper ls -l -a                # explica 'ls' e os argumentos -l e -a
chelper git clone               # explica o subcomando 'clone' do git
chelper ssh -p                  # explica a opção -p do ssh
chelper docker run              # combinação "<comando> <argumento>" também funciona
```

A ferramenta **deteta automaticamente** se o comando pertence ao sistema ou a
uma ferramenta — não precisa de indicar nada. A ordem de pesquisa é:

1. Comandos **personalizados** do utilizador (`~/.commandhelper/custom/`);
2. Sistema operativo detetado (Windows, Linux/Debian/Fedora, FreeBSD);
3. Ferramentas (git, ssh, python, docker, kubectl, ...);
4. Restantes sistemas e a base massiva de comandos.

Assim, `chelper ls` funciona mesmo no Windows e `chelper dir` funciona no Linux.

---

## Conteúdo da base de comandos

| Ficheiro | Conteúdo |
| :--- | :--- |
| `linux_commands.json` | Coreutils, processo, rede, disco, systemd, compilação |
| `windows_commands.json` | `cmd`, PowerShell, rede, serviços, winget/choco/scoop |
| `freebsd_commands.json` | `pkg`, ZFS, rc.conf, PF |
| `debian_commands.json` | `apt`, `dpkg`, `systemctl`, `ip`, `ss`, `tar` |
| `fedora_commands.json` | `dnf`, `systemctl`, `ip`, `ss`, `ps`, `top` |
| `git_commands.json` | Git (clone, commit, rebase, worktree, ...) |
| `ssh_commands.json` | SSH, scp, sftp, ssh-agent, tunéis |
| `python_commands.json` | Python, pip, venv, pytest, mypy |
| `ferramentas_commands.json` | Docker, kubectl, Terraform, Ansible, npm, cargo, Go, ... |
| `comandos_extras.json` | Shells, editores, bases de dados, segurança, multimédia |
| `mass_*.json` (4 ficheiros) | **~12 700 comandos reais** e combinações `<comando> <argumento>` |

No total: **mais de 13 000 comandos**, cada um com descrição, exemplo e
argumentos explicados. A base é gerada por `tools/generate_commands.py` a
partir de catálogos de comandos genuínos — ver a secção
[Manutenção da base](#manutenção-da-base).

---

## Instalação online (recomendado)

Os instaladores obtêm o programa diretamente do GitHub. Tentam primeiro
descarregar um **binário** de uma Release; se ainda não houver binário
publicado, descarregam o **source code** e instalam com Python. O comando
fica em `~/.commandhelper/bin` (Windows: `%USERPROFILE%\.commandhelper\bin`).

**Windows** (PowerShell):

```powershell
irm https://raw.githubusercontent.com/VascoED/CommandHelper/main/install.ps1 | iex
# Ou, com duplo clique: install.bat
# Opções: -Force (substitui), -Source (força source), -NoPath,
#         -Uninstall (remove), -KeepData (com -Uninstall mantém dados)
```

**Linux / FreeBSD** (sh/curl):

```bash
curl -fsSL https://raw.githubusercontent.com/VascoED/CommandHelper/main/install.sh | sh
# Opções: sh install.sh --force | --source | --no-path | --uninstall | --keep-data
```

**Desinstalar** (remove o comando e pergunta se quer apagar os dados):

```powershell
# Windows
irm https://raw.githubusercontent.com/VascoED/CommandHelper/main/install.ps1 | iex -Uninstall
# Ou localmente: .\install.ps1 -Uninstall
```

```bash
# Linux / FreeBSD
sh install.sh --uninstall
# Para manter os JSONs personalizados: --uninstall --keep-data
```

Ou, se instalou a partir do source: `python setup.py --uninstall` (remove
apenas o comando, mantém os dados).

Depois adicione `~/.commandhelper/bin` ao PATH (o instalador avisa e tenta
fazê-lo automaticamente).

---

## Instalação a partir do source

Requer **Python 3.7+** (apenas biblioteca padrão; `pip` não é obrigatório).

```bash
git clone https://github.com/VascoED/CommandHelper.git
cd CommandHelper

python setup.py            # Windows
python3 setup.py           # Linux / FreeBSD
```

O `setup.py` instala o comando em `~/.commandhelper/bin` por omissão
(use `--install-dir DIR` para outro destino).

O `setup.py`:

1. Descarrega os JSONs padrão de
   `https://raw.githubusercontent.com/VascoED/CommandHelper/main/data/commands`
   para `~/.commandhelper/commands`.
2. Cria a pasta `~/.commandhelper/custom/` para os seus JSONs.
3. Instala o comando `chelper` em `~/.commandhelper/bin` (o mesmo destino
   dos instaladores online).

Opções:

```bash
python setup.py --no-wrapper        # apenas descarrega os JSONs
python setup.py --force             # substitui JSONs existentes
python setup.py --url URL           # usa outra URL base
python setup.py --install-dir DIR   # destino alternativo do comando
python setup.py --uninstall         # remove o comando 'chelper'
python setup.py --timeout 30        # define timeout de rede
```

Se o GitHub estiver indisponível, o setup usa automaticamente os JSONs
incluídos no repositório (`data/commands/`). A ferramenta nunca fica sem
comandos.

> **PATH:** o próprio `setup.py` e os instaladores avisam e tentam adicionar
> `~/.commandhelper/bin` ao PATH. Para fazer manualmente:
>
> ```bash
> # Linux / FreeBSD
> echo 'export PATH="$PATH:$HOME/.commandhelper/bin"' >> ~/.bashrc && source ~/.bashrc
> ```
>
> ```powershell
> # Windows (PowerShell, permanente para o utilizador)
> [Environment]::SetEnvironmentVariable('Path', $env:Path + ';$env:USERPROFILE\.commandhelper\bin', 'User')
> ```

---

## Utilização

```bash
chelper                            # lista tudo
chelper --lista                    # idem
chelper <comando>                  # ajuda completa do comando
chelper <comando> <argumentos...>  # só os argumentos pedidos
chelper --plataforma linux ls -l   # força uma plataforma
chelper --offline ls               # não verifica atualizações
chelper --check ls                 # força verificação de atualizações
chelper -h                         # ajuda da própria ferramenta
```

Argumentos começando por `-`, `--` ou `/` são aceites normalmente:

```bash
chelper ls -l -a
chelper ssh -p -i
chelper dir /b /s
chelper systemctl enable --now
```

### Atualizações automáticas

Ao rodar, a ferramenta verifica silenciosamente se os JSONs têm mais de
**7 dias** e atualiza-os a partir do GitHub (se houver rede). Use `--check`
para forçar ou `--offline` para desativar. Falhas de rede nunca interrompem
o uso — o cache local continua a funcionar.

### JSONs personalizados

Coloque os seus ficheiros em `~/.commandhelper/custom/`:

```
~/.commandhelper/custom/meus_comandos.json
```

Têm **precedência máxima**: se definir `ls`, a sua versão é usada em vez da
padrão. São detetados automaticamente. Formato:

```json
{
    "meucmd": {
        "name": "meucmd",
        "description": "O que o comando faz.",
        "complete_command_to_use": "meucmd --fazer",
        "args": {
            "--fazer": {
                "how_to_use": "O que este argumento faz.",
                "complete_command_to_use": "meucmd --fazer"
            }
        }
    }
}
```

Notas:

- `-path`, `--path` e `path` são tratados como o mesmo argumento;
- nomes com espaço (ex.: `"git clone"`) representam combinações
  `<comando> <argumento>`;
- ficheiros com BOM UTF-8 são aceites (compatíveis com o PowerShell).

---

## Gerar milhares de comandos com uma IA

O ficheiro [`PROMPT_PARA_IA.md`](PROMPT_PARA_IA.md) contém um prompt pronto:
copie-o para um assistente de IA para gerar ficheiros JSON com milhares de
comandos no formato exato da ferramenta. Inclui regras de formato, a lista de
comandos a cobrir por área e dicas para gerar em lotes e juntar os resultados.

## Gerar binários (builder)

O `builder.py` cria executáveis **one-file** com PyInstaller e/ou Nuitka para a
plataforma atual e empacota-os prontos para publicar nas GitHub Releases —
são exatamente estes pacotes que os instaladores online descartam primeiro.

```bash
pip install pyinstaller nuitka        # dependências

python builder.py --check             # verifica ferramentas
python builder.py --install-deps      # instala o que faltar
python builder.py                     # PyInstaller + Nuitka
python builder.py --tool pyinstaller  # só PyInstaller
python builder.py --clean             # limpa artefactos antes
```

Saída em `dist/`:

| Ficheiro | Conteúdo |
| :--- | :--- |
| `chelper-windows-x86_64-pyinstaller.zip` | `.exe` + setup local |
| `chelper-linux-x86_64-pyinstaller.tar.gz` | binário ELF + setup local |
| `chelper-*-nuitka.*` | variante Nuitka |

Cada pacote contém o binário com o nome canónico `chelper` / `chelper.exe`
e uma cópia do source com `setup.py` como fallback. Publique os ficheiros em
**Releases** com esses nomes exatos para que os instaladores os encontrem.

---

## Manutenção da base

Os JSONs em `data/commands/` são gerados por `tools/generate_commands.py`:

```bash
python tools/generate_commands.py
```

Os módulos em `tools/` contêm os catálogos:

| Módulo | Conteúdo |
| :--- | :--- |
| `gen_linux.py` | Comandos Linux/Unix com argumentos reais |
| `gen_windows.py` | `cmd` e PowerShell |
| `gen_tools.py` | Git, Docker, Kubernetes, cloud, linguagens |
| `gen_extra.py` | Shells, editores, BD, segurança, multimédia |
| `gen_mass.py` | Catálogo massivo + combinações `<comando> <argumento>` |
| `more_names.py` | Nomes de executáveis reais por área |

Depois de gerar, faça commit/push de `data/commands/` para o GitHub e a
atualização automática distribui os novos comandos a todos os utilizadores.

---

## Estrutura

```
CommandHelper.py          # CLI: chelper
setup.py                  # setup local: descarrega JSONs + cria comando
install.sh                # instalador online Linux/FreeBSD
install.ps1               # instalador online Windows (PowerShell)
install.bat               # wrapper .bat para install.ps1
builder.py                # gera binários e pacotes de Release
release.py                # publica Release com apenas os assets existentes
README.md                 # esta documentação
PROMPT_PARA_IA.md         # prompt para gerar grandes bases de comandos
core/
  paths.py                # caminhos partilhados (bin, commands, custom)
  cache/__init__.py       # leitura/escrita dos JSONs e pastas
  helper/__init__.py      # deteção de SO, busca e formatação
  update.py               # atualização automática via GitHub
  logger/__init__.py
data/commands/            # JSONs padrão incluídos (fallback)
tools/                    # geradores da base de comandos
tests/
```

## Ambientes suportados

| Sistema | Suporte |
| :--- | :--- |
| Windows 10/11 | Sim |
| Windows SSH (tool) | Sim |
| Fedora / Debian / Arch / FreeBSD | Sim |
| macOS | Não suportado oficialmente |

## Publicar num repositório novo

Se está a criar o repositório do zero (por exemplo
`https://github.com/VascoED/CommandHelper`), este é o fluxo completo.
Todos os comandos estão prontos para **copy/paste** na secção
[Comandos Git úteis](#comandos-git-úteis).

Resumo:

```bash
# 1. Criar repo vazio no GitHub (via gh CLI) e fazer push do código local
gh repo create VascoED/CommandHelper --public --source=. --remote=origin --push

# 2. Ou, se o repo já existe no GitHub:
git remote add origin https://github.com/VascoED/CommandHelper.git
git branch -M main
git push -u origin main
```

Depois de publicar, rode os **instaladores online** para confirmar que o
fallback por source funciona. Para ativar o download de binário, crie uma
Release com os pacotes gerados pelo builder.

---

## Publicar binários (GitHub Releases)

Os instaladores procuram primeiro um binário na Release **latest**. Para
publicar:

1. Gere os pacotes com `python builder.py` (ver [Gerar binários](#gerar-binários-builder)).
2. Crie uma tag e uma Release com os ficheiros de `dist/`:

```bash
git tag -a v1.0.0 -m "Command Helper v1.0.0"
git push origin v1.0.0

# Publica apenas os assets que realmente existem em dist/
python release.py --tag v1.0.0

# Ou ver o comando exato antes de publicar:
python release.py --tag v1.0.0 --dry-run
```

> **Importante:** não use `gh release create v1.0.0 dist/*.zip dist/*.tar.gz`
> — se só existir um dos formatos, o `gh` falha com `no matches found`.
> O `release.py` deteta automaticamente os ficheiros existentes e monta o
> comando correto (ou publica diretamente se o `gh` estiver disponível).

Nomes de asset esperados pelo instalador (um por sistema/empacotador):

| Asset | Instalador |
| :--- | :--- |
| `chelper-windows-x86_64-pyinstaller.zip` | `install.ps1` / `install.bat` |
| `chelper-windows-x86_64-nuitka.zip` | fallback no Windows |
| `chelper-linux-x86_64-pyinstaller.tar.gz` | `install.sh` |
| `chelper-linux-x86_64-nuitka.tar.gz` | fallback no Linux |

Se não publicar Release, os instaladores **caem automaticamente para o
source code** — a instalação continua a funcionar.

---

## Resolução de problemas

| Sintoma | Solução |
| :--- | :--- |
| `chelper: comando não reconhecido` | Adicione `~/.commandhelper/bin` ao PATH (ver aviso no setup) e reabra o terminal. |
| `Comando não encontrado` | Rode `chelper --lista`; se a base estiver vazia, rode `python setup.py --force`. |
| Caracteres estranhos na saída (Windows) | Use Windows Terminal ou defina `chcp 65001`; a CLI já força UTF-8. |
| Atualização automática falha | Sem rede, usa o cache local. Force com `chelper --check` quando houver rede. |
| Instalador não descarrega binário | Ainda não há Release; é normal — cai para source automaticamente. |
| `python` não encontrado no Windows | Instale Python 3.7+ em https://www.python.org/downloads/ e marque "Add Python to PATH". |
| Permissão negada no binário Linux | O instalador aplica `chmod +x`; se necessário: `chmod +x ~/.commandhelper/bin/chelper`. |

---

## Comandos Git úteis

> Cole estes comandos num terminal na pasta do projeto. Ajuste a URL se o
> repositório tiver outro nome.

**Primeira publicação (repo já criado no GitHub, vazio):**

```bash
cd CommandHelper
git init
git add -A
git commit -m "Initial import: Command Helper with 13k commands, installers and builder"
git branch -M main
git remote add origin https://github.com/VascoED/CommandHelper.git
git push -u origin main
```

**Se o repositório já tem este histórico (caso atual):**

```bash
cd CommandHelper
git remote -v                        # confirma origin
git status -sb                       # vê se está "ahead"
git push -u origin main
```

**Criar repo e publicar de uma vez com `gh`:**

```bash
gh auth login
gh repo create VascoED/CommandHelper --public --source=. --remote=origin --push
```

**Fluxo de trabalho diário:**

```bash
git status                           # o que mudou
git add -A
git commit -m "Descrição da alteração"
git push origin main
```

**Atualizar a base de comandos e publicar:**

```bash
python tools/generate_commands.py
python tools/count.py 2>/dev/null || python -c "import glob,json;print(sum(len(json.load(open(f,encoding='utf-8-sig'))) for f in glob.glob('data/commands/*.json')))"
git add data/commands tools
git commit -m "Regenerate command database"
git push origin main
```

**Criar Release com binários:**

```bash
git tag -a v1.0.0 -m "Release v1.0.0"
git push origin v1.0.0

# Publica só com os assets existentes (seguro em Windows e Linux)
python release.py --tag v1.0.0
```

Se o `gh` não estiver autenticado, o `release.py` mostra o comando exato
para copiar e colar — sem erro de `no matches found`.

**Clonar noutro computador:**

```bash
git clone https://github.com/VascoED/CommandHelper.git
cd CommandHelper
python setup.py            # Windows
python3 setup.py           # Linux / FreeBSD
```

**Comandos de recuperação úteis:**

```bash
git log --oneline -5                 # últimos commits
git diff                             # alterações ainda não stageadas
git restore <ficheiro>               # descartar alterações locais
git reset --soft HEAD~1              # desfazer último commit (manter ficheiros)
git pull --rebase origin main        # atualizar com alterações remotas
```

---

## Licença / contribuição

Contribuições são bem-vindas: adicione comandos aos catálogos em `tools/`,
rode o gerador e abra um pull request com os JSONs atualizados. Para uso
pessoal, prefira `~/.commandhelper/custom/` — não precisa de alterar o
repositório.

Licença: **MIT** — ver [`LICENSE`](LICENSE). Projeto:
https://github.com/VascoED/CommandHelper.
