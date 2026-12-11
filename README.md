# Command Helper (`chelper`)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20FreeBSD-blue.svg)](#ambientes-suportados)
[![Python](https://img.shields.io/badge/Python-3.7%2B-green.svg)](#instalação)
[![Commands](https://img.shields.io/badge/commands-13000%2B-orange.svg)](#a-base-de-comandos)

> O seu "manual de bolso" para a linha de comando. Escreva `chelper <comando>`
> e veja o que faz, como se usa e exemplos prontos a copiar — para
> **mais de 13 000 comandos** em vários sistemas e ferramentas.

Funciona em **Windows 10/11**, **Linux** (Fedora, Debian, Arch, FreeBSD) e em
sessões **SSH**. macOS não é suportado oficialmente.

```bash
chelper                         # lista todos os comandos disponíveis
chelp ls -l -a                  # atalho curto; explica 'ls' e os argumentos -l e -a
chelp git clone                 # explica o subcomando 'clone' do git
chelp ssh -p                    # explica a opção -p do ssh
chelp docker run                # combinação "<comando> <argumento>" também funciona
```

> `chelp` é um atalho para `chelper`. Ambos funcionam da mesma forma.

A ferramenta **deteta automaticamente** se o comando pertence ao sistema ou a
uma ferramenta — não precisa de indicar nada. Assim, `chelper ls` funciona
mesmo no Windows e `chelper dir` funciona no Linux.

---

## A base de comandos

Mais de **13 000 comandos**, cada um com descrição, exemplo real e argumentos
explicados. A base cobre:

- **Sistemas:** Windows (`cmd`, PowerShell), Linux (coreutils, processo, rede,
  disco, systemd), Debian (`apt`, `dpkg`), Fedora (`dnf`), FreeBSD (`pkg`, ZFS);
- **Ferramentas:** Git, SSH, Docker, Kubernetes, Terraform, Ansible, Python,
  npm, Go, Rust, bases de dados, editores e shells;
- **Combinações reais:** `git clone`, `docker run`, `openssl req`,
  `systemctl enable`, etc.

A base é descarregada e atualizada automaticamente a partir do GitHub.

---

## Instalação

### Online (recomendado)

O instalador obtém o programa diretamente do GitHub. Tenta primeiro descarregar
um binário; se não estiver disponível, descarrega o código-fonte e instala com
Python. O comando fica em `~/.commandhelper/bin`
(Windows: `%USERPROFILE%\.commandhelper\bin`).

**Windows** — abra o PowerShell e cole:

```powershell
irm https://raw.githubusercontent.com/VascoED/CommandHelper/main/install.ps1 | iex
```

Também pode descarregar `install.bat` e dar duplo clique.

**Linux / FreeBSD:**

```bash
curl -fsSL https://raw.githubusercontent.com/VascoED/CommandHelper/main/install.sh | sh
```

O comando fica reconhecido **logo após a instalação**, sem precisar de reabrir
o terminal: o instalador cria também um atalho `chelp` e wrappers nas pastas
que já estão no PATH da sessão atual. Se ainda assim não for reconhecido,
adicione `~/.commandhelper/bin` ao PATH e reabra o terminal.

### A partir do código-fonte

Requer **Python 3.7+** (biblioteca padrão; `pip` não é obrigatório).

```bash
git clone https://github.com/VascoED/CommandHelper.git
cd CommandHelper

python setup.py            # Windows
python3 setup.py           # Linux / FreeBSD
```

O `setup.py` descarrega os JSONs padrão, cria a pasta para comandos
personalizados e instala o comando em `~/.commandhelper/bin`.

---

## Desinstalar

**Windows:**

```powershell
.\install.ps1 -Uninstall
# Para manter os comandos personalizados:
.\install.ps1 -Uninstall -KeepData
```

**Linux / FreeBSD:**

```bash
sh install.sh --uninstall
# Para manter os comandos personalizados:
sh install.sh --uninstall --keep-data
```

Se instalou a partir do código-fonte: `python setup.py --uninstall`
(remove apenas o comando, mantém os dados).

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

Cada resultado mostra o que o comando faz, um exemplo completo e a explicação
de cada argumento.

### Atualizações automáticas

Ao rodar, a ferramenta verifica silenciosamente se os comandos têm mais de
**7 dias** e atualiza-os a partir do GitHub (se houver rede). Use `--check`
para forçar ou `--offline` para desativar. Falhas de rede nunca interrompem
o uso — o cache local continua a funcionar.

---

## Comandos personalizados

Pode criar os seus próprios comandos em `~/.commandhelper/custom/`:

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

## Resolução de problemas

| Sintoma | Solução |
| :--- | :--- |
| `chelper: comando não reconhecido` | Adicione `~/.commandhelper/bin` ao PATH e reabra o terminal. |
| `Comando não encontrado` | Rode `chelper --lista`; se a base estiver vazia, rode `python setup.py --force`. |
| Caracteres estranhos na saída (Windows) | Use Windows Terminal ou defina `chcp 65001`; a CLI já força UTF-8. |
| Atualização automática falha | Sem rede, usa o cache local. Force com `chelper --check` quando houver rede. |
| `python` não encontrado no Windows | Instale Python 3.7+ em https://www.python.org/downloads/ e marque "Add Python to PATH". |

---

## Ambientes suportados

| Sistema | Suporte |
| :--- | :--- |
| Windows 10/11 | Sim |
| Windows SSH (tool) | Sim |
| Fedora / Debian / Arch / FreeBSD | Sim |
| macOS | Não suportado oficialmente |

## Licença

Distribuído sob a licença **MIT** — ver [`LICENSE`](LICENSE).

Projeto: https://github.com/VascoED/CommandHelper
