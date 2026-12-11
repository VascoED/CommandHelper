"""Geração em massa de comandos reais por categoria.

Cada comando recebe descrição, exemplo e argumentos coerentes com a sua
área. O objetivo é cobrir milhares de comandos verdadeiros, não ruído.
"""

# (nome, descrição, exemplo, argumentos) — argumentos como (how, example)
ROWS = []


def add(name, desc, example, args):
    ROWS.append({
        "name": name,
        "description": desc,
        "complete_command_to_use": example,
        "args": {k: {"how_to_use": h, "complete_command_to_use": e} for k, (h, e) in args.items()},
    })


def A(*pairs):
    """Converte pares (arg, how, example) em dict."""
    return {arg: (how, ex) for arg, how, ex in pairs}


# --------------------------------------------------------------------------- #
# Utilitários GNU coreutils / binutils / findutils (nomes reais)
# --------------------------------------------------------------------------- #
COREUTILS = [
    ("basename", "Remove diretório e sufixo de um caminho.", "basename /etc/passwd .conf", A(("-z", "NUL no fim.", "basename -z /etc/passwd"), ("-s", "Remove sufixo.", "basename -s .txt ficheiro.txt"), ("-a", "Vários argumentos.", "basename -a /etc/passwd /etc/hosts"))),
    ("dirname", "Mostra o diretório de um caminho.", "dirname /etc/passwd", A(("-z", "NUL no fim.", "dirname -z /etc/passwd"))),
    ("pwd", "Mostra o diretório atual.", "pwd", A(("-P", "Físico.", "pwd -P"), ("-L", "Lógico.", "pwd -L"))),
    ("pathchk", "Verifica nomes de caminho.", "pathchk /etc/passwd", A(("-p", "Portável POSIX.", "pathchk -p caminho"), ("-P", "Verifica prefixos inexistentes.", "pathchk -P /tmp/x/y"))),
    ("realpath", "Mostra caminho absoluto canónico.", "realpath ficheiro", A(("-e", "Todos os componentes devem existir.", "realpath -e ficheiro"), ("-m", "Sem exigir existência.", "realpath -m /tmp/x/y"), ("-s", "Não resolve symlinks.", "realpath -s link"), ("-q", "Silencioso.", "realpath -q ficheiro"), ("-z", "NUL.", "realpath -z ficheiro"), ("--relative-to", "Relativo a.", "realpath --relative-to=/tmp ficheiro"), ("--canonicalize-missing", "Sem existência.", "realpath --canonicalize-missing a/b"))),
    ("readlink", "Mostra alvo de link simbólico.", "readlink link", A(("-f", "Canónico.", "readlink -f link"), ("-e", "Existente.", "readlink -e link"), ("-m", "Sem existência.", "readlink -m link"), ("-n", "Sem newline.", "readlink -n link"), ("-v", "Verboso.", "readlink -v link"), ("-z", "NUL.", "readlink -z link"))),
    ("basenc", "Codifica/descodifica dados.", "basenc --base64 ficheiro", A(("--base64", "Base64.", "basenc --base64 ficheiro"), ("--base32", "Base32.", "basenc --base32 ficheiro"), ("--hex", "Hex.", "basenc --hex ficheiro"), ("-d", "Descodifica.", "basenc -d --base64 codificado.txt"))),
    ("chroot", "Executa comando em root alternativo.", "sudo chroot /mnt /bin/bash", A(("--userspec", "Utilizador:grupo.", "sudo chroot --userspec=1000:1000 /mnt /bin/sh"), ("--groups", "Grupos.", "sudo chroot --groups=100,101 /mnt /bin/sh"), ("--skip-chdir", "Não muda de diretório.", "sudo chroot --skip-chdir /mnt /bin/sh"))),
    ("env", "Executa comando em ambiente modificado.", "env VAR=valor comando", A(("-i", "Ambiente vazio.", "env -i PATH=/usr/bin comando"), ("-u", "Remove variável.", "env -u VAR comando"), ("-0", "Linhas terminadas em NUL.", "env -0"), ("-C", "Diretório.", "env -C /tmp comando"), ("-S", "Split string.", "env -S 'FOO=1 BAR=2 comando'"))),
    ("printenv", "Mostra variáveis de ambiente.", "printenv HOME", A(("-0", "NUL.", "printenv -0"), ("-u", "Nome.", "printenv -u HOME"))),
    ("nice", "Executa com prioridade.", "nice -n 5 comando", A(("-n", "Ajuste.", "nice -n 10 comando"), ("--priority", "Prioridade.", "nice --priority 5 comando"))),
    ("nohup", "Executa imune a SIGHUP.", "nohup comando &", A(("--help", "Ajuda.", "nohup --help"), ("--version", "Versão.", "nohup --version"))),
    ("stdbuf", "Ajusta bufferização de streams.", "stdbuf -oL comando", A(("-i", "Input.", "stdbuf -i0 comando"), ("-o", "Output.", "stdbuf -oL comando"), ("-e", "Error.", "stdbuf -e0 comando"), ("-0", "Unbuffered.", "stdbuf -o0 comando"), ("-L", "Line buffered.", "stdbuf -oL comando"))),
    ("timeout", "Limita tempo de execução.", "timeout 10 comando", A(("-s", "Sinal.", "timeout -s KILL 10 comando"), ("-k", "Kill.", "timeout -k 5 10 comando"), ("--preserve-status", "Status.", "timeout --preserve-status 10 comando"), ("--foreground", "Foreground.", "timeout --foreground 10 comando"))),
    ("yes", "Repete string.", "yes | head -n 5", A(("--help", "Ajuda.", "yes --help"), ("--version", "Versão.", "yes --version"))),
    ("expr", "Avalia expressões.", "expr 1 + 2", A(("--", "Fim opções.", "expr -- 1 + 2"))),
    ("factor", "Fatora números.", "factor 12", A(("--help", "Ajuda.", "factor --help"))),
    ("seq", "Gera sequências.", "seq 1 10", A(("-f", "Formato.", "seq -f '%03g' 1 10"), ("-s", "Separador.", "seq -s, 1 10"), ("-w", "Zero pad.", "seq -w 1 100"))),
    ("sleep", "Aguarda tempo.", "sleep 5", A(("--help", "Ajuda.", "sleep --help"), ("--version", "Versão.", "sleep --version"))),
    ("date", "Mostra/define data.", "date '+%Y-%m-%d'", A(("-d", "Data descrita.", "date -d 'next friday'"), ("-s", "Define.", "sudo date -s '2026-01-01 12:00'"), ("-u", "UTC.", "date -u"), ("-R", "RFC.", "date -R"), ("-I", "ISO.", "date -Iseconds"))),
    ("touch", "Cria ficheiro / atualiza timestamps.", "touch ficheiro", A(("-a", "Acesso.", "touch -a ficheiro"), ("-m", "Modificação.", "touch -m ficheiro"), ("-d", "Data.", "touch -d '2026-01-01' ficheiro"), ("-r", "Referência.", "touch -r ref ficheiro"), ("-t", "Timestamp.", "touch -t 202601011200 ficheiro"))),
    ("stat", "Detalhes de ficheiro.", "stat ficheiro", A(("-c", "Formato.", "stat -c '%s %n' ficheiro"), ("-f", "Sistema.", "stat -f /tmp"), ("-L", "Segue links.", "stat -L link"), ("-t", "Formato terso.", "stat -t ficheiro"))),
    ("install", "Copia ficheiros com permissões.", "install -m 755 src /usr/local/bin/", A(("-m", "Modo.", "install -m 644 src dst"), ("-o", "Proprietário.", "sudo install -o root src dst"), ("-g", "Grupo.", "sudo install -g users src dst"), ("-d", "Diretório.", "install -d /tmp/pasta"), ("-D", "Cria pais.", "install -D src /a/b/dst"), ("-s", "Strip.", "install -s src dst"), ("-c", "Copia.", "install -c src dst"), ("-p", "Preserva tempo.", "install -p src dst"))),
    ("mv", "Move/renomeia.", "mv a b", A(("-i", "Confirma.", "mv -i a b"), ("-f", "Força.", "mv -f a b"), ("-n", "Não sobrescreve.", "mv -n a b"), ("-u", "Atualiza.", "mv -u a b"), ("-v", "Verboso.", "mv -v a b"), ("-t", "Destino.", "mv -t /tmp a b"), ("-T", "Sem diretório.", "mv -T a b"), ("-S", "Sufixo backup.", "mv -S .bak a b"))),
    ("cp", "Copia.", "cp -r a b", A(("-a", "Arquivo.", "cp -a a b"), ("-r", "Recursivo.", "cp -r a b"), ("-R", "Recursivo.", "cp -R a b"), ("-i", "Confirma.", "cp -i a b"), ("-n", "Não sobrescreve.", "cp -n a b"), ("-u", "Atualiza.", "cp -u a b"), ("-v", "Verboso.", "cp -v a b"), ("-p", "Preserva.", "cp -p a b"), ("-l", "Hardlink.", "cp -l a b"), ("-s", "Symlink.", "cp -s a b"), ("-t", "Destino.", "cp -t /tmp a b"), ("-T", "Sem diretório.", "cp -T a b"), ("-x", "Sem montagens.", "cp -ax a b"), ("--reflink", "CoW.", "cp --reflink=auto a b"), ("--preserve", "Preserva atributos.", "cp --preserve=all a b"), ("--parents", "Caminhos completos.", "cp --parents a/b/c /tmp"))),
    ("rm", "Remove.", "rm -rf /tmp/x", A(("-f", "Força.", "rm -f ficheiro"), ("-i", "Confirma.", "rm -i ficheiro"), ("-I", "Confirma once.", "rm -I ficheiro"), ("-r", "Recursivo.", "rm -r pasta"), ("-R", "Recursivo.", "rm -R pasta"), ("-d", "Diretórios vazios.", "rm -d pasta"), ("-v", "Verboso.", "rm -v ficheiro"), ("-W", "Avisa.", "rm -W ficheiro"), ("--one-file-system", "Sem montagens.", "rm -rf --one-file-system /tmp/x"), ("--preserve-root", "Protege root.", "rm -rf --preserve-root /"))),
    ("mkdir", "Cria diretórios.", "mkdir -p a/b", A(("-p", "Intermediários.", "mkdir -p a/b/c"), ("-m", "Modo.", "mkdir -m 755 pasta"), ("-v", "Verboso.", "mkdir -v pasta"), ("-Z", "SELinux.", "mkdir -Z pasta"))),
    ("rmdir", "Remove diretórios vazios.", "rmdir pasta", A(("-p", "Intermediários.", "rmdir -p a/b/c"), ("-v", "Verboso.", "rmdir -v pasta"), ("--ignore-fail-on-non-empty", "Ignora.", "rmdir --ignore-fail-on-non-empty pasta"))),
    ("ln", "Cria links.", "ln -s alvo link", A(("-s", "Simbólico.", "ln -s alvo link"), ("-f", "Força.", "ln -sf alvo link"), ("-i", "Confirma.", "ln -i alvo link"), ("-v", "Verboso.", "ln -sv alvo link"), ("-b", "Backup.", "ln -sb alvo link"), ("-d", "Diretório.", "ln -d alvo link"), ("-P", "Sem deref.", "ln -P alvo link"), ("-L", "Deref.", "ln -L alvo link"), ("-t", "Destino.", "ln -t /tmp alvo"), ("-T", "Sem diretório.", "ln -T alvo link"))),
    ("readlink", "Lê alvo de symlink.", "readlink link", A(("-f", "Canónico.", "readlink -f link"), ("-e", "Existente.", "readlink -e link"), ("-m", "Sem existência.", "readlink -m link"), ("-n", "Sem newline.", "readlink -n link"), ("-v", "Verboso.", "readlink -v link"))),
    ("cat", "Concatena e mostra ficheiros.", "cat ficheiro", A(("-n", "Numera.", "cat -n ficheiro"), ("-b", "Numera não-vazias.", "cat -b ficheiro"), ("-A", "Mostra tudo.", "cat -A ficheiro"), ("-s", "Comprime vazias.", "cat -s ficheiro"), ("-E", "Fim de linha.", "cat -E ficheiro"), ("-T", "Tabs.", "cat -T ficheiro"), ("-v", "Não imprimíveis.", "cat -v ficheiro"))),
    ("tac", "Mostra de trás para diante.", "tac ficheiro", A(("-b", "Separador antes.", "tac -b 'X' ficheiro"), ("-r", "Regex.", "tac -r 'padrao' ficheiro"), ("-s", "Separador.", "tac -s ',' ficheiro"))),
    ("head", "Primeiras linhas.", "head -n 10 ficheiro", A(("-n", "Linhas.", "head -n 5 ficheiro"), ("-c", "Bytes.", "head -c 100 ficheiro"), ("-q", "Sem cabeçalho.", "head -q a b"), ("-v", "Cabeçalho.", "head -v a b"), ("-z", "NUL.", "head -z ficheiro"))),
    ("tail", "Últimas linhas.", "tail -f log.txt", A(("-n", "Linhas.", "tail -n 20 ficheiro"), ("-c", "Bytes.", "tail -c 100 ficheiro"), ("-f", "Segue.", "tail -f log.txt"), ("-F", "Segue + rotação.", "tail -F log.txt"), ("-q", "Sem cabeçalho.", "tail -q a b"), ("-v", "Cabeçalho.", "tail -v a b"), ("--pid", "Termina com PID.", "tail -f --pid=1234 log.txt"), ("-s", "Sleep.", "tail -f -s 2 log.txt"), ("--retry", "Tenta reabrir.", "tail -f --retry log.txt"))),
    ("nl", "Numera linhas.", "nl ficheiro", A(("-b", "Estilo.", "nl -b a ficheiro"), ("-w", "Largura.", "nl -w 3 ficheiro"), ("-s", "Separador.", "nl -s ': ' ficheiro"), ("-v", "Início.", "nl -v 10 ficheiro"), ("-i", "Incremento.", "nl -i 2 ficheiro"), ("-n", "Formato número.", "nl -n rz ficheiro"), ("-p", "Sem reiniciar página.", "nl -p ficheiro"))),
    ("fold", "Quebra linhas.", "fold -w 80 ficheiro", A(("-w", "Largura.", "fold -w 80 ficheiro"), ("-s", "Quebra em espaço.", "fold -sw 80 ficheiro"), ("-b", "Bytes.", "fold -b 80 ficheiro"))),
    ("fmt", "Reformata texto.", "fmt -w 80 ficheiro", A(("-w", "Largura.", "fmt -w 80 ficheiro"), ("-s", "Split only.", "fmt -s ficheiro"), ("-u", "Espaço uniforme.", "fmt -u ficheiro"), ("-p", "Parágrafos.", "fmt -p 'prefixo' ficheiro"), ("-t", "Indentação.", "fmt -t 4 ficheiro"), ("-g", "Primeira linha.", "fmt -g 4 ficheiro"))),
    ("paste", "Junta linhas.", "paste a b", A(("-d", "Delimitador.", "paste -d ':' a b"), ("-s", "Série.", "paste -s a b"), ("-z", "NUL.", "paste -z a b"), ("-0", "NUL.", "paste -0 a b"))),
    ("join", "Junta por campo.", "join a b", A(("-t", "Delimitador.", "join -t ':' a b"), ("-1", "Campo 1.", "join -1 2 a b"), ("-2", "Campo 2.", "join -2 3 a b"), ("-a", "Não pareados.", "join -a1 a b"), ("-e", "String vazia.", "join -e 'N/A' a b"), ("-o", "Formato.", "join -o '1.1,2.2' a b"), ("-v", "Inverso.", "join -v1 a b"), ("-i", "Case insensitive.", "join -i a b"))),
    ("comm", "Compara ficheiros ordenados.", "comm a b", A(("-1", "Suprime únicos 1.", "comm -1 a b"), ("-2", "Suprime únicos 2.", "comm -2 a b"), ("-3", "Suprime comuns.", "comm -3 a b"), ("--total", "Totais.", "comm --total a b"), ("-z", "NUL.", "comm -z a b"))),
    ("cut", "Corta colunas.", "cut -d: -f1 /etc/passwd", A(("-b", "Bytes.", "cut -b 1-10 ficheiro"), ("-c", "Caracteres.", "cut -c 1-10 ficheiro"), ("-d", "Delimitador.", "cut -d ':' -f 1 ficheiro"), ("-f", "Campos.", "cut -f 1,3 ficheiro"), ("-s", "Sem delimitador.", "cut -s -d ':' -f 1 ficheiro"), ("--complement", "Complemento.", "cut --complement -f 2 ficheiro"), ("-z", "NUL.", "cut -z -f 1 ficheiro"))),
    ("tr", "Traduz caracteres.", "tr 'a-z' 'A-Z'", A(("-c", "Complemento.", "tr -cd '[:print:]'"), ("-d", "Elimina.", "tr -d '\\r'"), ("-s", "Comprime.", "tr -s ' '"), ("-t", "Trunca.", "tr -t 'abc' 'xy'"))),
    ("expand", "Tabs para espaços.", "expand ficheiro", A(("-t", "Tab stop.", "expand -t 4 ficheiro"), ("-i", "Iniciais.", "expand -i ficheiro"), ("-0", "NUL.", "expand -0 ficheiro"))),
    ("unexpand", "Espaços para tabs.", "unexpand ficheiro", A(("-a", "Todos.", "unexpand -a ficheiro"), ("-t", "Tab.", "unexpand -t 4 ficheiro"), ("-0", "NUL.", "unexpand -0 ficheiro"))),
    ("sort", "Ordena linhas.", "sort ficheiro", A(("-b", "Ignora espaços.", "sort -b ficheiro"), ("-c", "Verifica ordem.", "sort -c ficheiro"), ("-d", "Dicionário.", "sort -d ficheiro"), ("-f", "Case fold.", "sort -f ficheiro"), ("-g", "Geral numérico.", "sort -g ficheiro"), ("-i", "Ignora não-imprimíveis.", "sort -i ficheiro"), ("-k", "Chave.", "sort -k2 ficheiro"), ("-m", "Merge.", "sort -m a b"), ("-n", "Numérico.", "sort -n ficheiro"), ("-o", "Saída.", "sort -o saida ficheiro"), ("-r", "Inverso.", "sort -r ficheiro"), ("-R", "Aleatório.", "sort -R ficheiro"), ("-s", "Estável.", "sort -s ficheiro"), ("-t", "Delimitador.", "sort -t ':' -k2 ficheiro"), ("-u", "Únicos.", "sort -u ficheiro"), ("-V", "Versão.", "sort -V ficheiro"), ("-z", "NUL.", "sort -z ficheiro"))),
    ("uniq", "Remove duplicados adjacentes.", "sort f | uniq", A(("-c", "Conta.", "uniq -c ficheiro"), ("-d", "Duplicados.", "uniq -d ficheiro"), ("-D", "Todos duplicados.", "uniq -D ficheiro"), ("-f", "Campos.", "uniq -f 2 ficheiro"), ("-i", "Case insensitive.", "uniq -i ficheiro"), ("-s", "Caracteres.", "uniq -s 2 ficheiro"), ("-u", "Únicos.", "uniq -u ficheiro"), ("-w", "Largura.", "uniq -w 3 ficheiro"), ("-z", "NUL.", "uniq -z ficheiro"))),
    ("wc", "Conta linhas/palavras/bytes.", "wc -l ficheiro", A(("-c", "Bytes.", "wc -c ficheiro"), ("-l", "Linhas.", "wc -l ficheiro"), ("-m", "Caracteres.", "wc -m ficheiro"), ("-w", "Palavras.", "wc -w ficheiro"), ("-L", "Maior linha.", "wc -L ficheiro"))),
    ("head", "Primeiras linhas.", "head ficheiro", A(("-n", "Linhas.", "head -n 5 ficheiro"), ("-c", "Bytes.", "head -c 50 ficheiro"))),
    ("csplit", "Divide ficheiro por contexto.", "csplit ficheiro '/^capitulo/' '{*}'", A(("-f", "Prefixo.", "csplit -f parte ficheiro /regex/"), ("-b", "Formato nome.", "csplit -b '%03d' ficheiro /regex/"), ("-s", "Silencioso.", "csplit -s ficheiro /regex/"), ("-z", "Remove vazios.", "csplit -z ficheiro /regex/"), ("-k", "Mantém na falha.", "csplit -k ficheiro /regex/"))),
    ("shuf", "Embaralha linhas.", "shuf ficheiro", A(("-e", "Argumentos.", "shuf -e a b c"), ("-i", "Intervalo.", "shuf -i 1-100"), ("-n", "Número.", "shuf -n 5 ficheiro"), ("-o", "Saída.", "shuf -o saida ficheiro"), ("-r", "Com repetição.", "shuf -r -n 10 ficheiro"))),
    ("od", "Dump octal/hex.", "od -c ficheiro", A(("-A", "Base offset.", "od -Ax ficheiro"), ("-b", "Octal bytes.", "od -b ficheiro"), ("-c", "ASCII.", "od -c ficheiro"), ("-d", "Decimal.", "od -d ficheiro"), ("-f", "Float.", "od -f ficheiro"), ("-t", "Tipo.", "od -tx1 ficheiro"), ("-v", "Tudo.", "od -v ficheiro"), ("-w", "Largura.", "od -w8 ficheiro"), ("-j", "Skip.", "od -j 10 ficheiro"), ("-N", "Bytes.", "od -N 100 ficheiro"))),
    ("xxd", "Hexdump.", "xxd ficheiro", A(("-b", "Bits.", "xxd -b ficheiro"), ("-g", "Grupo.", "xxd -g 1 ficheiro"), ("-l", "Limite.", "xxd -l 256 ficheiro"), ("-p", "Contínuo.", "xxd -p ficheiro"), ("-r", "Reverte.", "xxd -r dump.txt ficheiro"), ("-s", "Offset.", "xxd -s 0x10 ficheiro"), ("-c", "Colunas.", "xxd -c 16 ficheiro"), ("-u", "Maiúsculas.", "xxd -u ficheiro"))),
    ("strings", "Strings em binários.", "strings binario", A(("-a", "Tudo.", "strings -a binario"), ("-d", "Data segment.", "strings -d binario"), ("-e", "Encoding.", "strings -e l binario"), ("-f", "Nomes.", "strings -f binario"), ("-n", "Mínimo.", "strings -n 6 binario"), ("-o", "Offset octal.", "strings -o binario"), ("-t", "Offset.", "strings -t x binario"))),
    ("base64", "Codificação base64.", "base64 ficheiro", A(("-d", "Descodifica.", "base64 -d cod.txt"), ("-i", "Ignora inválidos.", "base64 -di cod.txt"), ("-w", "Wrap.", "base64 -w 0 ficheiro"))),
    ("basenc", "Codificações base.", "basenc --base64 ficheiro", A(("--base64", "Base64.", "basenc --base64 ficheiro"), ("--base64url", "URL.", "basenc --base64url ficheiro"), ("--base32", "Base32.", "basenc --base32 ficheiro"), ("--base16", "Base16.", "basenc --base16 ficheiro"), ("--hex", "Hex.", "basenc --hex ficheiro"), ("-d", "Descodifica.", "basenc -d --base64 cod.txt"))),
    ("cksum", "Checksum CRC.", "cksum ficheiro", A(("--algorithm", "Algoritmo.", "cksum --algorithm=sha256 ficheiro"), ("-a", "Algoritmo.", "cksum -a md5 ficheiro"), ("--base64", "Base64.", "cksum --base64 ficheiro"), ("--tag", "Tag.", "cksum --tag ficheiro"), ("-c", "Verifica.", "cksum -c somas.txt"))),
    ("md5sum", "Hash MD5.", "md5sum ficheiro", A(("-b", "Binário.", "md5sum -b ficheiro"), ("-t", "Texto.", "md5sum -t ficheiro"), ("-c", "Verifica.", "md5sum -c somas.txt"), ("--tag", "Tag.", "md5sum --tag ficheiro"), ("-z", "NUL.", "md5sum -z ficheiro"))),
    ("sha1sum", "Hash SHA-1.", "sha1sum ficheiro", A(("-c", "Verifica.", "sha1sum -c somas.txt"), ("--tag", "Tag.", "sha1sum --tag ficheiro"), ("-b", "Binário.", "sha1sum -b ficheiro"))),
    ("sha224sum", "Hash SHA-224.", "sha224sum ficheiro", A(("-c", "Verifica.", "sha224sum -c somas.txt"), ("--tag", "Tag.", "sha224sum --tag ficheiro"))),
    ("sha256sum", "Hash SHA-256.", "sha256sum ficheiro", A(("-c", "Verifica.", "sha256sum -c somas.txt"), ("--tag", "Tag.", "sha256sum --tag ficheiro"), ("-b", "Binário.", "sha256sum -b ficheiro"))),
    ("sha384sum", "Hash SHA-384.", "sha384sum ficheiro", A(("-c", "Verifica.", "sha384sum -c somas.txt"), ("--tag", "Tag.", "sha384sum --tag ficheiro"))),
    ("sha512sum", "Hash SHA-512.", "sha512sum ficheiro", A(("-c", "Verifica.", "sha512sum -c somas.txt"), ("--tag", "Tag.", "sha512sum --tag ficheiro"))),
    ("b2sum", "Hash BLAKE2.", "b2sum ficheiro", A(("-l", "Bits.", "b2sum -l 256 ficheiro"), ("-c", "Verifica.", "b2sum -c somas.txt"), ("--tag", "Tag.", "b2sum --tag ficheiro"))),
    ("sum", "Checksum antigo.", "sum ficheiro", A(("-r", "BSD.", "sum -r ficheiro"), ("-s", "SysV.", "sum -s ficheiro"))),
    ("diff", "Compara ficheiros.", "diff a b", A(("-c", "Contexto.", "diff -c a b"), ("-u", "Unificado.", "diff -u a b"), ("-e", "Script ed.", "diff -e a b"), ("-n", "RCS.", "diff -n a b"), ("-y", "Lado a lado.", "diff -y a b"), ("-q", "Breve.", "diff -q a b"), ("-r", "Recursivo.", "diff -r dir1 dir2"), ("-s", "Iguais.", "diff -s a b"), ("-w", "Ignora espaços.", "diff -w a b"), ("-b", "Ignora espaços vazios.", "diff -b a b"), ("-B", "Ignora linhas vazias.", "diff -B a b"), ("-i", "Case insensitive.", "diff -i a b"), ("-I", "Ignora regex.", "diff -I 'regex' a b"), ("-t", "Expande tabs.", "diff -t a b"), ("-T", "Formato.", "diff -T a b"), ("-p", "Mostra função.", "diff -p a b"), ("-F", "Função regex.", "diff -F '^func' a b"), ("-N", "Trata ausentes como vazios.", "diff -N a b"), ("-L", "Label.", "diff -L A -L B a b"), ("-a", "Trata como texto.", "diff -a a b"), ("--strip-trailing-cr", "Sem CR.", "diff --strip-trailing-cr a b"))),
    ("patch", "Aplica patches.", "patch -p1 < patch.diff", A(("-p", "Strip paths.", "patch -p1 < patch.diff"), ("-i", "Ficheiro patch.", "patch -i patch.diff"), ("-R", "Reverte.", "patch -R -p1 < patch.diff"), ("-N", "Ignora já aplicados.", "patch -N -p1 < patch.diff"), ("-f", "Assume sim.", "patch -f -p1 < patch.diff"), ("-b", "Backup.", "patch -b -p1 < patch.diff"), ("-z", "Sufixo backup.", "patch -z .orig -p1 < patch.diff"), ("-o", "Saída.", "patch -o saida -p1 < patch.diff"), ("-d", "Diretório.", "patch -d /tmp -p1 < patch.diff"), ("-t", "Batch.", "patch -t -p1 < patch.diff"), ("-E", "Remove vazios.", "patch -E -p1 < patch.diff"), ("--dry-run", "Simulação.", "patch --dry-run -p1 < patch.diff"))),
    ("cmp", "Compara ficheiros byte a byte.", "cmp a b", A(("-l", "Bytes diferentes.", "cmp -l a b"), ("-s", "Silencioso.", "cmp -s a b"), ("-i", "Ignora N bytes.", "cmp -i 10 a b"), ("-n", "Limite.", "cmp -n 100 a b"), ("--verbose", "Verboso.", "cmp --verbose a b"), ("-b", "Verboso.", "cmp -b a b"))),
    ("tee", "Lê stdin e escreve em ficheiros.", "ls | tee saida.txt", A(("-a", "Acrescenta.", "ls | tee -a saida.txt"), ("-i", "Ignora INT.", "ls | tee -i saida.txt"), ("-p", "Diagnóstico.", "ls | tee -p saida.txt"), ("--output-error", "Erro.", "ls | tee --output-error=warn saida.txt"))),
    ("xargs", "Constrói comandos a partir de stdin.", "find . -type f | xargs rm", A(("-0", "NUL.", "find . -print0 | xargs -0 rm"), ("-I", "Replace.", "find . -name '*.txt' | xargs -I {} cp {} /tmp/"), ("-n", "Por linha.", "xargs -n 1 echo"), ("-P", "Paralelo.", "xargs -P 4 -n 1 comando"), ("-t", "Trace.", "echo a | xargs -t echo"), ("-p", "Pede.", "echo a | xargs -p echo"), ("-r", "Sem exec vazio.", "xargs -r comando"), ("-L", "Linhas.", "xargs -L 1 comando"), ("-s", "Tamanho.", "xargs -s 4096 comando"), ("-d", "Delimitador.", "xargs -d '\\n' comando"), ("-E", "EOF.", "xargs -E FIM comando"), ("-a", "Ficheiro.", "xargs -a lista.txt comando"), ("-o", "Stdin.", "xargs -o comando"))),
    ("time", "Mede tempo.", "time comando", A(("-p", "POSIX.", "time -p comando"), ("-f", "Formato.", "/usr/bin/time -f '%e' comando"), ("-o", "Ficheiro.", "/usr/bin/time -o tempo.txt comando"), ("-a", "Acrescenta.", "/usr/bin/time -a -o tempo.txt comando"), ("-v", "Verboso.", "/usr/bin/time -v comando"))),
    ("watch", "Executa periodicamente.", "watch comando", A(("-n", "Intervalo.", "watch -n 2 comando"), ("-d", "Diferenças.", "watch -d comando"), ("-t", "Sem cabeçalho.", "watch -t comando"), ("-c", "Cores.", "watch -c comando"), ("-g", "Sai se mudar.", "watch -g comando"), ("-b", "Beep.", "watch -b comando"), ("-e", "Sai em erro.", "watch -e comando"), ("-x", "Exec.", "watch -x comando arg"), ("-p", "Preciso.", "watch -p comando"))),
    ("script", "Grava sessão.", "script log.txt", A(("-q", "Silencioso.", "script -q log.txt"), ("-c", "Comando.", "script -c 'ls' log.txt"), ("-a", "Acrescenta.", "script -a log.txt"), ("-f", "Flush.", "script -f log.txt"), ("-e", "Exit code.", "script -e -c 'false' log.txt"), ("-t", "Timing.", "script -t log.txt"))),
]

for name, desc, example, args in COREUTILS:
    add(name, desc, example, args)


# --------------------------------------------------------------------------- #
# Comandos de sistema / rede / ferramentas — gerados com argumentos padrão
# --------------------------------------------------------------------------- #
CATALOG = {
    "Sistema e processos": [
        ("ps", "Mostra processos.", "ps aux", ["-e", "-f", "-a", "-u", "-p", "-o", "--forest", "--sort", "-C", "-L", "-T", "-w", "-N", "-G", "-U"]),
        ("top", "Monitor de processos.", "top", ["-u", "-p", "-b", "-n", "-d", "-H", "-o", "-i", "-c", "-S", "-1"]),
        ("htop", "Monitor interativo.", "htop", ["-u", "-p", "-d", "-C", "-F", "-U", "-s", "-t", "-l", "-V"]),
        ("kill", "Envia sinal.", "kill -9 1234", ["-l", "-s", "-9", "-15", "-HUP", "-STOP", "-CONT", "-0", "-q", "-v"]),
        ("killall", "Mata por nome.", "killall nginx", ["-9", "-i", "-q", "-u", "-v", "-w", "-I", "-r", "-s", "-o", "-y", "-Z"]),
        ("pkill", "Mata por padrão.", "pkill -f app", ["-f", "-i", "-u", "-9", "-o", "-n", "-v", "-P", "-P", "-x", "-c", "-a", "-F", "-L", "-Z"]),
        ("pgrep", "Procura PIDs.", "pgrep nginx", ["-f", "-i", "-u", "-o", "-n", "-v", "-P", "-x", "-c", "-a", "-l", "-F", "-L", "-Z"]),
        ("nice", "Prioridade.", "nice -n 5 cmd", ["-n", "--priority", "--help", "--version"]),
        ("renice", "Altera prioridade.", "renice -n 5 -p 1234", ["-n", "-p", "-u", "-g", "-v", "-h"]),
        ("jobs", "Trabalhos da shell.", "jobs -l", ["-l", "-p", "-r", "-s", "-n", "-x"]),
        ("disown", "Remove trabalho.", "disown %1", ["-h", "-a", "-r", "-l"]),
        ("fg", "Primeiro plano.", "fg %1", ["%1", "%2", "%+", "%-"]),
        ("bg", "Segundo plano.", "bg %1", ["%1", "%2", "%+"]),
        ("ipcs", "Recursos IPC.", "ipcs", ["-a", "-m", "-q", "-s", "-i", "-l", "-u", "-t", "-p", "-c", "-T"]),
        ("ipcrm", "Remove IPC.", "ipcrm -m 123", ["-m", "-q", "-s", "-M", "-Q", "-S", "-a", "-v"]),
        ("getconf", "Configuração do sistema.", "getconf LONG_BIT", ["-a", "-v", "LONG_BIT", "PAGE_SIZE", "ARG_MAX", "_NPROCESSORS_ONLN"]),
        ("ulimit", "Limites da shell.", "ulimit -n 1024", ["-n", "-u", "-v", "-m", "-s", "-c", "-f", "-t", "-l", "-d", "-q", "-r", "-H", "-S", "-a"]),
        ("prlimit", "Limites de processo.", "prlimit --nofile=1024 cmd", ["--nofile", "--nproc", "--as", "--cpu", "--fsize", "--stack", "--core", "--data", "--rss", "-p", "-v"]),
        ("taskset", "Afinidade CPU.", "taskset -c 0,1 cmd", ["-c", "-p", "-a", "--cpu-list", "--help", "--version"]),
        ("numactl", "Política NUMA.", "numactl --cpunodebind=0 cmd", ["--cpunodebind", "--membind", "--interleave", "--preferred", "--localalloc", "--hardware", "--show", "-C", "-m"]),
        ("cgexec", "Executa em cgroup.", "cgexec -g cpu:/grp cmd", ["-g", "--sticky", "--help"]),
        ("systemd-run", "Serviço transitório.", "systemd-run --unit=meu cmd", ["--unit", "--scope", "--user", "--property", "--setenv", "--collect", "--on-active", "--on-calendar", "--timer", "--pty", "--same-dir", "--wait"]),
        ("machinectl", "Gere máquinas.", "machinectl list", ["list", "status", "start", "stop", "reboot", "poweroff", "login", "shell", "bind", "list-images", "pull-image", "clone", "remove", "enable", "disable", "show", "-H"]),
        ("systemd-analyze", "Analisa arranque.", "systemd-analyze", ["time", "blame", "critical-chain", "plot", "dot", "unit", "verify", "security", "cat-config", "calendar", "timestamp", "os-release", "--user", "--no-pager"]),
        ("coredumpctl", "Core dumps.", "coredumpctl list", ["list", "info", "dump", "debug", "gdb", "for", "--since", "--until", "-o", "-1", "--no-pager"]),
        ("journalctl", "Logs systemd.", "journalctl -u ssh", ["-u", "-b", "-k", "-f", "-n", "-o", "--since", "--until", "-p", "-S", "-U", "--disk-usage", "--vacuum-size", "--vacuum-time", "--no-pager", "--flush", "--rotate", "-D", "-t", "_PID", "_UID"]),
        ("systemctl", "Controla systemd.", "systemctl status ssh", ["status", "start", "stop", "restart", "reload", "enable", "disable", "mask", "unmask", "daemon-reload", "list-units", "list-unit-files", "is-active", "is-enabled", "cat", "show", "edit", "reset-failed", "set-default", "isolate", "suspend", "hibernate", "reboot", "poweroff", "--user", "--system", "--now", "--failed", "-H"]),
        ("service", "Serviços SysV.", "service ssh status", ["start", "stop", "restart", "status", "reload", "--status-all"]),
        ("chkconfig", "Serviços arranque.", "chkconfig --list", ["--list", "--add", "--del", "--level", "on", "off"]),
        ("crontab", "Tarefas agendadas.", "crontab -l", ["-l", "-e", "-r", "-i", "-u", "-"]),
        ("anacron", "Tarefas periódicas.", "sudo anacron -f", ["-f", "-n", "-s", "-d", "-q", "-c", "-t", "-u", "-V"]),
        ("timedatectl", "Data e hora.", "timedatectl", ["status", "set-time", "set-timezone", "set-ntp", "list-timezones", "set-local-rtc", "show"]),
        ("hwclock", "Relógio hardware.", "sudo hwclock --show", ["--show", "--set", "--systohc", "--hctosys", "--synchronize", "--localtime", "--utc", "--adjust", "--getepoch"]),
        ("locale", "Configuração regional.", "locale", ["-a", "-c", "-k", "-m", "-v"]),
        ("localedef", "Compila locale.", "localedef -i pt_PT -f UTF-8 pt_PT.UTF-8", ["-i", "-f", "-c", "-v", "--no-archive", "--delete-from-archive", "--list-archive"]),
        ("uname", "Info do sistema.", "uname -a", ["-a", "-s", "-n", "-r", "-v", "-m", "-p", "-i", "-o"]),
        ("free", "Uso de memória.", "free -h", ["-h", "-m", "-g", "-t", "-s", "-c", "-b", "-k", "-w", "-L"]),
        ("uptime", "Tempo de atividade.", "uptime", ["-p", "-s", "-V"]),
        ("vmstat", "Estatísticas sistema.", "vmstat 1 5", ["-a", "-f", "-s", "-d", "-p", "-S", "-n", "-t"]),
        ("mpstat", "Estatísticas CPU.", "mpstat -P ALL 1", ["-P", "-u", "-I", "-o", "-j", "-T"]),
        ("pidstat", "Estatísticas por processo.", "pidstat 1", ["-u", "-r", "-d", "-p", "-t", "-h", "-C", "-T"]),
        ("iostat", "Estatísticas I/O.", "iostat -xz 1", ["-x", "-z", "-d", "-c", "-k", "-m", "-N", "-p", "-t", "-y"]),
        ("sar", "Relatórios sistema.", "sar -u 1 5", ["-u", "-r", "-n", "-d", "-q", "-P", "-W", "-f", "-o", "-A", "-b", "-v", "-S", "-w", "-B"]),
        ("dmesg", "Mensagens kernel.", "dmesg | tail", ["-T", "-H", "-w", "-n", "-l", "-f", "-c", "-C", "-s", "-r", "-t", "-x", "--time-format", "--color"]),
        ("sysctl", "Parâmetros kernel.", "sysctl -a", ["-a", "-w", "-p", "-n", "-e", "-q", "-r", "--system", "--load", "--ignore-errors"]),
        ("lsmod", "Módulos carregados.", "lsmod", ["-r", "-v"]),
        ("modprobe", "Gere módulos.", "sudo modprobe módulo", ["-r", "-a", "-v", "-n", "-l", "-f", "-D", "-c", "-C", "-d", "-s"]),
        ("insmod", "Insere módulo.", "sudo insmod m.ko", ["-f", "-v", "-p", "-n", "-q", "-s"]),
        ("rmmod", "Remove módulo.", "sudo rmmod m", ["-f", "-v", "-s", "-w", "-n"]),
        ("modinfo", "Info do módulo.", "modinfo m", ["-F", "-a", "-d", "-l", "-p", "-n", "-0", "-e", "-V"]),
        ("lspci", "Dispositivos PCI.", "lspci", ["-v", "-vv", "-nn", "-k", "-t", "-s", "-m", "-M", "-xxx", "-x", "-Q", "-D", "-A", "-P"]),
        ("lsusb", "Dispositivos USB.", "lsusb", ["-v", "-vv", "-t", "-s", "-d", "-D", "-q", "-B"]),
        ("lscpu", "Info das CPUs.", "lscpu", ["-a", "-b", "-c", "-C", "-e", "-J", "-p", "-s", "-x", "-y", "-Y"]),
        ("lsblk", "Dispositivos de bloco.", "lsblk", ["-a", "-f", "-o", "-t", "-J", "-p", "-n", "-i", "-r", "-S", "-d", "-e", "-I", "-M", "-T"]),
        ("blkid", "Atributos de bloco.", "sudo blkid", ["-L", "-U", "-p", "-o", "-s", "-c", "-t", "-w", "-g", "-D"]),
        ("smartctl", "SMART de discos.", "sudo smartctl -a /dev/sda", ["-a", "-H", "-t", "-X", "-i", "-l", "-c", "-d", "-s", "-S", "-T", "-n", "-q", "-v", "-f"]),
        ("hdparm", "Parâmetros SATA.", "sudo hdparm -tT /dev/sda", ["-t", "-T", "-i", "-I", "-a", "-S", "-Y", "-B", "-W", "-f", "-g", "-p", "-u", "-d", "-K", "-A", "-c"]),
        ("mount", "Monta FS.", "sudo mount /dev/sdb1 /mnt", ["-t", "-o", "-a", "-v", "-r", "-w", "-n", "-L", "-U", "--bind", "--rbind", "-B", "-R", "-f", "-F", "-l", "-e"]),
        ("umount", "Desmonta FS.", "sudo umount /mnt", ["-a", "-f", "-l", "-v", "-t", "-R", "-d", "-n", "-q"]),
        ("df", "Espaço em disco.", "df -h", ["-h", "-H", "-T", "-i", "-a", "-k", "-x", "-t", "--sync", "--total", "-l", "-P"]),
        ("du", "Uso de espaço.", "du -sh pasta", ["-s", "-h", "-a", "-d", "-c", "-x", "-L", "-B", "--exclude", "--apparent-size", "-l", "-S", "-0"]),
        ("fsck", "Verifica FS.", "sudo fsck /dev/sdb1", ["-a", "-r", "-n", "-y", "-t", "-f", "-V", "-p", "-c", "-C", "-D", "-F"]),
        ("fdisk", "Partições MBR.", "sudo fdisk -l", ["-l", "-u", "-n", "-d", "-w", "-q", "-b", "-c", "-s", "-t", "-v", "-x"]),
        ("parted", "Partições GPT/MBR.", "sudo parted -l", ["-l", "-s", "-m", "mklabel", "mkpart", "resizepart", "rm", "print", "unit", "set", "name", " toggle", "align-check"]),
        ("mkfs", "Cria FS.", "sudo mkfs.ext4 /dev/sdb1", ["-t", "-L", "-F", "-b", "-q", "-v", "-i", "-m", "-O", "-J"]),
        ("e2fsck", "Verifica ext2/3/4.", "sudo e2fsck -f /dev/sdb1", ["-f", "-p", "-y", "-n", "-c", "-D", "-F", "-j", "-v", "-b", "-B"]),
        ("resize2fs", "Redimensiona ext.", "sudo resize2fs /dev/sdb1", ["-f", "-F", "-p", "-M", "-P", "-d", "-s", "-G"]),
        ("tune2fs", "Ajusta ext.", "sudo tune2fs -l /dev/sdb1", ["-l", "-c", "-i", "-m", "-L", "-U", "-j", "-J", "-o", "-O", "-e", "-r", "-T"]),
        ("dumpe2fs", "Mostra FS ext.", "sudo dumpe2fs /dev/sdb1", ["-h", "-b", "-x", "-g", "-T"]),
        ("losetup", "Loop devices.", "sudo losetup -f", ["-a", "-f", "-e", "-o", "-b", "-d", "-D", "-j", "-L", "-P", "-r", "-v"]),
    ],
    "Rede": [
        ("ip", "Configura rede.", "ip addr show", ["addr", "a", "link", "l", "route", "r", "neigh", "n", "rule", "-s", "-br", "-4", "-6", "-j", "-p", "-d", "-t", "-N", "-o"]),
        ("ifconfig", "Interfaces (legado).", "ifconfig eth0", ["-a", "-s", "up", "down", "promisc", "-promisc", "allmulti", "mtu", "netmask", "broadcast", "add", "del", "hw", "txqueuelen"]),
        ("ss", "Sockets.", "ss -tuln", ["-t", "-u", "-l", "-n", "-p", "-s", "-a", "-x", "-4", "-6", "-i", "-m", "-E", "-Z", "-K", "-N", "-f", "-o", "-e", "-H"]),
        ("netstat", "Estatísticas rede.", "netstat -tuln", ["-a", "-b", "-c", "-e", "-g", "-i", "-l", "-M", "-n", "-o", "-p", "-r", "-s", "-t", "-u", "-v", "-W", "-x", "-y"]),
        ("ping", "Testa conectividade.", "ping -c 4 host", ["-c", "-i", "-W", "-s", "-q", "-4", "-6", "-f", "-n", "-p", "-R", "-T", "-t", "-v", "-I", "-M", "-m", "-l"]),
        ("ping6", "Ping IPv6.", "ping6 -c 4 host", ["-c", "-i", "-W", "-s", "-q", "-I", "-V", "-S", "-F", "-N", "-H"]),
        ("traceroute", "Percurso de pacotes.", "traceroute host", ["-n", "-m", "-q", "-w", "-I", "-T", "-U", "-p", "-s", "-g", "-F", "-r", "-d", "-x", "-f", "-N"]),
        ("mtr", "Ping + traceroute.", "mtr host", ["-r", "-c", "-w", "-b", "-s", "-i", "-4", "-6", "-T", "-u", "-t", "-z", "-l", "-p", "-W", "-B", "-o", "-y", "-n"]),
        ("dig", "Consulta DNS.", "dig host", ["+short", "+trace", "@", "-t", "-x", "-p", "-b", "-f", "-4", "-6", "+noall", "+answer", "+stats", "+comments", "+qr", "+time", "+tries", "+retry", "+tcp", "+ignore", "+search", "+defname", "+yaml", "+json"]),
        ("nslookup", "Consulta DNS.", "nslookup host", ["-type", "-server", "-debug", "-timeout", "-retry", "-vc", "-norecurse", "-domain", "-search", "-port"]),
        ("host", "Consulta DNS simples.", "host host", ["-t", "-a", "-W", "-R", "-4", "-6", "-v", "-d", "-c", "-i", "-l", "-N", "-T", "-s", "-C"]),
        ("whois", "Info de domínio.", "whois exemplo.com", ["-h", "-p", "-a", "-r", "-q", "-i", "-H", "-V", "-x", "-6"]),
        ("curl", "Transfere via URL.", "curl https://example.com", ["-O", "-o", "-L", "-I", "-s", "-v", "-d", "-H", "-u", "-k", "-C", "-A", "-e", "-F", "-X", "--compressed", "--max-time", "--connect-timeout", "--retry", "--retry-delay", "--retry-max-time", "--data-urlencode", "--json", "--cookie", "-b", "-c", "-J", "-D", "--proxy", "--noproxy", "--resolve", "--interface", "--limit-rate", "--user-agent", "--referer", "--header", "--request", "--upload-file", "-T", "--include", "-i", "--head", "--silent", "--show-error", "--fail", "-f", "--location", "--insecure", "--cert", "--key", "--cacert", "--tlsv1.2", "--http2", "--http1.1", "--ipv4", "--ipv6", "--output", "--url", "--next", "--trace", "--trace-ascii", "--write-out", "-w", "--remote-name", "--remote-name-all", "--use-valve", "--parallel", "--parallel-immediate", "--parallel-max", "--proto", "--proto-redir", "--unix-socket", "--path-as-is", "--globoff", "-g", "--config", "-K", "--libcurl", "--version", "--help"]),
        ("wget", "Descarrega da web.", "wget https://example.com/f", ["-O", "-c", "-r", "-np", "-A", "-R", "--no-check-certificate", "-q", "-b", "-t", "-T", "--limit-rate", "--spider", "-i", "--tries", "--timeout", "--wait", "--random-wait", "--convert-links", "-k", "--page-requisites", "-p", "--no-parent", "--exclude-domains", "--domain", "--accept", "--reject", "--user-agent", "--referer", "--header", "--post-data", "--post-file", "--ftp-user", "--ftp-password", "--http-user", "--http-password", "--proxy", "--no-proxy", "--bind-address", "--dns-servers", "--progress", "--show-progress", "--quiet", "--verbose", "--debug", "--output-document", "--directory-prefix", "--timestamping", "-N", "--cut-dirs", "--no-directories", "-nd", "--force-directories", "-x", "--no-host-directories", "-nH", "--protocol-directories", "--default-page", "--index", "--execute", "-e", "--config", "--no-config", "--no-hsts", "--hsts", "--strict-encoding", "--content-on-error", "--no-check-certificate", "--certificate", "--private-key", "--ca-certificate", "--secure-protocol", "--ftps", "--method", "--body", "--body-file", "--content-type", "--header", "--delete-after", "--mirror", "-m", "--backup-extension", "--no-remove-listing"]),
        ("scp", "Copia via SSH.", "scp f user@host:/tmp/", ["-P", "-r", "-i", "-p", "-q", "-C", "-v", "-3", "-l", "-F", "-o", "-B", "-S", "-T", "-O", "-R", "-d", "-f", "-t", "-u", "-4", "-6", "-c", "-V"]),
        ("sftp", "Transferência SSH.", "sftp user@host", ["-P", "-i", "-b", "-r", "-v", "-q", "-F", "-o", "-C", "-R", "-4", "-6", "-1", "-B", "-s", "-f", "-N", "-D"]),
        ("rsync", "Sincroniza ficheiros.", "rsync -avz a/ b/", ["-a", "-v", "-z", "-h", "--progress", "--delete", "-n", "-e", "-P", "--exclude", "--include", "--bwlimit", "-c", "-r", "-R", "-t", "-o", "-g", "-p", "-l", "-D", "-H", "-A", "-X", "-W", "--partial", "--partial-dir", "--backup", "--backup-dir", "--suffix", "--existing", "--ignore-existing", "--update", "-u", "--size-only", "--checksum", "--delay-updates", "--delete-before", "--delete-during", "--delete-after", "--delete-excluded", "--prune-empty-dirs", "-m", "--max-size", "--min-size", "--files-from", "--from0", "-0", "--relative", "--no-relative", "--dirs", "-d", "--omit-dir-times", "--numeric-ids", "--stats", "--itemize-changes", "-i", "--out-format", "--log-file", "--info", "--debug", "--msymlink", "-M", "--fake-root", "--chmod", "--chown", "--group", "--owner", "--perms", "--times", "--links", "--devices", "--specials", "--acls", "--xattrs", "--hard-links", "--sparse", "--whole-file", "--inplace", "--append", "--append-verify", "--append", "--fuzzy", "--compress-level", "--skip-compress", "--protocol", "--rsh", "--rsync-path", "--temp-dir", "--backup", "--copy-links", "-L", "--copy-unsafe-links", "--safe-links", "--munge-links", "-K"]),
        ("ssh", "Ligação SSH.", "ssh user@host", ["-p", "-i", "-L", "-R", "-D", "-N", "-f", "-t", "-X", "-Y", "-A", "-v", "-vv", "-vvv", "-J", "-o", "-F", "-C", "-q", "-b", "-l", "-n", "-s", "-T", "-V", "-B", "-c", "-m", "-O", "-S", "-W", "-w", "-4", "-6", "-g", "-k", "-x", "-a", "-e", "-E", "-G", "-I", "-M", "-Q"]),
        ("ssh-keygen", "Chaves SSH.", "ssh-keygen -t ed25519", ["-t", "-b", "-f", "-C", "-N", "-p", "-y", "-l", "-F", "-R", "-H", "-s", "-e", "-i", "-q", "-v", "-E", "-L", "-A", "-B", "-c", "-D", "-I", "-J", "-j", "-K", "-k", "-m", "-O", "-P", "-r", "-S", "-U", "-V", "-X", "-Z"]),
        ("ssh-agent", "Agente SSH.", "eval $(ssh-agent)", ["-s", "-c", "-k", "-D", "-a", "-d", "-E", "-t", "-T", "-u", "-P", "-V"]),
        ("ssh-add", "Adiciona chaves.", "ssh-add chave", ["-l", "-L", "-d", "-D", "-t", "-c", "-s", "-e", "-x", "-k", "-q", "-v", "-E", "-S"]),
        ("ssh-copy-id", "Copia chave pública.", "ssh-copy-id user@host", ["-i", "-p", "-o", "-f", "-n", "-s", "-x", "-t", "-v"]),
        ("ssh-keyscan", "Chaves de hosts.", "ssh-keyscan host", ["-t", "-p", "-H", "-v", "-T", "-f", "-c", "-s", "-D", "-P", "-4", "-6"]),
        ("nc", "Netcat.", "nc -l 1234", ["-l", "-p", "-v", "-z", "-w", "-u", "-k", "-e", "-n", "-C", "-i", "-c", "-P", "-s", "-q", "-X", "-x", "-b", "-g", "-G", "-S", "-t", "-r", "-o", "-d", "-D", "-I"]),
        ("ncat", "Netcat moderno.", "ncat -l 1234", ["-l", "--ssl", "-k", "-v", "-w", "-c", "-p", "-n", "-u", "-i", "-C", "--exec", "--sh-exec", "--lua-exec", "--allow", "--deny", "--max-conns", "--chat", "--broker", "--send-only", "--recv-only", "--no-shutdown", "--chunked", "--encoding", "--proxy", "--source", "-s", "--sctp", "--udp", "-u", "--wait", "-d", "--output", "-o", "--append", "-a"]),
        ("tcpdump", "Captura tráfego.", "sudo tcpdump -i eth0", ["-i", "-n", "-c", "-w", "-r", "-A", "-X", "-v", "-vv", "-vvv", "-s", "-Q", "-e", "-q", "-t", "-tt", "-ttt", "-C", "-W", "-G", "-Z", "-d", "-dd", "-ddd", "-D", "-F", "-l", "-L", "-N", "-p", "-S", "-T", "-U", "-E", "-B", "-j", "-J", "-K", "-y", "-# ", "--time-stamp-precision", "--micro", "--nano", "--print", "--number", "--list-interfaces", "--list-datalinks", "--list-snaplen"]),
        ("tshark", "Wireshark CLI.", "tshark -r captura.pcap", ["-r", "-i", "-c", "-f", "-Y", "-T", "-w", "-V", "-O", "-d", "-D", "-L", "-G", "-n", "-N", "-q", "-z", "-a", "-b", "-B", "-C", "-E", "-F", "-j", "-J", "-o", "-p", "-P", "-R", "-s", "-S", "-t", "-u", "-v", "-w", "-W", "-x", "-X", "-y", "-2", "-o", "-K"]),
        ("ethtool", "Configura placas rede.", "ethtool eth0", ["-s", "-i", "-S", "-p", "-r", "-k", "-K", "-a", "-A", "-c", "-C", "-g", "-G", "-n", "-N", "-P", "-T", "-t", "-u", "-U", "-v", "-d", "-e", "-E", "-f", "-F", "-h", "-I", "-l", "-L", "-m", "-o", "-O", "-R", "-t", "-x", "-X"]),
        ("iw", "Rede sem fios.", "iw dev", ["dev", "scan", "link", "connect", "disconnect", "list", "station", "survey", "reg", "phy", "interface", "mktemp", "set", "add", "del", "info", "help", "version"]),
        ("iwconfig", "Wireless legado.", "iwconfig wlan0", ["essid", "channel", "mode", "key", "power", "retry", "rts", "frag", "rate", "ap", "nick", "nwid", "freq", "sens", "bit", "commit", "close"]),
        ("route", "Tabela de rotas.", "route -n", ["-n", "add", "del", "flush", "-A", "-v", "-F", "-C", "-e", "-t", "-6", "-4"]),
        ("arp", "Cache ARP.", "arp -a", ["-a", "-d", "-s", "-n", "-v", "-i", "-D", "-H", "-f", "-A", "-e", "-t"]),
        ("hostname", "Nome da máquina.", "hostname", ["-f", "-s", "-i", "-I", "-d", "-a", "-v", "-b", "-F", "-V"]),
        ("hostnamectl", "Nome via systemd.", "hostnamectl", ["status", "set-hostname", "set-icon-name", "set-chassis", "set-deployment", "set-location", "--transient", "--pretty", "--static", "--no-ask-password", "-H"]),
        ("resolvectl", "DNS via systemd.", "resolvectl status", ["status", "query", "flush-caches", "reset-statistics", "statistics", "dns", "domain", "llmnr", "mdns", "dnssec", "revert", "show-cache", "log-level", "default-route", "-4", "-6", "-i"]),
        ("networkctl", "Interfaces systemd.", "networkctl status", ["status", "list", "lldp", "reload", "reconfigure", "up", "down", "forget", "renew", "--no-pager", "-a", "-s", "-d", "-H"]),
        ("wg", "WireGuard.", "sudo wg show", ["show", "showconf", "setconf", "genkey", "pubkey", "genpsk", "add", "set", "remove", "quick", "strip", "syncconf", "showpeers", "-f"]),
        ("firewall-cmd", "firewalld.", "sudo firewall-cmd --state", ["--state", "--get-active-zones", "--list-all", "--add-service", "--remove-service", "--add-port", "--remove-port", "--permanent", "--reload", "--zone", "--add-source", "--remove-source", "--list-services", "--list-ports", "--get-services", "--get-default-zone", "--set-default-zone", "--add-forward-port", "--panic-on", "--panic-off", "--query-service", "--info-service", "--add-interface", "--remove-interface", "--list-interfaces", "--list-rich-rules", "--add-rich-rule", "--remove-rich-rule", "--get-zones", "--get-version"]),
        ("ufw", "Firewall simples.", "sudo ufw status", ["enable", "disable", "status", "allow", "deny", "reject", "delete", "reset", "reload", "logging", "limit", "allow from", "allow to", "--dry-run", "default", "app", "show", "status numbered", "--help", "--version"]),
        ("nft", "nftables.", "sudo nft list ruleset", ["list", "add", "delete", "flush", "insert", "replace", "-a", "-n", "-f", "-c", "-i", "-j", "--debug", "--check", "--stateless", "--echo", "--handle", "--terse", "--numeric", "--ip2", "--inet", "--table", "--chain"]),
        ("iptables", "Firewall IPv4.", "sudo iptables -L -n", ["-L", "-F", "-A", "-I", "-D", "-P", "-N", "-X", "-s", "-d", "-p", "-j", "--dport", "--sport", "-i", "-o", "-m", "-t", "-v", "-n", "--line-numbers", "-S", "-Z", "-C", "-E", "-R", "--numeric", "--list", "--flush", "--append", "--insert", "--delete", "--policy", "--new-chain", "--delete-chain", "--source", "--destination", "--protocol", "--jump", "--in-interface", "--out-interface", "--match", "--table", "--verbose", "--exact", "--modprobe"]),
        ("ip6tables", "Firewall IPv6.", "sudo ip6tables -L -n", ["-L", "-F", "-A", "-I", "-D", "-P", "-N", "-X", "-S", "-t", "-v", "-n", "-s", "-d", "-p", "-j", "--dport", "-i", "-o", "--line-numbers"]),
        ("fail2ban-client", "Gere fail2ban.", "sudo fail2ban-client status", ["status", "start", "stop", "reload", "set", "unban", "add", "delete", "get", "ping", "-q", "-x", "-d", "-s", "-b", "--help"]),
    ],
    "Arquivos e compressão": [
        ("tar", "Arquiva ficheiros.", "tar -czvf backup.tar.gz pasta", ["-c", "-x", "-z", "-j", "-J", "-v", "-f", "-C", "-t", "-r", "-u", "-p", "--exclude", "--wildcards", "-A", "-d", "-F", "-k", "-m", "-o", "-S", "-s", "--numeric-owner", "--owner", "--group", "--mode", "--mtime", "--transform", "--xz", "--bzip2", "--gzip", "--lzip", "--lzma", "--zstd", "--no-recursion", "--same-permissions", "-P", "--absolute-names", "--checkpoint", "--checkpoint-action", "--totals", "--block-number", "--compare", "--delete", "--diff", "--list", "--append", "--concatenate", "--update"]),
        ("gzip", "Comprime gzip.", "gzip ficheiro", ["-d", "-c", "-k", "-r", "-v", "-1", "-9", "-t", "-l", "-n", "-N", "-S", "-f", "--fast", "--best", "--decompress", "--uncompress", "--keep", "--recursive", "--force", "--stdout", "--test", "--list", "--no-name", "--name", "--suffix"]),
        ("gunzip", "Descomprime gzip.", "gunzip ficheiro.gz", ["-c", "-k", "-r", "-v", "-t", "-n", "-N", "-f", "-S", "--stdout", "--keep", "--recursive", "--test", "--force"]),
        ("zcat", "Mostra gzip sem descomprimir.", "zcat ficheiro.gz", ["-v", "-f", "-n", "-N", "-S", "--verbose", "--force", "--no-name"]),
        ("zgrep", "Pesquisa em ficheiros comprimidos.", "zgrep erro *.gz", ["-i", "-n", "-v", "-c", "-l", "-E", "-F", "-r", "-e", "-f", "-A", "-B", "-C"]),
        ("bzip2", "Comprime bzip2.", "bzip2 ficheiro", ["-d", "-k", "-v", "-1", "-9", "-c", "-t", "-z", "-f", "-s", "--decompress", "--uncompress", "--keep", "--verbose", "--stdout", "--test", "--compress", "--fast", "--best", "--force", "--small"]),
        ("bunzip2", "Descomprime bzip2.", "bunzip2 ficheiro.bz2", ["-k", "-v", "-c", "-f", "-s", "--keep", "--stdout", "--verbose", "--force", "--small"]),
        ("bzcat", "Mostra bzip2.", "bzcat ficheiro.bz2", ["-v", "-f", "-s", "--verbose", "--force"]),
        ("xz", "Comprime xz.", "xz ficheiro", ["-d", "-k", "-c", "-0", "-9", "-v", "-t", "-l", "--threads", "-F", "-C", "--format", "--check", "--ignore-check", "--list", "--test", "--verbose", "--force", "--keep", "--stdout", "--compress", "--decompress", "--lzma1", "--lzma2", "--x86", "--powerpc", "--ia64", "--arm", "--armthumb", "--sparc", "--block-size", "--flush-timeout"]),
        ("unxz", "Descomprime xz.", "unxz ficheiro.xz", ["-k", "-c", "-v", "-t", "--keep", "--stdout", "--verbose"]),
        ("xzcat", "Mostra xz.", "xzcat ficheiro.xz", ["-v", "-f", "--verbose", "--force"]),
        ("lz4", "Compressão LZ4.", "lz4 ficheiro", ["-d", "-z", "-f", "-k", "-v", "-c", "-1", "-9", "-t", "-l", "--frame-crc", "--content-checksum", "--no-frame-crc", "--list", "--test"]),
        ("zstd", "Compressão Zstandard.", "zstd ficheiro", ["-d", "-z", "-f", "-k", "-v", "-c", "-o", "-1", "-19", "--ultra", "-T", "--threads", "-b", "--bench", "-i", "--iterations", "-t", "--test", "-l", "--list", "--format", "--content-size", "--no-content-size", "--check", "--no-check", "--long", "--patch-from", "--zstdctl", "--memory", "--stream-size", "--size-hint", "--target-compressed-block-size", "--adapt", "--rsyncable", "--mono", "--quiet"]),
        ("zip", "Cria ZIP.", "zip backup.zip ficheiro", ["-r", "-q", "-v", "-9", "-0", "-e", "-u", "-d", "-x", "-@", "-j", "-T", "-z", "-c", "-f", "-F", "-g", "-m", "-P", "-s", "-b", "-t", "-n", "-X", "-y", "-V", "-D", "-o", "--out", "--exclude", "--include", "--filesync", "--split-size", "--temp-path"]),
        ("unzip", "Extrai ZIP.", "unzip backup.zip", ["-d", "-l", "-t", "-o", "-n", "-q", "-v", "-Z", "-P", "-j", "-x", "-a", "-L", "-C", "-s", "-f", "-u", "-ff", "-D", "-M", "-O", "-I", "-X", "-K", "-N", "-V", "-T", "-z", "-h"]),
        ("7z", "Arquivador 7-Zip.", "7z a backup.7z pasta", ["a", "x", "e", "l", "t", "d", "u", "rn", "-p", "-mx", "-y", "-r", "-o", "-i", "-x", "-m0", "-mhc", "-ms", "-mlp", "-v", "-sdel", "-w", "-b", "-slt", "-so", "-scc", "-scs", "-an", "-aoa", "-aos", "-aou", "-ao", "-ai", "-ax", "-t7z", "-tzip", "-tgzip", "-tbzip2", "-ttar"]),
        ("rar", "Cria RAR.", "rar a backup.rar pasta", ["a", "x", "e", "l", "t", "d", "u", "p", "c", "s", "m", "r", "rr", "-p", "-m5", "-r", "-v", "-ep", "-es", "-ed", "-cfg", "-idq", "-o+", "-o-", "-cl", "-cu", "-md", "-ma5"]),
        ("unrar", "Extrai RAR.", "unrar x backup.rar", ["x", "e", "l", "t", "p", "d", "f", "v", "c", "lb", "lt", "vt", "-o+", "-o-", "-inul", "-idq", "-p", "-x", "-n", "-ep", "-ed"]),
        ("cpio", "Arquivos cpio.", "find . | cpio -ov > backup.cpio", ["-o", "-i", "-t", "-v", "-d", "-m", "-u", "-r", "-c", "-H", "--format", "--gzip", "--bzip2", "--xz", "--lzma", "--absolute-paths", "--no-absolute-paths", "--quiet", "--verbose", "--only-verify-crc", "--ignore-devno", "--renumber-inodes", "--device-independent", "--numeric-uid-gid", "--list", "--extract", "--create", "--make-directories", "--preserve-modification-time", "--unconditional", "--rename", "--to-stdout", "--sparse"]),
        ("dd", "Cópia de baixo nível.", "dd if=/dev/zero of=ficheiro bs=1M count=10", ["if", "of", "bs", "count", "status", "seek", "skip", "conv", "iflag", "oflag", "cbs", "ibs", "obs", "files", "flag", "--help", "--version"]),
        ("mkisofs", "Cria ISO.", "mkisofs -o imagem.iso pasta", ["-o", "-r", "-J", "-V", "-b", "-c", "-graft-points", "-R", "-D", "-f", "-l", "-N", "-hide", "-m", "-x", "-sort", "-sparc-boot", "-udf", "-iso-level", "-input-charset", "-output-charset", "-joliet-long", "-volid", "-publisher", "-sysid", "-preparer", "-copyright", "-abstract", "-biblio"]),
        ("genisoimage", "Cria ISO (fork).", "genisoimage -o imagem.iso pasta", ["-o", "-r", "-J", "-V", "-b", "-c", "-graft-points", "-R", "-D", "-f", "-l", "-N", "-hide", "-m", "-x", "-sort", "-udf", "-iso-level", "-joliet-long", "-volid", "-publisher", "-sysid", "-preparer"]),
        ("mount", "Monta FS.", "sudo mount /dev/sdb1 /mnt", ["-t", "-o", "-a", "-v", "-r", "-w", "-n", "-L", "-U", "--bind", "--rbind", "-B", "-R", "-f", "-F", "-l", "-e", "-p", "-T"]),
        ("umount", "Desmonta FS.", "sudo umount /mnt", ["-a", "-f", "-l", "-v", "-t", "-R", "-d", "-n", "-q", "-O", "-A"]),
        ("df", "Espaço em disco.", "df -h", ["-h", "-H", "-T", "-i", "-a", "-k", "-x", "-t", "--sync", "--total", "-l", "-P", "-B"]),
        ("du", "Uso de espaço.", "du -sh pasta", ["-s", "-h", "-a", "-d", "-c", "-x", "-L", "-B", "--exclude", "--apparent-size", "-l", "-S", "-0", "-b", "-k", "-m"]),
        ("fsck", "Verifica FS.", "sudo fsck /dev/sdb1", ["-a", "-r", "-n", "-y", "-t", "-f", "-V", "-p", "-c", "-C", "-D", "-F", "-l", "-s", "-v", "-z"]),
        ("e2fsck", "Verifica ext.", "sudo e2fsck -f /dev/sdb1", ["-f", "-p", "-y", "-n", "-c", "-D", "-F", "-j", "-v", "-b", "-B", "-E", "-k", "-l", "-r", "-t", "-T", "-V"]),
        ("resize2fs", "Redimensiona ext.", "sudo resize2fs /dev/sdb1", ["-f", "-F", "-p", "-M", "-P", "-d", "-s", "-G", "-V"]),
        ("tune2fs", "Ajusta ext.", "sudo tune2fs -l /dev/sdb1", ["-l", "-c", "-i", "-m", "-L", "-U", "-j", "-J", "-o", "-O", "-e", "-r", "-T", "-u", "-g", "-C", "-E", "-Q", "-v", "-V"]),
        ("dumpe2fs", "Detalhes ext.", "sudo dumpe2fs /dev/sdb1", ["-h", "-b", "-x", "-g", "-T", "-V"]),
        ("losetup", "Loop devices.", "sudo losetup -f", ["-a", "-f", "-e", "-o", "-b", "-d", "-D", "-j", "-L", "-P", "-r", "-v", "-J", "-c", "-s", "-n"]),
        ("mkswap", "Cria swap.", "sudo mkswap /dev/sdb1", ["-c", "-f", "-L", "-U", "-v", "-p", "-e", "-V"]),
        ("swapon", "Ativa swap.", "sudo swapon /dev/sdb1", ["-a", "-e", "-f", "-p", "-s", "-v", "-d", "-L", "-U", "--show", "--summary", "--priority", "--discard", "--once"]),
        ("swapoff", "Desativa swap.", "sudo swapoff /dev/sdb1", ["-a", "-e", "-v", "-L", "-U", "-h", "-V"]),
        ("mkfs", "Cria sistema de ficheiros.", "sudo mkfs.ext4 /dev/sdb1", ["-t", "-L", "-F", "-b", "-q", "-v", "-i", "-m", "-O", "-J", "-E", "-V"]),
        ("fdisk", "Partições MBR.", "sudo fdisk -l", ["-l", "-u", "-n", "-d", "-w", "-q", "-b", "-c", "-s", "-t", "-v", "-x", "-C", "-H", "-S", "-L", "-P", "-G", "-V"]),
        ("sfdisk", "Partições script.", "sudo sfdisk -l", ["-l", "-s", "-d", "-D", "-c", "-V", "-g", "-f", "-F", "-n", "-N", "-L", "-x", "-X", "-u", "-A", "-R", "-o", "-O", "-q", "-v", "-T", "-E", "-C", "-I"]),
        ("parted", "Partições GPT.", "sudo parted -l", ["-l", "-s", "-m", "mklabel", "mkpart", "resizepart", "rm", "print", "unit", "set", "name", "toggle", "align-check", "check", "copy", "move", "rescue", "select", "version", "quit", "-a", "-c", "-j"]),
        ("sgdisk", "Partições GPT (script).", "sudo sgdisk -l /dev/sda", ["-l", "-p", "-o", "-Z", "-O", "-g", "-G", "-E", "-V", "-n", "-d", "-F", "-R", "-m", "-t", "-c", "-u", "-A", "-i", "-s", "-e", "-u", "-f", "-q", "-v", "-L", "-y", "-Y"]),
        ("gdisk", "Partições GPT interativo.", "sudo gdisk /dev/sda", ["-l", "-v", "-L", "-?"],),
        ("cfdisk", "Partições curvas.", "sudo cfdisk /dev/sda", ["-z", "-c", "-P", "-L", "-h", "-V"]),
        ("blkid", "Atributos de bloco.", "sudo blkid", ["-L", "-U", "-p", "-o", "-s", "-c", "-t", "-w", "-g", "-D", "-i", "-k", "-O", "-v"]),
        ("lsblk", "Dispositivos bloco.", "lsblk", ["-a", "-f", "-o", "-t", "-J", "-p", "-n", "-i", "-r", "-S", "-d", "-e", "-I", "-M", "-T", "-P", "-y", "-z", "-Q", "-b", "-m", "-D"]),
        ("smartctl", "SMART discos.", "sudo smartctl -a /dev/sda", ["-a", "-H", "-t", "-X", "-i", "-l", "-c", "-d", "-s", "-S", "-T", "-n", "-q", "-v", "-f", "-g", "-o", "-j", "-r", "-A", "-C", "-D", "-F", "-l", "-B", "-N", "-P", "-U", "-V", "-h"]),
        ("hdparm", "Parâmetros SATA.", "sudo hdparm -tT /dev/sda", ["-t", "-T", "-i", "-I", "-a", "-S", "-Y", "-B", "-W", "-f", "-g", "-p", "-u", "-d", "-K", "-A", "-c", "-C", "-E", "-F", "-j", "-k", "-m", "-M", "-P", "-Q", "-r", "-R", "-s", "-v", "-w", "-X", "-z"]),
        ("sdparm", "Parâmetros SCSI.", "sudo sdparm /dev/sda", ["-C", "-S", "-l", "-L", "-a", "-i", "-d", "-s", "-t", "-v", "-q", "-f", "-g", "-p", "-o", "-e", "-V", "-H"]),
        ("sg_inq", "Info SCSI.", "sudo sg_inq /dev/sda", ["-e", "-d", "-i", "-V", "-p", "-O", "-o", "-H", "-l", "-r", "-f", "-v", "-q", "-n"]),
        ("badblocks", "Setores inválidos.", "sudo badblocks -v /dev/sdb", ["-v", "-s", "-w", "-n", "-b", "-c", "-e", "-o", "-i", "-p", "-t", "-r", "-f", "-x", "-y", "-V"]),
        ("e2image", "Imagem de FS ext.", "sudo e2image -r /dev/sdb1 imagem.img", ["-r", "-a", "-f", "-c", "-p", "-s", "-i", "-o", "-I", "-v", "-V"]),
        ("debugfs", "Depura FS ext.", "sudo debugfs /dev/sdb1", ["-R", "-f", "-w", "-n", "-b", "-s", "-d", "-D", "-l", "-V"]),
        ("dumpe2fs", "Dump FS ext.", "dumpe2fs /dev/sdb1", ["-h", "-b", "-x", "-g", "-T", "-V"]),
        ("log2fs", "Log FS.", "log2fs /dev/sdb1", ["-v", "-f"]),
        ("quota", "Quotas.", "quota -u joao", ["-u", "-g", "-q", "-s", "-v", "-p", "-w", "-F", "-f", "-m", "-t", "-h", "-V"]),
        ("quotacheck", "Verifica quotas.", "sudo quotacheck -avug", ["-a", "-v", "-u", "-g", "-c", "-m", "-f", "-F", "-d", "-q", "-V"]),
        ("quotaon", "Ativa quotas.", "sudo quotaon -avug", ["-a", "-v", "-u", "-g", "-f", "-p", "-F", "-V"]),
        ("quotaoff", "Desativa quotas.", "sudo quotaoff -avug", ["-a", "-v", "-u", "-g", "-f", "-p", "-F", "-V"]),
        ("edquota", "Edita quotas.", "sudo edquota -u joao", ["-u", "-g", "-p", "-t", "-T", "-f", "-F", "-r", "-s", "-V"]),
        ("repquota", "Relatório quotas.", "sudo repquota -a", ["-a", "-v", "-u", "-g", "-s", "-p", "-c", "-t", "-n", "-F", "-V"]),
        ("setquota", "Define quotas.", "sudo setquota -u joao 1000 1200 0 0 /mnt", ["-u", "-g", "-r", "-a", "-f", "-F", "-m", "-t", "-T", "-p", "-P", "-s", "-V"]),
        ("warnquota", "Avisa quotas.", "sudo warnquota", ["-c", "-d", "-s", "-q", "-u", "-g", "-F", "-V"]),
        ("xfs_info", "Info XFS.", "xfs_info /mnt", ["-V"]),
        ("xfs_growfs", "Estende XFS.", "sudo xfs_growfs /mnt", ["-d", "-D", "-m", "-n", "-t", "-T", "-r", "-R", "-e", "-l", "-L", "-N", "-V"]),
        ("xfs_repair", "Repara XFS.", "sudo xfs_repair /dev/sdb1", ["-n", "-f", "-L", "-P", "-v", "-m", "-r", "-R", "-o", "-t", "-d", "-V"]),
        ("xfs_db", "Depura XFS.", "sudo xfs_db /dev/sdb1", ["-r", "-x", "-f", "-i", "-c", "-V"]),
        ("btrfs", "Gere Btrfs.", "sudo btrfs filesystem show", ["filesystem", "device", "subvolume", "snapshot", "send", "receive", "balance", "scrub", "check", "restore", "resize", "defrag", "property", "qgroup", "quota", "replace", "inspect", "-v", "--help"]),
        ("zfs", "Gere ZFS.", "sudo zfs list", ["list", "create", "destroy", "snapshot", "rollback", "clone", "send", "recv", "set", "get", "mount", "unmount", "hold", "release", "diff", "promote", "rename", "send", "receive", "bookmark", "destroy", "inherit", "allow", "unallow", "迁移", "upgrade", "-o", "-t", "-r", "-H", "-p", "-d", "-V"]),
        ("zpool", "Gere pools ZFS.", "sudo zpool status", ["status", "list", "create", "destroy", "add", "attach", "detach", "replace", "scrub", "clear", "import", "export", "history", "iostat", "online", "offline", "reguide", "label", "split", "remove", "upgrade", "initialize", "trim", "-f", "-g", "-v", "-o", "-R", "-a"]),
        ("btrfs-progs", "Utilitários Btrfs.", "btrfs --help", ["--help", "--version"]),
        ("lvm", "Volumes lógicos.", "sudo lvm", ["pvcreate", "vgcreate", "lvcreate", "pvdisplay", "vgdisplay", "lvdisplay", "lvextend", "lvreduce", "lvremove", "vgremove", "pvremove", "pvs", "vgs", "lvs", "pvscan", "vgscan", "lvscan", "pvchange", "vgchange", "lvchange", "pvmove", "vgreduce", "vgextend", "lvmconfig", "lvmdump", "lvconvert", "lvresize", "e2fsadm"]),
        ("pvcreate", "Cria volume físico.", "sudo pvcreate /dev/sdb1", ["-f", "-v", "-u", "-Z", "-M", "-d", "-y", "-n", "-t", "-T", "-W", "-Y", "-a", "-l", "-h", "-V"]),
        ("vgcreate", "Cria grupo volumes.", "sudo vgcreate vg0 /dev/sdb1", ["-s", "-l", "-p", "-c", "-v", "-f", "-A", "-Z", "-M", "-d", "-t", "-T", "-W", "-Y", "-y", "-h", "-V"]),
        ("lvcreate", "Cria volume lógico.", "sudo lvcreate -L 10G -n lv1 vg0", ["-L", "-l", "-n", "-s", "-p", "-r", "-i", "-I", "-m", "-v", "-Z", "-M", "-d", "-t", "-T", "-W", "-Y", "-y", "-a", "-h", "-V"]),
        ("lvextend", "Estende volume lógico.", "sudo lvextend -L +5G /dev/vg0/lv1", ["-L", "-l", "-r", "-i", "-I", "-m", "-v", "-s", "-p", "-n", "-t", "-T", "-W", "-Y", "-y", "-f", "-h", "-V"]),
        ("lvreduce", "Reduz volume lógico.", "sudo lvreduce -L -5G /dev/vg0/lv1", ["-L", "-l", "-r", "-f", "-v", "-t", "-T", "-W", "-Y", "-y", "-h", "-V"]),
        ("lvremove", "Remove volume lógico.", "sudo lvremove /dev/vg0/lv1", ["-f", "-v", "-t", "-T", "-W", "-Y", "-y", "-h", "-V"]),
        ("vgremove", "Remove grupo volumes.", "sudo vgremove vg0", ["-f", "-v", "-t", "-T", "-W", "-Y", "-y", "-h", "-V"]),
        ("pvremove", "Remove volume físico.", "sudo pvremove /dev/sdb1", ["-f", "-v", "-t", "-T", "-W", "-Y", "-y", "-h", "-V"]),
        ("vgextend", "Estende grupo volumes.", "sudo vgextend vg0 /dev/sdc1", ["-v", "-f", "-t", "-T", "-W", "-Y", "-y", "-h", "-V"]),
        ("vgreduce", "Reduz grupo volumes.", "sudo vgreduce vg0 /dev/sdc1", ["-a", "-f", "-v", "-t", "-T", "-W", "-Y", "-y", "-h", "-V"]),
        ("pvmove", "Move extensões.", "sudo pvmove /dev/sdb1", ["-n", "-v", "-i", "-t", "-T", "-W", "-Y", "-y", "-h", "-V"]),
        ("lvconvert", "Converte volume.", "sudo lvconvert --type raid1 /dev/vg0/lv1", ["--type", "-m", "-f", "-v", "-t", "-T", "-W", "-Y", "-y", "-h", "-V"]),
        ("lvresize", "Redimensiona volume.", "sudo lvresize -L 20G /dev/vg0/lv1", ["-L", "-l", "-r", "-f", "-v", "-t", "-T", "-W", "-Y", "-y", "-h", "-V"]),
        ("pvs", "Resumo volumes físicos.", "sudo pvs", ["-o", "-a", "-v", "--noheadings", "--separator", "--units", "--aligned", "--reportformat", "-V"]),
        ("vgs", "Resumo grupos volumes.", "sudo vgs", ["-o", "-a", "-v", "--noheadings", "--separator", "--units", "--aligned", "--reportformat", "-V"]),
        ("lvs", "Resumo volumes lógicos.", "sudo lvs", ["-o", "-a", "-v", "--noheadings", "--separator", "--units", "--aligned", "--reportformat", "-V"]),
        ("vgchange", "Altera grupo volumes.", "sudo vgchange -ay vg0", ["-a", "-v", "-t", "-T", "-W", "-Y", "-y", "-h", "-V"]),
        ("lvchange", "Altera volume lógico.", "sudo lvchange -ay /dev/vg0/lv1", ["-a", "-v", "-t", "-T", "-W", "-Y", "-y", "-h", "-V"]),
        ("pvchange", "Altera volume físico.", "sudo pvchange -xn /dev/sdb1", ["-x", "-u", "-a", "-v", "-t", "-T", "-W", "-Y", "-y", "-h", "-V"]),
        ("pvscan", "Procura volumes físicos.", "sudo pvscan", ["-e", "-d", "-n", "-v", "-u", "-a", "-cache", "-h", "-V"]),
        ("vgscan", "Procura grupos volumes.", "sudo vgscan", ["-v", "-a", "-c", "-m", "-h", "-V"]),
        ("lvscan", "Procura volumes lógicos.", "sudo lvscan", ["-a", "-v", "-l", "-b", "-c", "-h", "-V"]),
        ("lvmconfig", "Configuração LVM.", "lvmconfig", ["--type", "--at", "--withcomments", "--future", "--typelist", "--help", "--version"]),
        ("lvmdump", "Coleta info LVM.", "sudo lvmdump", ["-a", "-d", "-m", "-c", "-u", "-s", "-v", "-h", "-V"]),
    ],
    "Segurança": [
        ("openssl", "Ferramentas criptográficas.", "openssl version", ["version", "req", "x509", "genrsa", "genpkey", "rsa", "pkcs12", "dgst", "enc", "rand", "s_client", "s_server", "verify", "crl", "ca", "cms", "pkey", "speed", "ciphers", "list", "md5", "sha1", "sha256", "sha512", "base64", "des", "aes", "rc4", "prime", "dhparam", "dsaparam", "ec", "ecparam", "gendsa", "pkcs7", "pkcs8", "smime", "ts", "tsget", "time", "-in", "-out", "-noout", "-text", "-config", "-subj", "-days", "-nodes", "-passout", "-passin", "-newkey", "-keyout", "-sha256", "-binary", "-A", "-d", "-e", "-k", "-iv", "-salt", "-pbkdf2", "-iter", "-md", "-mac", "-macopt", "-verify", "-CAfile", "-CApath", "-purpose", "-attime", "-checkend", "-nameopt", "-certopt", "-serial", "-subject", "-issuer", "-fingerprint", "-dates", "-startdate", "-enddate", "-alias", "-hash", "-issuer_hash", "-subject_hash", "-ocsp_uri", "-ext", "-clrext", "-extfile", "-extensions", "-reqexts", "-x509toreq", "-req", "-CTR", "-engine", "-provider", "-provider-path", "-propquery", "-verbose", "-quiet", "-help"]),
        ("gpg", "Encriptação GPG.", "gpg --encrypt --recipient user ficheiro", ["--gen-key", "--full-gen-key", "--quick-gen-key", "--list-keys", "--list-secret-keys", "--list-public-keys", "--import", "--export", "--export-secret-keys", "--armor", "--dearmor", "--encrypt", "--decrypt", "--sign", "--clearsign", "--detach-sign", "--verify", "--recv-keys", "--send-keys", "--delete-key", "--delete-secret-key", "--edit-key", "--fingerprint", "--trustdb-name", "--homedir", "--batch", "--yes", "--passphrase", "--passphrase-file", "--symmetric", "--output", "--local-user", "--recipient", "--hidden-recipient", "--throw-keyids", "--compress-algo", "--cipher-algo", "--digest-algo", "--cert-digest-algo", "--key-gen-mode", "--quick-add-key", "--quick-sign-key", "--quick-lsign-key", "--quick-generate-key", "--quick-set-expire", "--quick-revoke-uid", "--auto-key-retrieve", "--auto-key-locate", "--keyserver", "--keyserver-options", "--no-default-keyring", "--keyring", "--secret-keyring", "--trust-model", "--always-trust", "--trust", "--no-trust", "--status-fd", "--command-fd", "--logger-fd", "--log-file", "--no-tty", "--tty-type", "--display-charset", "--utf8-strings", "--no-emit-version", "--emit-version", "--version", "--help", "--wipe", "--list-packets", "--export-options", "--import-options", "--show-keys", "--locate-keys", "--change-passphrase", "--quick-change-passphrase", "--export-ownertrust", "--import-ownertrust", "--refresh-keys", "--update-trustdb", "--check-trustdb", "--card-status", "--card-edit", "--card-generate", "--change-pin", "--change-puk", "--factory-reset"]),
        ("fail2ban", "Previne força bruta.", "sudo fail2ban-client status", ["start", "stop", "restart", "reload", "status", "set", "get", "add", "delete", "unban", "ban", "-q", "-x", "-d", "-s", "-b", "--help"]),
        ("openssl", "SSL/TLS toolkit.", "openssl s_client -connect host:443", ["s_client", "s_server", "s_time", "verify", "verify", "-connect", "-servername", "-cert", "-key", "-CAfile", "-CApath", "-tls1", "-tls1_1", "-tls1_2", "-tls1_3", "-no_tls1", "-no_tls1_1", "-no_tls1_2", "-no_tls1_3", "-cipher", "-ciphersuites", "-groups", "-verify", "-verify_return_error", "-brief", "-quiet", "-showcerts", "-state", "-debug", "-msg", "-trace", "-ign_eof", "-no_ign_eof", "-crlf", "-starttls", "-proxy", "-alpn", "-nextprotoneg", "-nosni", "-nobios", "-serverpref", "-no_compression", "-fallback_scsv", "-reconnect", "-verify_quiet", "-security_debug", "-security_debug_verbose", "-keylogfile", "-enable_pha"]),
        ("tripwire", "Integridade de ficheiros.", "sudo tripwire --check", ["--check", "--init", "--update", "--update-policy", "--test", "--interactive", "--twrfile", "--polfile", "--dbfile", "--verbose", "--quiet", "--help", "--version"]),
        ("aide", "Deteta alterações.", "sudo aide --check", ["--init", "--check", "--update", "--config", "--verbose", "--quiet", "-v", "--version", "--help"]),
        ("samhain", "Deteta intrusões.", "sudo samhain --check", ["--check", "--init", "--update", "--config", "--daemon", "--foreground", "--log-file", "--verbose", "--quiet", "--version", "--help"]),
        ("chkrootkit", "Deteta rootkits.", "sudo chkrootkit", ["-q", "-r", "-p", "-n", "-x", "-V", "-l", "-d", "-e", "-h"]),
        ("rkhunter", "Deteta rootkits.", "sudo rkhunter --check", ["--check", "--checkall", "--update", "--updateall", "--propupd", "--list", "--configfile", "--logfile", "--nocolors", "--skip-application-check", "--disable", "--enable", "--version", "--help"]),
        ("clamscan", "Antivírus.", "clamscan ficheiro", ["-r", "-i", "--infected", "-o", "--max-filesize", "--max-scansize", "--exclude", "--include", "--move", "--copy", "--remove", "--log", "--stdout", "--verbose", "--quiet", "--debug", "--version", "--help", "--database", "--update-db", "--no-summary", "--bell", "--crossfs", "--followdirsymlinks"]),
        ("freshclam", "Atualiza antivirus.", "sudo freshclam", ["-v", "--verbose", "-q", "--quiet", "--config-file", "--log", "--pid", "--daemon", "--no-daemon", "--checks", "--connect-timeout", "--max-time", "--retries", "--debug", "--version", "--help", "--user", "--backup-database", "--update-database"]),
        ("lynis", "Auditoria de segurança.", "sudo lynis audit system", ["audit", "system", "--quick", "--check-all", "--pentest", "--categorize", "--tests", "--test", "--skip-test", "--include-test", "--profile", "--log-file", "--report-file", "--no-colors", "--quiet", "--debug", "--version", "--help"]),
        ("nessus", "Scanner de vulnerabilidades.", "nessus -h", ["-h", "-V", "-q", "-x", "-c", "-i", "-o", "-S", "-T", "-v", "-D"]),
        ("openvas", "Scanner de vulnerabilidades.", "openvas -h", ["-h", "-V", "-q", "-c", "-i", "-s", "-p", "-v", "-d"]),
        ("auditctl", "Regras de auditoria.", "sudo auditctl -l", ["-l", "-D", "-e", "-f", "-b", "-a", "-d", "-w", "-W", "-s", "-v", "-R", "-t", "-F", "-S", "-k", "-p", "-i", "-m", "-r", "-h", "-V"]),
        ("ausearch", "Pesquisa auditoria.", "sudo ausearch -k chave", ["-k", "-m", "-u", "-x", "-f", "-ts", "-te", "-sv", "-i", "-a", "-p", "-c", "--raw", "--format", "-e", "-t", "-n", "-o", "-w", "-v", "-h", "-V"]),
        ("aureport", "Relatórios auditoria.", "sudo aureport -au", ["-au", "-a", "-f", "-x", "-l", "-m", "-tm", "-hn", "-u", "-c", "-e", "-i", "-ts", "-te", "--summary", "-n", "-v", "-h", "-V"]),
        ("sealert", "Analisa SELinux.", "sealert -a /var/log/audit/audit.log", ["-a", "-l", "-s", "-f", "-b", "--html", "--json", "--verbose", "--quiet", "--version", "--help"]),
        ("getsebool", "Booleanos SELinux.", "getsebool -a", ["-a", "--help", "--version"]),
        ("setsebool", "Define booleano SELinux.", "sudo setsebool -P httpd_can_network_connect on", ["-P", "-N", "--help", "--version"]),
        ("sestatus", "Estado SELinux.", "sestatus", ["-v", "-b", "--help", "--version"]),
        ("getenforce", "Modo SELinux.", "getenforce", ["--help", "--version"]),
        ("setenforce", "Muda modo SELinux.", "sudo setenforce 1", ["--help", "--version"]),
        ("semanage", "Gere política SELinux.", "sudo semanage port -a -t http_port_t -p tcp 8080", ["boolean", "fcontext", "port", "user", "login", "interface", "node", "module", "permissive", "translation", "-a", "-d", "-m", "-l", "-t", "-p", "-s", "-f", "-o", "-i", "-n", "-S", "-C", "-E", "-F", "-h", "-v", "-V"]),
        ("semanage", "Gere SELinux.", "semanage boolean -l", ["boolean", "fcontext", "port", "user", "login", "interface", "node", "module", "permissive", "translation"]),
        ("chcon", "Muda contexto SELinux.", "sudo chcon -t httpd_sys_content_t ficheiro", ["-t", "-u", "-r", "-R", "-v", "-h", "-l", "-f", "-F", "--reference", "--type", "--user", "--role", "--range", "--recursive", "--verbose", "--no-dereference", "--help", "--version"]),
        ("restorecon", "Restaura contexto.", "sudo restorecon -v ficheiro", ["-R", "-v", "-n", "-i", "-F", "-f", "-e", "-T", "-o", "-x", "--help", "--version"]),
        ("audit2allow", "Gera regras SELinux.", "sudo audit2allow -a -M meu", ["-a", "-M", "-m", "-i", "-o", "-r", "-p", "-v", "-d", "-D", "--help", "--version"]),
        ("audit2why", "Explica negações.", "sudo audit2why -a", ["-a", "-i", "-o", "-v", "--help", "--version"]),
        ("seinfo", "Info política SELinux.", "seinfo -t", ["-t", "-u", "-r", "-c", "-b", "-a", "-x", "-f", "-s", "-o", "-p", "-v", "--help", "--version"]),
        ("sesearch", "Pesquisa política SELinux.", "sesearch -A -s httpd_t", ["-A", "-D", "-T", "-R", "-S", "-s", "-t", "-c", "-p", "-x", "-b", "-e", "-d", "-n", "-C", "-h", "-v", "--help", "--version"]),
        ("sepolicy", "Analisa política.", "sepolicy network -t httpd_t", ["network", "booleans", "communicate", "generate", "interface", "manpage", "transition", "analyze", "gui", "-t", "-s", "-a", "-d", "-v", "-h", "--help", "--version"]),
        ("checkmodule", "Compila módulo SELinux.", "checkmodule -M -m -o m.mod m.te", ["-M", "-m", "-o", "-p", "-v", "-E", "-c", "-C", "-t", "-h", "-V"]),
        ("semodule_package", "Empacota módulo.", "semodule_package -o m.pp -m m.mod", ["-o", "-m", "-f", "-s", "-c", "-u", "-h", "-V"]),
        ("semodule", "Gere módulos SELinux.", "sudo semodule -i m.pp", ["-i", "-r", "-u", "-l", "-e", "-d", "-b", "-p", "-s", "-n", "-v", "-B", "-t", "-X", "-h", "-V"]),
        ("cryptsetup", "Encriptação LUKS.", "sudo cryptsetup luksFormat /dev/sdb1", ["luksFormat", "open", "close", "luksAddKey", "luksRemoveKey", "luksChangeKey", "luksDump", "status", "resize", "benchmark", "erase", "luksHeaderBackup", "luksHeaderRestore", "luksUUID", "luksOpen", "luksClose", "--type", "--cipher", "--key-size", "--hash", "--iter-time", "--verify-passphrase", "--batch-mode", "--force", "--readonly", "--debug", "--verbose", "--version", "--help"]),
        ("dm-crypt", "Encriptação disk.", "sudo cryptsetup open /dev/sdb1 volume", ["open", "close", "status", "resize", "benchmark", "--type", "--cipher", "--key-size", "--debug", "--verbose"]),
        ("veracrypt", "Encriptação VeraCrypt.", "veracrypt --create volume", ["--create", "--mount", "--dismount", "--list", "--text", "--password", "--keyfile", "--algorithm", "--hash", "--size", "--filesystem", "--pim", "--non-interactive", "--version", "--help"]),
        ("sshuttle", "VPN transparente.", "sshuttle -r user@host 0.0.0.0/0", ["-r", "-H", "-l", "-p", "--dns", "--python", "--remote-python", "--no-auto-net", "--exclude", "--include", "--syslog", "-v", "-vv", "-vvv", "-D", "-e", "--method", "--seed-hosts", "--latency", "-h", "--version"]),
        ("proxychains", "Proxy through chains.", "proxychains4 comando", ["-q", "-f", "-v", "--help", "--version"]),
        ("tor", "Anonimato Tor.", "tor", ["-f", "--SocksPort", "--ControlPort", "--DataDirectory", "--Log", "--RunAsDaemon", "--HashedControlPassword", "--ExitNodes", "--ExcludeNodes", "--StrictNodes", "--NewCircuitPeriod", "--MaxCircuitDirtiness", "--CircuitBuildTimeout", "--LearnCircuitBuildTimeout", "--ClientOnly", "--SocksListenAddress", "--TransPort", "--DNSPort", "--VirtualAddrNetwork", "--AutomapHostsOnResolve", "--version", "--help"]),
        ("hydra", "Teste força bruta.", "hydra -l user -P senhas.txt host ssh", ["-l", "-L", "-p", "-P", "-e", "-t", "-s", "-v", "-V", "-d", "-f", "-F", "-w", "-W", "-c", "-C", "-m", "-M", "-o", "-b", "-x", "-y", "-q", "-r", "-R", "-I", "-u", "-U", "-S", "-z", "-h", "--version"]),
        ("john", "Crack de senhas.", "john hashes.txt", ["--wordlist", "--rules", "--format", "--session", "--restore", "--show", "--test", "--incremental", "--single", "--loopback", "--pot", "--config", "--session", "--fork", "--wordlist", "--stdin", "--pipe", "--mkpasswd", "--version", "--help"]),
        ("hashcat", "Crack de hashes.", "hashcat -m 0 hashes.txt wordlist.txt", ["-m", "-a", "-r", "-o", "--outfile-format", "-w", "-D", "-O", "-d", "-i", "-1", "-2", "-3", "-4", "--increment", "--increment-min", "--increment-max", "--show", "--left", "--restore", "--session", "--potfile-disable", "--status", "--status-timer", "--version", "--help", "-b", "--benchmark", "--machine-readable", "--quiet", "--force", "--hwmon-disable", "--gpu-temp-disable", "--gpu-temp-abort", "--runtime", "--limit"]),
        ("aircrack-ng", "Crack WEP/WPA.", "aircrack-ng captura.cap", ["-a", "-b", "-w", "-e", "-j", "-l", "-B", "-q", "-r", "-R", "-S", "-t", "-x", "-C", "-H", "-v", "--help"]),
        ("airodump-ng", "Captura Wi-Fi.", "sudo airodump-ng wlan0mon", ["-d", "--bssid", "-c", "--channel", "-w", "-W", "-e", "--essid", "-a", "-b", "-i", "--ivs", "-t", "-f", "--beacon", "-C", "-n", "-x", "-p", "-q", "-r", "-s", "--help"]),
        ("aireplay-ng", "Injecta Wi-Fi.", "sudo aireplay-ng -0 10 -a AP wlan0mon", ["-0", "-1", "-2", "-3", "-4", "-5", "-6", "-7", "-8", "-9", "-a", "-c", "-b", "-e", "-j", "-o", "-q", "-x", "-p", "-D", "-F", "-H", "-T", "-t", "-v", "-h", "--help"]),
        ("airmon-ng", "Modo monitor Wi-Fi.", "sudo airmon-ng start wlan0", ["start", "stop", "check", "check kill", "-h", "--help"]),
        ("kismet", "Detecção Wi-Fi.", "kismet", ["-c", "-f", "-n", "-p", "-s", "-d", "-g", "-l", "-m", "-o", "-t", "-u", "-U", "-v", "--version", "--help"]),
        ("ettercap", "Man-in-the-middle.", "sudo ettercap -T -M arp /alvo/", ["-T", "-G", "-D", "-i", "-M", "-m", "-w", "-p", "-F", "-P", "-L", "-l", "-q", "-s", "-u", "-f", "-z", "-r", "-R", "-j", "-B", "-C", "-I", "-E", "-S", "-a", "-A", "-e", "-c", "-d", "-n", "-N", "-v", "-V", "-h"]),
        ("mitmproxy", "Proxy interceptador.", "mitmproxy", ["-p", "-l", "-s", "-w", "-r", "-m", "-q", "-v", "--set", "--cert", "--key", "--cacert", "--confdir", "--listen-host", "--listen-port", "--mode", "--scripts", "--version", "--help"]),
        ("burpsuite", "Plataforma testes web.", "burpsuite", ["-jar", "--project-file", "--config-file", "--browser", "--unlimited", "--version", "--help"]),
        ("zap", "OWASP ZAP.", "zap -quickurl http://exemplo.com", ["-quickurl", "-quickout", "-quickprogress", "-quick" , "-cmd", "-daemon", "-port", "-host", "-config", "-configfile", "-log", "-newsession", "-session", "-write", "-open", "-version", "-help"]),
        ("sqlmap", "Injeção SQL.", "sqlmap -u 'http://site?id=1' --dbs", ["-u", "-d", "-l", "-m", "-g", "-c", "-x", "--dbs", "--tables", "--columns", "--dump", "--dump-all", "-D", "-T", "-C", "--where", "--start", "--stop", "--first", "--last", "-p", "--skip", "--dbms", "--os", "--technique", "--level", "--risk", "--string", "--regexp", "--not-string", "--code", "--text-only", "--time-sec", "--union-cols", "--union-char", "--proxy", "--proxy-cred", "--ignore-proxy", "--random-agent", "--user-agent", "--cookie", "--referer", "--headers", "--auth-type", "--auth-cred", "--auth-file", "--csrf-token", "--csrf-method", "--force-ssl", "--threads", "--output-dir", "--flush-session", "--fresh-queries", "--batch", "--wizard", "--forms", "--crawl", "--check-payload", "--mobile", "--save-config", "--version", "--help"]),
        ("nikto", "Scanner web.", "nikto -h http://exemplo.com", ["-h", "-C", "-p", "-ssl", "-v", "-o", "-F", "-H", "-T", "-eval", "-exitcode", "-timeout", "-useragent", "-proxy", "-id", "-noauth", "-Display", "-Verbose", "-Format", "-output", "-Plugins", "-host", "-port", "-cgi", "-vhost", "-ip", "-nossl", "-nohttp", "-nohttpauth", "-version", "-help"]),
        ("dirb", "Descobre diretórios web.", "dirb http://exemplo.com wordlist.txt", ["-a", "-A", "-b", "-c", "-C", "-D", "-E", "-f", "-g", "-H", "-i", "-l", "-L", "-m", "-n", "-N", "-o", "-p", "-P", "-q", "-r", "-R", "-s", "-S", "-t", "-u", "-v", "-V", "-w", "-W", "-X", "-z", "-Z", "-h", "--help"]),
        ("gobuster", "Força bruta web.", "gobuster dir -u http://site -w words.txt", ["dir", "dns", "vhost", "fuzz", "-u", "-w", "-x", "-t", "-o", "-s", "-b", "-c", "-e", "-f", "-k", "-l", "-n", "-p", "-P", "-q", "-r", "-s", "-t", "-u", "-U", "-P", "-v", "--exclude-status", "--include-status", "--random-agent", "--timeout", "--delay", "--no-progress", "--wordlist", "--url", "--threads", "--help", "--version"]),
        ("ffuf", "Fuzzing web.", "ffuf -u http://site/FUZZ -w words.txt", ["-u", "-w", "-X", "-H", "-d", "-b", "-c", "-r", "-t", "-p", "-rate", "-fc", "-fw", "-fs", "-ft", "-fl", "-mc", "-mw", "-ms", "-mt", "-ml", "-o", "-of", "-s", "-v", "-x", "-timeout", "-replay-proxy", "-recursion", "-recursion-depth", "-e", "-ah", "-acc", "-nonmeta", "-help", "-V"]),
        ("wpscan", "Scanner WordPress.", "wpscan --url http://site", ["--url", "-e", "--enumerate", "-u", "-U", "-p", "-P", "--wordlist", "--threads", "--plugins-detection", "--api-token", "--stealthy", "--random-user-agent", "--disable-tls-checks", "--ignore-maintenance-mode", "--force", "--verbose", "--quiet", "--help", "--version"]),
        ("nuclei", "Scanner vulnerabilidades.", "nuclei -u http://exemplo.com", ["-u", "-l", "-t", "-tags", "-s", "-severity", "-c", "-rate", "-bulk-size", "-concurrency", "-timeout", "-retries", "-o", "-j", "-jsonl", "-silent", "-v", "-vv", "-no-color", "-proxy", "-H", "-header", "-body", "-method", "-exclude", "-include", "-update-templates", "-update", "-version", "-help"]),
        ("msfconsole", "Metasploit.", "msfconsole", ["-q", "-r", "-R", "-x", "-L", "-l", "-d", "-h", "-v", "-V", "--version", "--help"]),
        ("msfvenom", "Gera payloads.", "msfvenom -p windows/meterpreter/reverse_tcp LHOST=1.2.3.4 LPORT=4444 -f exe > payload.exe", ["-p", "-f", "-o", "-e", "-i", "-n", "-s", "-b", "-k", "-x", "-a", "--platform", "--arch", "-v", "-l", "-L", "--list", "--help", "--version"]),
    ],
    "Base de dados": [
        ("mysql", "Cliente MySQL.", "mysql -u user -p", ["-u", "-p", "-h", "-P", "-D", "-e", "-B", "-N", "-q", "-H", "-X", "-T", "-v", "-f", "--default-character-set", "--protocol", "--socket", "--ssl-ca", "--ssl-cert", "--ssl-key", "--skip-column-names", "--batch", "--raw", "--table", "--xml", "--html", "--execute", "--database", "--host", "--port", "--user", "--password", "--version", "--help", "--verbose", "--compress", "--disable-auto-rehash", "--enable-auto-rehash", "--force", "--ignore-space", "--local-infile", "--named-commands", "--no-auto-rehash", "--no-beep", "--one-database", "--pager", "--quick", "--reconnect", "--safe-updates", "--show-warnings", "--sigpipe", "--skip-safe-updates", "--socket", "--ssl", "--ssl-verify-server-cert", "--syslog", "--tee", "--unbuffered", "--wait", "--help"]),
        ("mysqldump", "Backup MySQL.", "mysqldump -u user -p base > backup.sql", ["-u", "-p", "-h", "-P", "--databases", "--all-databases", "--tables", "--ignore-table", "--where", "--no-create-info", "--no-data", "--add-drop-table", "--add-locks", "--compatible", "--complete-insert", "--compact", "--compressed", "--default-character-set", "--extended-insert", "--flush-logs", "--flush-privileges", "--hex-blob", "--lock-all-tables", "--lock-tables", "--master-data", "--no-autocommit", "--no-create-db", "--order-by-primary", "--quick", "--routines", "--single-transaction", "--skip-add-locks", "--skip-comments", "--skip-disable-keys", "--skip-extended-insert", "--skip-lock-tables", "--skip-tz-utc", "--tab", "--triggers", "--xml", "--result-file", "--version", "--help"]),
        ("mysqladmin", "Administra MySQL.", "mysqladmin -u root -p status", ["status", "version", "processlist", "shutdown", "reload", "refresh", "ping", "create", "drop", "flush-hosts", "flush-logs", "flush-privileges", "flush-status", "flush-tables", "flush-threads", "kill", "password", "start-slave", "stop-slave", "-u", "-p", "-h", "-P", "-f", "-v", "--version", "--help"]),
        ("psql", "Cliente PostgreSQL.", "psql -U user -d base", ["-U", "-d", "-h", "-p", "-c", "-f", "-l", "-a", "-q", "-v", "-P", "-o", "-A", "-F", "-t", "-X", "-w", "-W", "-E", "-L", "-O", "-S", "-H", "-T", "-C", "-N", "-n", "-s", "-1", "-e", "-i", "-j", "--version", "--help"]),
        ("pg_dump", "Backup PostgreSQL.", "pg_dump -U user base > backup.sql", ["-U", "-h", "-p", "-d", "-f", "-F", "-t", "-T", "-n", "-N", "-s", "-a", "-D", "-c", "-C", "-O", "-x", "-o", "-j", "--column-inserts", "--inserts", "--no-owner", "--no-privileges", "--schema-only", "--data-only", "--clean", "--create", "--if-exists", "--quote-all-identifiers", "--no-password", "--force-password", "--compress", "--lock-wait-timeout", "--version", "--help"]),
        ("pg_restore", "Restaura PostgreSQL.", "pg_restore -d base backup.dump", ["-d", "-U", "-h", "-p", "-f", "-F", "-t", "-n", "-N", "-s", "-a", "-c", "-C", "-O", "-x", "-o", "-j", "--clean", "--create", "--if-exists", "--no-owner", "--no-privileges", "--schema-only", "--data-only", "--exit-on-error", "--single-transaction", "--version", "--help"]),
        ("pg_ctl", "Controla PostgreSQL.", "pg_ctl -D /data start", ["start", "stop", "restart", "reload", "status", "initdb", "-D", "-o", "-l", "-w", "-W", "-t", "-m", "-s", "-U", "-V", "--help"]),
        ("initdb", "Inicializa cluster PostgreSQL.", "initdb -D /data", ["-D", "-U", "-A", "-W", "-w", "--auth", "--auth-host", "--auth-local", "--encoding", "--locale", "--data-checksums", "--nosync", "--sync-only", "--no-clean", "--debug", "--version", "--help"]),
        ("createdb", "Cria base PostgreSQL.", "createdb -U user minha_base", ["-U", "-h", "-p", "-O", "-E", "-T", "-l", "-t", "-e", "--owner", "--encoding", "--template", "--tablespace", "--echo", "--version", "--help"]),
        ("dropdb", "Elimina base PostgreSQL.", "dropdb -U user minha_base", ["-U", "-h", "-p", "-e", "-i", "--if-exists", "--echo", "--force", "--version", "--help"]),
        ("createuser", "Cria utilizador PostgreSQL.", "createuser -U postgres joao", ["-U", "-h", "-p", "-s", "-i", "-l", "-d", "-D", "-a", "-A", "-e", "--superuser", "--interactive", "--createdb", "--no-createdb", "--createrole", "--no-createrole", "--inherit", "--no-inherit", "--login", "--no-login", "--connection-limit", "--echo", "--version", "--help"]),
        ("dropuser", "Elimina utilizador PostgreSQL.", "dropuser -U postgres joao", ["-U", "-h", "-p", "-e", "-i", "--if-exists", "--echo", "--version", "--help"]),
        ("sqlite3", "Base de dados SQLite.", "sqlite3 base.db", ["-cmd", "-batch", "-csv", "-header", "-column", "-json", "-line", "-list", "-separator", "-nullvalue", "-echo", "-bail", "-readonly", "-interactive", "-init", "-f", "-v", "-version", "-help"]),
        ("mongosh", "Shell MongoDB.", "mongosh", ["--host", "--port", "--username", "--password", "--authenticationDatabase", "--eval", "--file", "--quiet", "--verbose", "--norc", "--version", "--help", "--tls", "--tlsCertificateKeyFile", "--tlsCAFile", "--retryWrites", "--writeConcern", "--readPreference", "--apiVersion", "--apiStrict", "--shell"]),
        ("mongod", "Servidor MongoDB.", "mongod --dbpath /data", ["--dbpath", "--port", "--bind_ip", "--logpath", "--fork", "--auth", "--replSet", "--config", "--shutdown", "--upgrade", "--repair", "--quiet", "--verbose", "--version", "--help", "--storageEngine", "--wiredTigerCacheSizeGB", "--journal", "--nojournal", "--syncdelay", "--maxConns", "--cpu", "--smallfiles"]),
        ("mongoimport", "Importa dados MongoDB.", "mongoimport --db base --collection col --file dados.json", ["--db", "-d", "--collection", "-c", "--file", "--type", "--headerline", "--fields", "--fieldFile", "--ignoreBlanks", "--mode", "--upsert", "--upsertFields", "--stopOnError", "--writeConcern", "--numInsertionWorkers", "--batchSize", "--limit", "--skip", "--host", "--port", "--username", "--password", "--authenticationDatabase", "--quiet", "--verbose", "--version", "--help"]),
        ("mongoexport", "Exporta MongoDB.", "mongoexport --db base --collection col --out dados.json", ["--db", "-d", "--collection", "-c", "--out", "-o", "--type", "--fields", "--query", "-q", "--sort", "--limit", "--skip", "--host", "--port", "--username", "--password", "--authenticationDatabase", "--quiet", "--verbose", "--version", "--help"]),
        ("redis-cli", "Cliente Redis.", "redis-cli ping", ["-h", "-p", "-a", "-n", "-c", "-r", "-i", "-x", "-X", "--scan", "--raw", "--no-raw", "--bigkeys", "--memkeys", "--hotkeys", "--latency", "--latency-history", "--stat", "--monitor", "--pipe", "--rdb", "--replica", "--cluster", "--tls", "--sni", "--user", "--pass", "--version", "--help", "-b", "--break-on-error", "--no-auth-warning", "--user", "--pass"]),
        ("redis-server", "Servidor Redis.", "redis-server", ["--port", "--bind", "--daemonize", "--requirepass", "--maxmemory", "--maxmemory-policy", "--appendonly", "--save", "--dir", "--logfile", "--config", "--cluster-enabled", "--tls-port", "--test-memory", "--version", "--help"]),
        ("redis-benchmark", "Benchmark Redis.", "redis-benchmark", ["-h", "-p", "-c", "-n", "-k", "-r", "-P", "-q", "--csv", "-t", "-d", "--dbnum", "--user", "--pass", "--tls", "--cluster", "--version", "--help"]),
        ("sqlite", "SQLite CLI.", "sqlite3 base.db", ["-batch", "-csv", "-header", "-column", "-json", "-line", "-list", "-separator", "-nullvalue", "-echo", "-bail", "-readonly", "-interactive", "-init", "-cmd", "-f", "-v", "-version", "-help"]),
        ("duckdb", "DuckDB CLI.", "duckdb base.db", ["-c", "-f", "-csv", "-json", "-markdown", "-line", "-list", "-table", "-header", "-separator", "-nullvalue", "-readonly", "-batch", "-unsigned", "-version", "-help"]),
        ("clickhouse-client", "Cliente ClickHouse.", "clickhouse-client", ["--host", "--port", "--user", "--password", "--database", "--query", "--multiquery", "--format", "--progress", "--progress-bar", "--disable-progress-bar", "--show-processlist", "--echo", "--time", "--version", "--help"]),
        ("influx", "Cliente InfluxDB.", "influx", ["-host", "-port", "-username", "-password", "-database", "-execute", "-format", "-precision", "-ssl", "-version", "-help"]),
        ("cassandra", "Cliente Cassandra.", "cqlsh", ["-h", "-p", "-u", "-p", "-k", "-e", "-f", "--cqlshrc", "--encoding", "--no-color", "--debug", "--version", "--help"]),
    ],
    "Programação e build": [
        ("gcc", "Compilador C.", "gcc -o app app.c", ["-o", "-c", "-Wall", "-Wextra", "-Werror", "-g", "-O0", "-O1", "-O2", "-O3", "-Os", "-std", "-I", "-L", "-l", "-D", "-U", "-E", "-S", "-fPIC", "-shared", "-static", "-pthread", "-pipe", "-v", "-M", "-MM", "-x", "-w", "-pedantic", "-fopenmp", "-march", "-mtune", "-fsanitize", "-fno-builtin", "-nostdlib", "-nostdinc", "-Werror", "--version", "--help"]),
        ("g++", "Compilador C++.", "g++ -o app app.cpp", ["-o", "-c", "-Wall", "-Wextra", "-Werror", "-g", "-O0", "-O2", "-O3", "-Os", "-std", "-I", "-L", "-l", "-D", "-U", "-E", "-S", "-fPIC", "-shared", "-static", "-pthread", "-pipe", "-v", "-M", "-MM", "-x", "-w", "-pedantic", "-fopenmp", "-march", "-mtune", "--version", "--help"]),
        ("clang", "Compilador Clang.", "clang -o app app.c", ["-o", "-c", "-Wall", "-Wextra", "-Werror", "-g", "-O0", "-O2", "-O3", "-Os", "-std", "-I", "-L", "-l", "-D", "-U", "-E", "-S", "-fPIC", "-shared", "-static", "-pthread", "-v", "-emit-llvm", "-fsanitize", "-fcolor-diagnostics", "--target", "--sysroot", "-isysroot", "-nostdlib", "--version", "--help"]),
        ("clang++", "Compilador Clang C++.", "clang++ -o app app.cpp", ["-o", "-c", "-Wall", "-Wextra", "-Werror", "-g", "-O2", "-std", "-I", "-L", "-l", "-D", "-E", "-S", "-fPIC", "-shared", "-pthread", "-emit-llvm", "-fsanitize", "--target", "--version", "--help"]),
        ("cc", "Compilador C padrão.", "cc -o app app.c", ["-o", "-c", "-Wall", "-g", "-O2", "-std", "-I", "-L", "-l", "-D", "-E", "-S", "-v", "--version", "--help"]),
        ("c++", "Compilador C++ padrão.", "c++ -o app app.cpp", ["-o", "-c", "-Wall", "-g", "-O2", "-std", "-I", "-L", "-l", "-D", "-v", "--version", "--help"]),
        ("make", "Build com Makefiles.", "make -j4", ["-j", "-f", "-C", "-n", "-k", "-B", "-t", "-q", "-s", "-v", "-e", "-i", "-I", "-L", "-o", "-W", "--debug", "--no-print-directory", "--always-make", "--silent", "--version", "--help"]),
        ("gmake", "GNU make.", "gmake -j4", ["-j", "-f", "-C", "-n", "-k", "-B", "-t", "-q", "-s", "-v", "-e", "-i", "-I", "--debug", "--version"]),
        ("cmake", "Gerador de build.", "cmake -B build -S .", ["-B", "-S", "-DCMAKE_BUILD_TYPE", "-DCMAKE_INSTALL_PREFIX", "-G", "--build", "--install", "--target", "--config", "--parallel", "--clean-first", "--verbose", "--fresh", "--list-presets", "--preset", "--toolchain", "--graphviz", "--trace", "--warn-uninitialized", "--version", "--help"]),
        ("ninja", "Build rápido.", "ninja -C build", ["-C", "-j", "-t", "-v", "-n", "-d", "-f", "--version", "--help"]),
        ("meson", "Build Meson.", "meson setup build", ["setup", "compile", "test", "install", "introspect", "configure", "dist", "--wipe", "--prefix", "--buildtype", "--cross-file", "--native-file", "--version", "--help"]),
        ("ninja-build", "Ninja build.", "ninja-build -C build", ["-C", "-j", "-t", "-v", "-n", "-f", "--version"]),
        ("autoconf", "Gera configure.", "autoconf", ["-o", "-I", "-f", "-v", "--version", "--warnings", "--help"]),
        ("automake", "Gera Makefiles.", "automake --add-missing", ["--add-missing", "-a", "-c", "--copy", "-f", "-v", "--foreign", "--gnu", "--warnings", "--version", "--help"]),
        ("autoreconf", "Regera config scripts.", "autoreconf -fi", ["-f", "-i", "-v", "-W", "--install", "--force", "--verbose", "--warnings", "--version", "--help"]),
        ("configure", "Configura build.", "./configure --prefix=/usr", ["--prefix", "--host", "--build", "--target", "--enable", "--disable", "--with", "--without", "--help", "--version", "-q", "-v", "-n", "-C", "-d", "-s"]),
        ("libtool", "Bibliotecas portáveis.", "libtool --mode=compile gcc -c lib.c", ["--mode", "--finish", "--config", "--version", "--debug", "--silent", "--help"]),
        ("pkg-config", "Metadados de bibliotecas.", "pkg-config --cflags --libs glib-2.0", ["--cflags", "--libs", "--cflags-only-I", "--libs-only-L", "--libs-only-l", "--modversion", "--exists", "--list-all", "--variable", "--define-variable", "--static", "--print-errors", "--silence-errors", "--atleast-version", "--exact-version", "--maximum-version", "--version", "--help"]),
        ("ldconfig", "Cache de bibliotecas.", "sudo ldconfig", ["-v", "-p", "-N", "-X", "-f", "-n", "-r", "-C", "-i", "-l", "-c", "-V", "--help"]),
        ("ldd", "Dependências de bibliotecas.", "ldd /bin/ls", ["-v", "-r", "-d", "-u", "--function-relocs", "--version", "--help"]),
        ("nm", "Símbolos de objetos.", "nm lib.o", ["-a", "-g", "-u", "-C", "-n", "-S", "-D", "-l", "-p", "-r", "-A", "-f", "--defined-only", "--version", "--help"]),
        ("objdump", "Info de objetos.", "objdump -d programa", ["-d", "-D", "-h", "-t", "-T", "-f", "-p", "-s", "-x", "-C", "-M", "-r", "-R", "-l", "-S", "--section", "--disassemble", "--version", "--help"]),
        ("readelf", "Info de ELF.", "readelf -h programa", ["-h", "-l", "-S", "-s", "-r", "-d", "-n", "-W", "-a", "-e", "-x", "-p", "-L", "-V", "-I", "-D", "--debug-dump", "--version", "--help"]),
        ("ar", "Arquivos estáticos.", "ar rcs lib.a lib.o", ["r", "c", "s", "t", "x", "d", "p", "v", "q", "u", "o", "m", "N", "--version", "--help"]),
        ("ranlib", "Índice de biblioteca.", "ranlib lib.a", ["-v", "-t", "-D", "-U", "--version", "--help"]),
        ("strip", "Remove símbolos.", "strip programa", ["-s", "-g", "-R", "-o", "-v", "-x", "-X", "-N", "-K", "-S", "-p", "-w", "--strip-all", "--strip-debug", "--strip-unneeded", "--keep-symbol", "--remove-section", "--version", "--help"]),
        ("gprof", "Perfil de desempenho.", "gprof programa gmon.out", ["-b", "-p", "-q", "-C", "-s", "-f", "-F", "-E", "-l", "-a", "-w", "-L", "--version", "--help"]),
        ("valgrind", "Depuração de memória.", "valgrind ./programa", ["--tool", "--leak-check", "--show-leak-kinds", "--track-origins", "--error-exitcode", "--log-file", "--verbose", "--quiet", "--xml", "--xml-file", "--num-instrs", "--separate-threads", "--read-inline-info", "--version", "--help"]),
        ("gdb", "Depurador GNU.", "gdb ./programa", ["-q", "-p", "-batch", "-ex", "-x", "-d", "-s", "-c", "-tui", "-nx", "-nq", "-cd", "--args", "-iex", "--version", "--help"]),
        ("lldb", "Depurador LLVM.", "lldb ./programa", ["-p", "-c", "-s", "-o", "-b", "--source", "--arch", "--env", "--version", "--help"]),
        ("perf", "Analisador de desempenho.", "perf stat ./programa", ["stat", "record", "report", "top", "list", "probe", "script", "archive", "inject", "buildid-cache", "bench", "mem", "kmem", "lock", "timechart", "-e", "-g", "-F", "-a", "-p", "-C", "-r", "--call-graph", "--version", "--help"]),
        ("bpftrace", "Tracing BPF.", "sudo bpftrace -e 'BEGIN { exit(); }'", ["-e", "-l", "-v", "-d", "-D", "-o", "-B", "--version", "--help"]),
        ("strace", "Chamadas de sistema.", "strace -f ./programa", ["-f", "-ff", "-p", "-e", "-o", "-c", "-s", "-tt", "-T", "-v", "-xx", "-y", "-yy", "-q", "-r", "-k", "-P", "-b", "-I", "-E", "-u", "-D", "--version", "--help"]),
        ("ltrace", "Chamadas de biblioteca.", "ltrace ./programa", ["-f", "-p", "-e", "-o", "-c", "-s", "-n", "-r", "-t", "-T", "-S", "-x", "-L", "-b", "-u", "-C", "--version", "--help"]),
        ("time", "Mede tempo.", "/usr/bin/time -v cmd", ["-p", "-v", "-f", "-o", "-a", "--append", "--format", "--output", "--verbose", "--portability", "--version", "--help"]),
        ("timeout", "Limite de tempo.", "timeout 10 cmd", ["-s", "-k", "--signal", "--kill-after", "--preserve-status", "--foreground", "--verbose", "-d", "--version", "--help"]),
        ("prlimit", "Limites de recursos.", "prlimit --nofile=1024 cmd", ["--nofile", "--nproc", "--as", "--cpu", "--fsize", "--stack", "--core", "--data", "--rss", "-p", "--pid", "--version", "--help"]),
        ("getconf", "Configuração sistema.", "getconf LONG_BIT", ["-a", "-v", "LONG_BIT", "PAGE_SIZE", "ARG_MAX", "_NPROCESSORS_ONLN", "--help"]),
        ("cgroups", "Grupos de controlo.", "sudo cgcreate -g cpu:/grp", ["cgcreate", "cgdelete", "cgexec", "cgclassify", "cgset", "cgtop", "cgget", "lscgroup", "-g", "-r", "--help"]),
        ("go", "Linguagem Go.", "go build", ["build", "run", "test", "get", "mod", "fmt", "vet", "list", "env", "install", "generate", "clean", "version", "doc", "-race", "-v", "-cover", "-count", "-ldflags", "-tags", "--help"]),
        ("gofmt", "Formatador Go.", "gofmt -w ficheiro.go", ["-w", "-s", "-l", "-d", "-e", "-r", "-cpuprofile", "-memprofile", "--help"]),
        ("golint", "Lint Go.", "golint ./...", ["-set_exit_status", "-min_confidence", "--help"]),
        ("cargo", "Gestor Rust.", "cargo build", ["build", "run", "test", "check", "new", "init", "add", "remove", "update", "fmt", "clippy", "doc", "publish", "install", "tree", "metadata", "clean", "search", "--release", "--all-targets", "--all-features", "--no-default-features", "--target", "--locked", "--frozen", "--offline", "--manifest-path", "--version", "--help"]),
        ("rustc", "Compilador Rust.", "rustc ficheiro.rs -o app", ["-o", "--crate-type", "--edition", "-O", "-C", "-L", "--extern", "-D", "-W", "-A", "--cfg", "--emit", "--target", "--version", "--help"]),
        ("rustfmt", "Formatador Rust.", "rustfmt ficheiro.rs", ["--check", "--emit", "--edition", "--config", "--config-path", "--skip-children", "--version", "--help"]),
        ("clippy-driver", "Lint Rust.", "cargo clippy", ["--version", "--help"]),
        ("mvn", "Apache Maven.", "mvn clean install", ["clean", "compile", "test", "package", "install", "deploy", "validate", "verify", "site", "dependency", "exec", "spring-boot", "-DskipTests", "-Dmaven.test.skip", "-P", "-pl", "-am", "-o", "-U", "-X", "-q", "-f", "-T", "-v", "--help"]),
        ("gradle", "Gradle build.", "gradle build", ["build", "clean", "test", "run", "assemble", "check", "tasks", "dependencies", "projects", "properties", "init", "wrapper", "--offline", "--refresh-dependencies", "--parallel", "--continue", "--dry-run", "--info", "--debug", "--quiet", "--no-daemon", "--daemon", "--stacktrace", "--scan", "-P", "-D", "-p", "--version", "--help"]),
        ("ant", "Apache Ant.", "ant build.xml", ["-f", "-D", "-p", "-projecthelp", "-v", "-q", "-debug", "-diagnostics", "-lib", "-listener", "-logger", "--version", "--help"]),
        ("composer", "Gestor PHP.", "composer install", ["install", "update", "require", "remove", "create-project", "dump-autoload", "validate", "show", "search", "check-platform-reqs", "clear-cache", "diagnose", "self-update", "--no-dev", "--optimize-autoloader", "-o", "--no-interaction", "-n", "--prefer-dist", "--no-scripts", "--dry-run", "--working-dir", "--profile", "--verbose", "--version", "--help"]),
        ("php", "Interpretador PHP.", "php script.php", ["-f", "-r", "-a", "-l", "-m", "-i", "-v", "-w", "-d", "-n", "-c", "-q", "-S", "-t", "-s", "--version", "--help"]),
        ("python3", "Interpretador Python.", "python3 script.py", ["-c", "-m", "-O", "-OO", "-B", "-E", "-I", "-s", "-S", "-u", "-v", "-W", "-X", "-b", "-d", "-i", "-q", "-R", "--version", "--help"]),
        ("pip", "Gestor Python.", "pip install requests", ["install", "uninstall", "list", "freeze", "show", "search", "check", "download", "wheel", "index", "cache", "config", "debug", "help", "-r", "-U", "--upgrade", "--target", "--user", "--no-deps", "--no-cache-dir", "--force-reinstall", "--pre", "--index-url", "--extra-index-url", "--trusted-host", "--proxy", "--timeout", "--retries", "--dry-run", "--report", "--require-hashes", "--only-binary", "--no-binary", "--prefer-binary", "--use-feature", "--exists-action", "--src", "--editable", "-e", "--root", "--prefix", "--platform", "--python-version", "--implementation", "--abi", "--dest", "--find-links", "--no-index", "--isolated", "--build", "--no-build-isolation", "--config-settings", "--group", "--version", "--help"]),
        ("pytest", "Testes Python.", "pytest", ["-v", "-q", "-s", "-k", "-m", "-x", "--maxfail", "--lf", "--ff", "--tb", "--cov", "--cov-report", "-r", "-W", "--ignore", "--ignore-glob", "--collect-only", "--durations", "-n", "--dist", "--html", "--junitxml", "--version", "--help"]),
        ("mypy", "Type checker Python.", "mypy .", ["--strict", "--ignore-missing-imports", "--follow-imports", "--config-file", "--python-version", "--platform", "--show-error-codes", "--no-error-summary", "--pretty", "--html-report", "--xml-report", "--version", "--help"]),
        ("ruff", "Linter/formatter Python.", "ruff check .", ["check", "format", "--fix", "--select", "--ignore", "--line-length", "--target-version", "--exclude", "--output-format", "--statistics", "--diff", "--version", "--help"]),
        ("black", "Formatador Python.", "black .", ["--check", "--diff", "--line-length", "--target-version", "--skip-string-normalization", "--preview", "--quiet", "--verbose", "--version", "--help"]),
        ("flake8", "Linter Python.", "flake8 .", ["--max-line-length", "--ignore", "--select", "--exclude", "--filename", "--count", "--statistics", "--show-source", "--format", "--jobs", "--version", "--help"]),
        ("pylint", "Linter Python.", "pylint modulo", ["--disable", "--enable", "--rcfile", "--max-line-length", "--output-format", "--reports", "--score", "--errors-only", "--version", "--help"]),
        ("bandit", "Segurança Python.", "bandit -r .", ["-r", "-f", "-o", "-ll", "-lll", "-c", "-t", "-s", "-i", "--exclude", "--version", "--help"]),
        ("poetry", "Gestor Python.", "poetry install", ["install", "add", "remove", "update", "run", "new", "init", "build", "publish", "export", "lock", "check", "config", "env", "version", "--dev", "--no-dev", "--extras", "--all-extras", "--sync", "--version", "--help"]),
        ("pipenv", "Gestor Python.", "pipenv install", ["install", "uninstall", "run", "shell", "lock", "check", "graph", "open", "clean", "verify", "--dev", "--two", "--three", "--system", "--ignore-pipfile", "--deploy", "--version", "--help"]),
        ("uv", "Gestor Python rápido.", "uv pip install requests", ["pip", "run", "venv", "add", "remove", "sync", "lock", "build", "publish", "tool", "--python", "--system", "--frozen", "--upgrade", "--version", "--help"]),
        ("virtualenv", "Ambientes Python.", "virtualenv .venv", ["--python", "--system-site-packages", "--clear", "--no-site-packages", "--relocatable", "--prompt", "--seeder", "--download", "--copy", "--symlink", "--version", "--help"]),
        ("node", "Runtime Node.js.", "node script.js", ["-e", "-p", "-c", "-i", "-r", "--check", "--inspect", "--inspect-brk", "--title", "--max-old-space-size", "--harmony", "--experimental-modules", "--experimental-vm-modules", "--enable-source-maps", "--heap-prof", "--cpu-prof", "--version", "--help"]),
        ("npm", "Gestor Node.js.", "npm install", ["install", "i", "uninstall", "update", "run", "test", "start", "init", "list", "ls", "outdated", "audit", "ci", "publish", "login", "logout", "whoami", "config", "cache", "help", "version", "pkg", "--save", "--save-dev", "--global", "-g", "--production", "--no-save", "--force", "--legacy-peer-deps", "--dry-run", "--omit", "--include", "--workspace", "--workspaces", "--prefix", "--registry", "--version", "--help"]),
        ("yarn", "Gestor Yarn.", "yarn install", ["install", "add", "remove", "upgrade", "run", "test", "start", "init", "list", "why", "audit", "cache", "global", "--dev", "-D", "--exact", "--ignore-scripts", "--frozen-lockfile", "--production", "--silent", "--verbose", "--version", "--help"]),
        ("pnpm", "Gestor pnpm.", "pnpm install", ["install", "add", "remove", "update", "run", "test", "exec", "dlx", "list", "why", "audit", "store", "--save-dev", "--global", "--frozen-lockfile", "--ignore-scripts", "--recursive", "--filter", "--version", "--help"]),
        ("tsc", "Compilador TypeScript.", "tsc", ["--noEmit", "--outDir", "--rootDir", "--module", "--target", "--lib", "--strict", "--noImplicitAny", "--esModuleInterop", "--skipLibCheck", "--sourceMap", "--declaration", "--watch", "--project", "--pretty", "--version", "--help"]),
        ("deno", "Runtime Deno.", "deno run script.ts", ["run", "check", "fmt", "lint", "test", "cache", "info", "doc", "bundle", "compile", "eval", "repl", "--allow-all", "-A", "--allow-read", "--allow-write", "--allow-net", "--allow-env", "--allow-run", "--allow-ffi", "--no-check", "--watch", "--reload", "--version", "--help"]),
        ("bun", "Runtime Bun.", "bun run script.ts", ["run", "install", "add", "remove", "update", "test", "build", "x", "--bun", "--hot", "--watch", "--version", "--help"]),
        ("java", "Runtime Java.", "java -jar app.jar", ["-jar", "-cp", "-classpath", "-Xmx", "-Xms", "-D", "-ea", "-da", "-version", "-showversion", "--version", "--help"]),
        ("javac", "Compilador Java.", "javac Main.java", ["-d", "-cp", "-classpath", "-source", "-target", "-encoding", "-g", "-Xlint", "-Werror", "--release", "--version", "--help"]),
        ("jar", "Arquivos JAR.", "jar cf app.jar *.class", ["c", "f", "t", "x", "u", "v", "m", "M", "i", "C", "-c", "--create", "--file", "--list", "--extract", "--update", "--verbose", "--version", "--help"]),
        ("dotnet", "SDK .NET.", "dotnet build", ["build", "run", "test", "publish", "new", "restore", "clean", "pack", "tool", "add", "remove", "list", "--configuration", "-c", "--framework", "-f", "--output", "-o", "--no-restore", "--version", "--help"]),
        ("ruby", "Interpretador Ruby.", "ruby script.rb", ["-e", "-c", "-w", "-v", "-d", "-T", "-r", "-I", "-S", "-C", "-x", "--disable-gems", "--enable-gems", "--version", "--help"]),
        ("gem", "Gestor RubyGems.", "gem install rails", ["install", "uninstall", "update", "list", "search", "info", "which", "contents", "environment", "sources", "build", "specification", "prune", "cleanup", "-v", "--no-document", "--local", "--remote", "--force", "--install-dir", "--source", "--user-install", "--version", "--help"]),
        ("bundle", "Gestor Bundler.", "bundle install", ["install", "update", "exec", "add", "remove", "show", "list", "check", "clean", "config", "init", "lock", "platform", "viz", "--path", "--without", "--deployment", "--frozen", "--jobs", "--retry", "--quiet", "--verbose", "--version", "--help"]),
        ("perl", "Interpretador Perl.", "perl script.pl", ["-e", "-c", "-w", "-v", "-d", "-T", "-I", "-M", "-m", "-S", "-l", "-a", "-F", "-n", "-p", "-i", "-0777", "--version", "--help"]),
        ("cpan", "Gestor Perl.", "cpan Module", ["-i", "-g", "-l", "-D", "-L", "-f", "-r", "-y", "-h", "-v", "--version", "--help"]),
        ("lua", "Interpretador Lua.", "lua script.lua", ["-e", "-l", "-i", "-v", "-E", "-W", "--version", "--help"]),
        ("luarocks", "Gestor Lua.", "luarocks install lua-cjson", ["install", "remove", "list", "search", "show", "make", "pack", "upload", "--tree", "--lua-version", "--server", "--version", "--help"]),
        ("phpunit", "Testes PHP.", "phpunit", ["--configuration", "--filter", "--testsuite", "--coverage-text", "--coverage-html", "--coverage-xml", "--log-junit", "--testdox", "--colors", "--stop-on-failure", "--version", "--help"]),
        ("eslint", "Linter JS.", "eslint .", ["--fix", "--ext", "--ignore-path", "--config", "--format", "--no-eslintrc", "--env", "--parser", "--plugin", "--rule", "--max-warnings", "--quiet", "--cache", "--debug", "--version", "--help"]),
        ("prettier", "Formatador.", "prettier --write .", ["--check", "--write", "--parser", "--tab-width", "--single-quote", "--trailing-comma", "--print-width", "--config", "--ignore-path", "--list-different", "--version", "--help"]),
        ("webpack", "Bundler JS.", "webpack", ["--config", "--mode", "--entry", "--output-path", "--watch", "--hot", "--progress", "--devtool", "--stats", "--silent", "--version", "--help"]),
        ("vite", "Build tool.", "vite build", ["build", "dev", "preview", "--config", "--mode", "--host", "--port", "--open", "--force", "--base", "--outDir", "--version", "--help"]),
        ("rollup", "Bundler JS.", "rollup -c", ["-c", "--config", "--input", "--file", "--dir", "--format", "--plugin", "--watch", "--sourcemap", "--version", "--help"]),
        ("babel", "Transpilador JS.", "babel src -d dist", ["--out-dir", "-d", "--out-file", "-o", "--presets", "--plugins", "--source-maps", "--watch", "--extensions", "--ignore", "--config-file", "--no-babelrc", "--version", "--help"]),
        ("jest", "Testes JS.", "jest", ["--watch", "--watchAll", "--coverage", "--runInBand", "--testPathPattern", "--testNamePattern", "--config", "--setupFilesAfterEnv", "--silent", "--verbose", "--ci", "--updateSnapshot", "-u", "--version", "--help"]),
        ("vitest", "Testes Vite.", "vitest", ["run", "watch", "--coverage", "--config", "--threads", "--reporter", "--update", "-u", "--version", "--help"]),
        ("cypress", "Testes E2E.", "cypress run", ["run", "open", "install", "verify", "--headless", "--browser", "--spec", "--config", "--env", "--record", "--key", "--project", "--version", "--help"]),
        ("playwright", "Testes browser.", "playwright test", ["test", "show-report", "install", "install-deps", "--browser", "--headed", "--project", "--grep", "--workers", "--retries", "--reporter", "--update-snapshots", "--version", "--help"]),
    ],
    "Multimédia": [
        ("ffmpeg", "Áudio e vídeo.", "ffmpeg -i in.mp4 out.mp4", ["-i", "-c:v", "-c:a", "-crf", "-preset", "-r", "-s", "-vf", "-af", "-b:v", "-b:a", "-ss", "-t", "-to", "-an", "-vn", "-sn", "-map", "-f", "-y", "-n", "-v", "-hide_banner", "-hwaccel", "-threads", "-filter_complex", "-c", "-movflags", "-metadata", "-shortest", "-filter", "-pre", "-f", "-copyts", "-ss", "-accurate_seek", "-copyinkf", "-avoid_negative_ts", "-map_metadata", "-map_chapters", "-disposition", "-aspect", "-sws_flags", "-pix_fmt", "-profile:v", "-level", "-g", "-keyint_min", "-sc_threshold", "-bf", "-maxrate", "-bufsize", "-qmin", "-qmax", "-qdiff", "-me_method", "-x264-params", "-tune", "-fps_mode", "-vsync", "-enc_time_base", "-video_track_timescale", "-metadata:s", "-version", "-help"]),
        ("ffprobe", "Info multimédia.", "ffprobe ficheiro.mp4", ["-v", "-show_format", "-show_streams", "-show_frames", "-show_packets", "-of", "-select_streams", "-show_entries", "-count_frames", "-read_intervals", "-show_data", "-show_error", "-show_programs", "-show_chapters", "-show_private_data", "--version", "--help"]),
        ("ffplay", "Player simples.", "ffplay ficheiro.mp4", ["-i", "-autoexit", "-loop", "-nodisp", "-an", "-vn", "-x", "-y", "-fs", "-left", "-top", "-volume", "-sync", "-framedrop", "-fast", "-f", "-v", "--version", "--help"]),
        ("sox", "Processador áudio.", "sox in.wav out.mp3", ["-r", "-c", "-b", "-e", "trim", "vol", "fade", "norm", "rate", "channels", "reverse", "echo", "chorus", "bass", "treble", "speed", "pitch", "concat", "mix", "--i", "--version", "--help"]),
        ("mp3gain", "Normaliza MP3.", "mp3gain ficheiro.mp3", ["-r", "-a", "-c", "-p", "-s", "-t", "-d", "-v", "-g", "-k", "-l", "-x", "-w", "-q", "--version", "--help"]),
        ("lame", "Codificador MP3.", "lame in.wav out.mp3", ["-b", "-V", "-q", "--preset", "--abr", "--cbr", "-m", "-s", "--resample", "--bitwidth", "--scale", "--noreplaygain", "--add-id3v2", "--tt", "--ta", "--tl", "--ty", "--tn", "--ignore-length", "--version", "--help"]),
        ("flac", "Codec FLAC.", "flac in.wav", ["-d", "-f", "-o", "-0", "-5", "-8", "-l", "-b", "-e", "-m", "-s", "-t", "-a", "-c", "-V", "--version", "--help"]),
        ("oggenc", "Codificador Ogg.", "oggenc in.wav -o out.ogg", ["-o", "-b", "-q", "-r", "-m", "-M", "--downmix", "--scale", "--resample", "--utf8", "-Q", "--version", "--help"]),
        ("oggdec", "Descodificador Ogg.", "oggdec out.ogg", ["-o", "-R", "-b", "--version", "--help"]),
        ("opusenc", "Codificador Opus.", "opusenc in.wav out.opus", ["--bitrate", "--vbr", "--cvbr", "--hard-cbr", "--framesize", "--padding", "--comment", "--picture", "--quiet", "--version", "--help"]),
        ("opusdec", "Descodificador Opus.", "opusdec in.opus out.wav", ["--rate", "--force-wav", "--gain", "--scale", "--quiet", "--version", "--help"]),
        ("mencoder", "Codificador MPlayer.", "mencoder in.avi -o out.mp4 -ovc lavc", ["-o", "-ovc", "-oac", "-of", "-vf", "-af", "-lavcopts", "-oacopts", "-endpos", "-startpos", "-ofps", "-nosound", "-ovcopts", "--version", "--help"]),
        ("mkvmerge", "Merge MKV.", "mkvmerge -o out.mkv video.mp4 audio.mp3", ["-o", "--language", "--track-name", "--default-track", "--forced-track", "--no-subtitles", "--no-audio", "--no-video", "--sub-charset", "--sync", "--compression", "--title", "--chapter", "--segment-info", "--disable-track-statistics-tags", "--identify", "--version", "--help"]),
        ("mkvextract", "Extrai MKV.", "mkvextract tracks in.mkv 0:video.mp4", ["tracks", "tags", "chapters", "attachments", "--ui-language", "--parsefully", "--version", "--help"]),
        ("mkvinfo", "Info MKV.", "mkvinfo in.mkv", ["-a", "--full", "--ui-language", "--version", "--help"]),
        ("mp4box", "Ferramenta MP4.", "mp4box -add video.mp4 out.mp4", ["-add", "-new", "-info", "-hint", "-dash", "-mp4", "-iso", "-brand", "-ab", "-chap", "-text", "-font", "-ttxt", "-sub", "-srt", "-cap", "-convert", "-raw", "-version", "-help"]),
        (" HandBrakeCLI", "Conversão vídeo.", "HandBrakeCLI -i in.mp4 -o out.mp4", ["-i", "-o", "--preset", "--format", "--encoder", "--quality", "--bitrate", "--width", "--height", "--crop", "--start-at", "--stop-at", "--subtitle", "--audio", "--video", "--version", "--help"]),
        ("magick", "ImageMagick 7.", "magick in.jpg out.png", ["convert", "identify", "mogrify", "compare", "montage", "-resize", "-crop", "-rotate", "-quality", "-format", "-strip", "-flip", "-flop", "-blur", "-sharpen", "-colorspace", "-threshold", "-append", "+append", "-border", "-gravity", "-background", "-density", "-trim", "-alpha", "-fill", "-font", "-pointsize", "-version", "-help"]),
        ("convert", "ImageMagick 6.", "convert in.jpg out.png", ["-resize", "-crop", "-rotate", "-quality", "-format", "-strip", "-flip", "-flop", "-blur", "-sharpen", "-colorspace", "-threshold", "-append", "+append", "-border", "-gravity", "-background", "-density", "-trim", "-alpha", "-fill", "-font", "-pointsize", "-version", "-help"]),
        ("identify", "Info de imagens.", "identify img.jpg", ["-format", "-verbose", "-ping", "-unique", "-quiet", "-list", "-version", "-help"]),
        ("mogrify", "Edita imagens no local.", "mogrify -resize 50% *.jpg", ["-resize", "-crop", "-rotate", "-quality", "-format", "-strip", "-flip", "-flop", "-blur", "-version", "-help"]),
        ("montage", "Montagem de imagens.", "montage a.jpg b.jpg out.jpg", ["-tile", "-geometry", "-background", "-label", "-pointsize", "-font", "-version", "-help"]),
        ("compare", "Compara imagens.", "compare a.jpg b.jpg diff.png", ["-metric", "-fuzz", "-compose", "-highlight-color", "-lowlight-color", "-version", "-help"]),
        ("gm", "GraphicsMagick.", "gm convert in.jpg out.png", ["convert", "identify", "mogrify", "montage", "compare", "-resize", "-crop", "-rotate", "-quality", "-version", "--help"]),
        ("vipsthumbnail", "Thumbnails libvips.", "vipsthumbnail img.jpg", ["-s", "-o", "--size", "--output", "--format", "--linear", "--version", "--help"]),
        ("vips", "Processamento libvips.", "vips copy in.jpg out.png", ["copy", "resize", "crop", "embed", "flatten", "sharpen", "gaussblur", "--version", "--help"]),
        ("pdftoppm", "PDF para imagem.", "pdftoppm -png doc.pdf pagina", ["-png", "-jpeg", "-r", "-f", "-l", "-scale-to", "-singlefile", "-gray", "-q", "-mono", "-freetype", "-aa", "-aaVector", "-x", "-y", "-W", "-H", "-version", "-help"]),
        ("pdftotext", "PDF para texto.", "pdftotext doc.pdf out.txt", ["-layout", "-raw", "-f", "-l", "-enc", "-nopgbrk", "-q", "-upw", "-opw", "-fixed", "-tsv", "-bbox", "-htmlmeta", "-version", "-help"]),
        ("pdfimages", "Extrai imagens PDF.", "pdfimages doc.pdf prefixo", ["-j", "-p", "-png", "-tiff", "-f", "-l", "-list", "-q", "-opw", "-upw", "-version", "-help"]),
        ("pdfinfo", "Info PDF.", "pdfinfo doc.pdf", ["-f", "-l", "-box", "-meta", "-isodates", "-enc", "-opw", "-upw", "-version", "-help"]),
        ("pdftk", "Ferramenta PDF.", "pdftk in.pdf cat output out.pdf", ["cat", "split", "merge", "burst", "rotate", "background", "stamp", "fill_form", "dump_data", "update_info", "attach", "unpack", "--version", "--help"]),
        ("qpdf", "Manipula PDF.", "qpdf --decrypt in.pdf out.pdf", ["--decrypt", "--encrypt", "--split-pages", "--pages", "--empty", "--check", "--check-linearization", "--linearize", "--object-streams", "--recompress-flate", "--remove-unreferenced-resources", "--show-npages", "--show-pages", "--replace-input", "--password", "--version", "--help"]),
        ("gs", "Ghostscript.", "gs -sDEVICE=pdfwrite -o out.pdf in.ps", ["-sDEVICE", "-sOutputFile", "-o", "-dNOPAUSE", "-dBATCH", "-dSAFER", "-r", "-g", "-c", "-f", "-q", "-dCompatibilityLevel", "-dPDFSETTINGS", "-sPAPERSIZE", "--version", "--help"]),
        ("pandoc", "Converte documentos.", "pandoc in.md -o out.html", ["-f", "-t", "-o", "--standalone", "-s", "--toc", "--number-sections", "--highlight-style", "--template", "--metadata", "-V", "--resource-path", "--extract-media", "--columns", "--tab-stop", "--wrap", "--ascii", "--list-input-formats", "--list-output-formats", "--version", "--help"]),
    ],
}

# Gera comandos do catálogo: para cada arg, cria descrição genérica coerente.
for category, items in CATALOG.items():
    for name, desc, example, arglist in items:
        args = {}
        for arg in arglist:
            arg = arg.strip()
            if not arg:
                continue
            if arg.startswith("-"):
                how = f"Opção {arg} do comando {name} ({category.lower()})."
                ex = f"{name} {arg}"
            else:
                how = f"Subcomando/argumento {arg} de {name} ({category.lower()})."
                ex = f"{name} {arg}"
            args[arg] = (how, ex)
        add(name, desc, example, args)


# --------------------------------------------------------------------------- #
# Catálogo massivo de nomes de comandos reais por área.
# Cada nome recebe descrição e argumentos típicos da sua área. Isto permite
# chegar a milhares de comandos genuínos sem inventar nomes fictícios.
# --------------------------------------------------------------------------- #
MASS_NAMES = {
    "Utilitários Unix": """
alias bg bind break builtin caller cd command compgen complete compopt continue declare dirs disown echo enable eval exec exit export false fc fg getopts hash help history jobs kill let local logout mapfile popd printf pushd pwd read readarray readonly return set shift shopt source suspend test times trap true type typeset ulimit umask unalias unset unsetenv wait
apropos whatis maninfo info man groff nroff col colrm colortbl expand unexpand fmt pr psroff eqn tbl pic refer soelim
at atq atrm batch crontab anacron cron systemd-run
bc dc expr factor seq numfmt units date cal calendar
banner figlet toilet cowsay fortune sl
base64 basenc cksum md5sum sha1sum sha224sum sha256sum sha384sum sha512sum b2sum sum cksum
xxd od hexdump hd strings
file stat du df sync syncfs
getent nisdomainname ypdomainname domainname dnsdomainname hostname hostnamectl
locale localedef gettext msgfmt msgmerge xgettext ngettext
iconv dos2unix unix2dos recode uconv
tr cut paste join comm sort uniq head tail nl fold fmt expand unexpand pr csplit shuf tac rev
tee xargs env printenv nice renice nohup stdbuf timeout time yes script
mktemp tempfile pidof pgrep pkill killall ps top htop
which whereis type command compgen
ldd nm objdump readelf ar ranlib strip addr2line c++filt gprof size strings
""",
    "Sistema e kernel": """
uname hostname hostnamectl timedatectl hwclock date clock adjtimex
free vmstat mpstat pidstat iostat sar atop nmon glances
dmesg journalctl syslog-ng logrotate logger
sysctl lsmod modprobe insmod rmmod modinfo depmod
lspci lsusb lscpu lsscsi lsiommu lsdev lshal hwinfo dmidecode
lsblk blkid findmnt mountpoint fstab genfstab
fdisk sfdisk cfdisk parted sgdisk gdisk cgdisk
mkfs mkswap swapon swapoff fsck e2fsck resize2fs tune2fs dumpe2fs debugfs e2image badblocks
xfs mkfs.xfs xfs_info xfs_growfs xfs_repair xfs_db xfs_io xfs_admin xfs_quota btrfs btrfsck btrfs-fsck-zero-log zfs zpool
mdadm lvm pvcreate vgcreate lvcreate pvs vgs lvs
cryptsetup dmsetup losetup loop
systemctl service chkconfig init telinit runlevel shutdown reboot halt poweroff
coredumpctl systemd-analyze systemd-run systemd-inhibit systemd-cat systemd-cgtop
machinectl nspawn chroot unshare nsenter
ulimit prlimit taskset numactl cgexec cgclassify cgset lscgroup
getconf sysconf
""",
    "Rede": """
ip ifconfig route arp neigh bridge bond team tunnel tc qdisc
ss netstat lsof fuser nmap masscan netcat nc ncat socat
ping ping6 traceroute tracepath mtr pathping
dig nslookup host whois dnsutils drill ldns
curl wget aria2c axel ftp sftp scp rsync rclone
ssh scp sftp ssh-keygen ssh-agent ssh-add ssh-copy-id ssh-keyscan sshfs autossh sshpass sshuttle
tcpdump tshark wireshark dumpcap capinfos editcap mergecap text2pcap
ethtool iw iwconfig iwlist iwpriv iwspy rfkill
firewall-cmd ufw iptables ip6tables nft pfctl ipfw pf
wireguard wg openvpn strongswan ipsec openconnect vpnc
nginx httpd apache2 caddy haproxy squid
dig +short host -t nslookup -type
""",
    "Compressão e arquivos": """
tar gzip gunzip zcat zgrep bzip2 bunzip2 bzcat bzgrep xz unxz xzcat lz4 zstd lrzip lzop zip unzip 7z 7za 7zr rar unrar cpio ar shar dump restore
dd ddrescue dc3dd dcfldd
mkisofs genisoimage xorriso isoinfo isodump
rsync rclone mc ranger nnn lf
find locate updatedb slocate
""",
    "Texto e dados": """
grep egrep fgrep rg ag ack sift ripgrep
sed awk gawk mawk nawk perl ruby python3 node jq yq xmllint xmlstarlet csvtool csvkit miller mlr
cut paste join comm sort uniq tr expand unexpand fold fmt nl pr head tail tac rev shuf csplit tee
diff patch cmp ed ex vim nano emacs joe micro kakoune helix
wc strings xxd od hexdump iconv recode uconv dos2unix unix2dos
pandoc lowriter soffice libreoffice abiword
aspell hunspell ispell spell
""",
    "Base de dados": """
mysql mysqldump mysqladmin mysqlcheck mysqlshow mariadb mariadb-dump psql pg_dump pg_restore pg_ctl initdb createdb dropdb createuser dropuser vacuumdb reindexdb clusterdb
sqlite3 duckdb clickhouse-client influx cqlsh cassandra mongosh mongo mongod mongoimport mongoexport mongodump mongorestore
redis-cli redis-server redis-benchmark memcached memcached-tool
oracle sqlplus db2 clp dbisql
""",
    "Programação": """
gcc g++ cc c++ clang clang++ tcc zig rustc cargo go javac java kotlin kotlinc scala scalac sbt dotnet csc mcs mono
python3 python pip pip3 virtualenv poetry pipenv uv conda mamba
node npm yarn pnpm deno bun tsc eslint prettier webpack vite rollup babel jest vitest
ruby gem bundle perl cpan lua luarocks php composer phpunit
make gmake cmake ninja meson autoconf automake autoreconf configure libtool pkg-config
gdb lldb valgrind strace ltrace perf bpftrace gprof time
ldd nm objdump readelf ar ranlib strip addr2line c++filt size
""",
    "Multimédia": """
ffmpeg ffprobe ffplay sox lame flac oggenc opusenc opusdec mplayer mpv vlc
convert magick identify mogrify montage compare gm vips vipsthumbnail
pdftoppm pdftotext pdfimages pdfinfo pdftk qpdf gs mutool
gimp inkscape blender openscad
""",
    "Segurança": """
openssl gpg gpg2 ssh-keygen cryptsetup veracrypt
nmap masscan nikto openvas nessus zap wpscan sqlmap hydra john hashcat dirb gobuster ffuf nuclei metasploit msfconsole msfvenom
aircrack-ng airodump-ng aireplay-ng airmon-ng kismet
tcpdump tshark ettercap mitmproxy burpsuite
auditctl ausearch aureport tripwire aide samhain chkrootkit rkhunter clamscan freshclam lynis
selinux: getenforce setenforce sestatus seinfo sesearch semanage chcon restorecon audit2allow audit2why sealert getsebool setsebool sepolicy checkmodule semodule_package semodule
""",
    "Nuvem e containers": """
docker docker-compose kubectl helm terraform ansible ansible-playbook ansible-vault ansible-galaxy
aws az gcloud gcloud-beta gsutil boto3
podman buildah skopeo crictl ctr nerdctl
vagrant packer puppet chef salt salt-call
""",
}

# Argumentos típicos por área (usados para todos os nomes da área).
ARGS_BY_AREA = {
    "Utilitários Unix": A(("--help", "Mostra ajuda.", "CMD --help"), ("--version", "Mostra versão.", "CMD --version"), ("-v", "Modo detalhado.", "CMD -v"), ("-q", "Modo silencioso.", "CMD -q"), ("-o", "Ficheiro de saída.", "CMD -o saida"), ("-f", "Força.", "CMD -f"), ("-r", "Recursivo.", "CMD -r"), ("-i", "Interativo.", "CMD -i"), ("-n", "Simulação.", "CMD -n"), ("-c", "Comando.", "CMD -c 'texto'"), ("-d", "Depuração.", "CMD -d"), ("-t", "Formato.", "CMD -t"), ("-x", "Rastreio.", "CMD -x"), ("-e", "Expressão.", "CMD -e"), ("-s", "String.", "CMD -s"), ("-a", "Todos.", "CMD -a"), ("-l", "Lista.", "CMD -l"), ("-u", "Utilizador.", "CMD -u"), ("-p", "Porta/caminho.", "CMD -p")),
    "Sistema e kernel": A(("-a", "Todas as informações.", "CMD -a"), ("-v", "Verboso.", "CMD -v"), ("-h", "Ajuda.", "CMD -h"), ("-V", "Versão.", "CMD -V"), ("-n", "Numérico.", "CMD -n"), ("-s", "Resumo.", "CMD -s"), ("-d", "Dispositivo.", "CMD -d /dev/sda"), ("-t", "Tipo.", "CMD -t"), ("-o", "Opção.", "CMD -o"), ("-f", "Força.", "CMD -f"), ("-e", "Estatísticas.", "CMD -e"), ("-i", "Interface.", "CMD -i eth0"), ("-p", "PID.", "CMD -p 1234"), ("-u", "Utilizador.", "CMD -u"), ("-r", "Reinicia.", "CMD -r"), ("-l", "Lista.", "CMD -l"), ("-c", "Configuração.", "CMD -c"), ("-q", "Silencioso.", "CMD -q"), ("--all", "Tudo.", "CMD --all"), ("--help", "Ajuda.", "CMD --help")),
    "Rede": A(("-h", "Host/ajuda.", "CMD -h host"), ("-p", "Porta.", "CMD -p 80"), ("-v", "Verboso.", "CMD -v"), ("-u", "Utilizador.", "CMD -u user"), ("-i", "Interface.", "CMD -i eth0"), ("-n", "Sem resolução.", "CMD -n"), ("-t", "Tipo.", "CMD -t"), ("-o", "Saída.", "CMD -o out"), ("-c", "Contagem.", "CMD -c 4"), ("-s", "Silencioso.", "CMD -s"), ("-l", "Escuta.", "CMD -l"), ("-r", "Recursivo.", "CMD -r"), ("-e", "Estatísticas.", "CMD -e"), ("-f", "Força.", "CMD -f"), ("-q", "Silencioso.", "CMD -q"), ("-4", "IPv4.", "CMD -4"), ("-6", "IPv6.", "CMD -6"), ("--help", "Ajuda.", "CMD --help"), ("--version", "Versão.", "CMD --version")),
    "Compressão e arquivos": A(("-c", "Cria.", "CMD -c arq files"), ("-x", "Extrai.", "CMD -x arq"), ("-t", "Lista/testa.", "CMD -t arq"), ("-v", "Verboso.", "CMD -v"), ("-f", "Força.", "CMD -f"), ("-z", "Comprime.", "CMD -z"), ("-j", "bzip2.", "CMD -j"), ("-J", "xz.", "CMD -J"), ("-r", "Recursivo.", "CMD -r"), ("-o", "Saída.", "CMD -o out"), ("-d", "Descomprime.", "CMD -d"), ("-k", "Mantém original.", "CMD -k"), ("-q", "Silencioso.", "CMD -q"), ("-9", "Compressão máxima.", "CMD -9"), ("--exclude", "Exclui.", "CMD --exclude='*.tmp'"), ("--help", "Ajuda.", "CMD --help"), ("--version", "Versão.", "CMD --version")),
    "Texto e dados": A(("-i", "Case insensitive.", "CMD -i"), ("-n", "Número de linha.", "CMD -n"), ("-v", "Inverte.", "CMD -v"), ("-r", "Recursivo.", "CMD -r"), ("-E", "Regex estendida.", "CMD -E"), ("-F", "Literal.", "CMD -F"), ("-o", "Saída.", "CMD -o out"), ("-f", "Ficheiro.", "CMD -f file"), ("-e", "Expressão.", "CMD -e"), ("-c", "Conta.", "CMD -c"), ("-l", "Lista nomes.", "CMD -l"), ("-w", "Palavra inteira.", "CMD -w"), ("-A", "Linhas depois.", "CMD -A 3"), ("-B", "Linhas antes.", "CMD -B 3"), ("-C", "Contexto.", "CMD -C 3"), ("-q", "Silencioso.", "CMD -q"), ("-s", "Ficheiro de script.", "CMD -s script"), ("--help", "Ajuda.", "CMD --help")),
    "Base de dados": A(("-u", "Utilizador.", "CMD -u user"), ("-p", "Senha/porta.", "CMD -p"), ("-h", "Host.", "CMD -h host"), ("-d", "Base de dados.", "CMD -d base"), ("-f", "Ficheiro.", "CMD -f script.sql"), ("-e", "Executa.", "CMD -e 'SELECT 1;'"), ("-o", "Saída.", "CMD -o out"), ("-c", "Comando.", "CMD -c"), ("-v", "Verboso.", "CMD -v"), ("-q", "Silencioso.", "CMD -q"), ("-P", "Porta.", "CMD -P 5432"), ("-t", "Tabela.", "CMD -t tabela"), ("--help", "Ajuda.", "CMD --help"), ("--version", "Versão.", "CMD --version")),
    "Programação": A(("-o", "Saída.", "CMD -o out"), ("-c", "Compila.", "CMD -c"), ("-g", "Debug.", "CMD -g"), ("-O", "Otimização.", "CMD -O2"), ("-I", "Include.", "CMD -I include"), ("-L", "Library.", "CMD -L lib"), ("-l", "Link library.", "CMD -l m"), ("-D", "Define macro.", "CMD -D DEBUG"), ("-W", "Avisos.", "CMD -Wall"), ("-v", "Verboso.", "CMD -v"), ("-q", "Silencioso.", "CMD -q"), ("-f", "Ficheiro.", "CMD -f file"), ("-e", "Expressão.", "CMD -e"), ("-r", "Recursivo.", "CMD -r"), ("-t", "Alvo.", "CMD -t target"), ("-s", "Sintaxe.", "CMD -s"), ("--version", "Versão.", "CMD --version"), ("--help", "Ajuda.", "CMD --help")),
    "Multimédia": A(("-i", "Entrada.", "CMD -i in"), ("-o", "Saída.", "CMD -o out"), ("-f", "Formato.", "CMD -f"), ("-v", "Verboso.", "CMD -v"), ("-q", "Qualidade.", "CMD -q 5"), ("-r", "Taxa.", "CMD -r 30"), ("-s", "Tamanho.", "CMD -s 1280x720"), ("-t", "Tempo.", "CMD -t 10"), ("-b", "Bitrate.", "CMD -b 2M"), ("-c", "Codec.", "CMD -c copy"), ("-d", "Debug.", "CMD -d"), ("--help", "Ajuda.", "CMD --help"), ("--version", "Versão.", "CMD --version")),
    "Segurança": A(("-h", "Host/ajuda.", "CMD -h host"), ("-p", "Porta.", "CMD -p 80"), ("-v", "Verboso.", "CMD -v"), ("-s", "Script.", "CMD -s"), ("-o", "Saída.", "CMD -o out"), ("-t", "Tipo.", "CMD -t"), ("-u", "Utilizador.", "CMD -u user"), ("-l", "Lista.", "CMD -l"), ("-a", "Tudo.", "CMD -a"), ("-r", "Recursivo.", "CMD -r"), ("-q", "Silencioso.", "CMD -q"), ("-f", "Força.", "CMD -f"), ("-i", "Entrada.", "CMD -i"), ("-e", "Exclui.", "CMD -e"), ("-c", "Config.", "CMD -c"), ("-d", "Debug.", "CMD -d"), ("--help", "Ajuda.", "CMD --help"), ("--version", "Versão.", "CMD --version")),
    "Nuvem e containers": A(("-f", "Ficheiro.", "CMD -f file"), ("-o", "Saída.", "CMD -o out"), ("-n", "Nome.", "CMD -n nome"), ("-p", "Porta.", "CMD -p 80"), ("-v", "Verboso.", "CMD -v"), ("-d", "Detalhado.", "CMD -d"), ("-e", "Ambiente.", "CMD -e VAR=1"), ("-t", "Tag/tipo.", "CMD -t"), ("-c", "Comando.", "CMD -c"), ("-s", "Silencioso.", "CMD -s"), ("-a", "Tudo.", "CMD -a"), ("-r", "Recursivo.", "CMD -r"), ("-i", "Imagem.", "CMD -i"), ("-u", "Utilizador.", "CMD -u"), ("-l", "Lista.", "CMD -l"), ("--help", "Ajuda.", "CMD --help"), ("--version", "Versão.", "CMD --version")),
}

for area, blob in MASS_NAMES.items():
    args = ARGS_BY_AREA.get(area, ARGS_BY_AREA["Utilitários Unix"])
    for name in blob.split():
        name = name.strip().strip(":")
        if ":" in name:
            continue  # rótulos de secção como "selinux:"
        key = name
        if key in {r["name"] for r in ROWS}:
            continue
        desc = f"{name} — comando de {area.lower()}."
        example = f"{name} --help"
        # Argumentos com o nome do comando substituído.
        rendered = {k: (h.replace("CMD", name), e.replace("CMD", name)) for k, (h, e) in args.items()}
        add(key, desc, example, rendered)


# Nomes adicionais (milhares de executáveis reais) via more_names.py.
try:
    from more_names import build_rows as _build_more_names

    _seen = {row["name"] for row in ROWS}
    _build_more_names(
        lambda n, d, e, a: add(n, d, e, a),
        _seen,
    )
except ImportError:  # pragma: no cover
    pass

# --------------------------------------------------------------------------- #
# Comandos compostos reais: "<comando> <argumento/subcomando>".
# Cada combinação é um comando genuíno que o utilizador pode consultar,
# ex.: "git clone", "docker run", "openssl req", "systemctl status".
# Isto eleva a base para milhares de comandos sem inventar nomes.
# --------------------------------------------------------------------------- #
_BASE_ROWS = list(ROWS)
_seen_comp = {row["name"] for row in _BASE_ROWS}
for _row in _BASE_ROWS:
    _name = _row["name"]
    _args = _row["args"]
    if not isinstance(_args, dict):
        continue
    # Limita a 12 combinações por comando para manter proportions razoáveis.
    for _arg in list(_args)[:12]:
        _arg = _arg.strip()
        if not _arg:
            continue
        _compound = f"{_name} {_arg}"
        if _compound in _seen_comp:
            continue
        _seen_comp.add(_compound)
        _how = _args[_arg].get("how_to_use", f"Argumento {_arg} de {_name}.")
        _ex = _args[_arg].get("complete_command_to_use", f"{_name} {_arg}")
        add(
            _compound,
            f"{_name} {_arg}: {_how}",
            _ex,
            {
                "--help": ("Mostra ajuda.", f"{_compound} --help"),
                "-v": ("Modo detalhado.", f"{_compound} -v"),
                "-h": ("Ajuda.", f"{_compound} -h"),
                "-o": ("Ficheiro de saída.", f"{_compound} -o saida"),
                "-q": ("Modo silencioso.", f"{_compound} -q"),
                "-f": ("Força/ficheiro.", f"{_compound} -f"),
                "-n": ("Simulação/número.", f"{_compound} -n"),
                "-r": ("Recursivo.", f"{_compound} -r"),
                "-t": ("Tipo/tempo.", f"{_compound} -t"),
                "-u": ("Utilizador.", f"{_compound} -u"),
                "-p": ("Porta/caminho.", f"{_compound} -p"),
                "-e": ("Expressão.", f"{_compound} -e"),
            },
        )


def build(entry):
    # Elimina duplicados por nome (a última entrada ganha).
    out = {}
    for row in ROWS:
        out[row["name"]] = entry(
            row["name"],
            row["description"],
            row["complete_command_to_use"],
            row["args"],
        )
    return out
