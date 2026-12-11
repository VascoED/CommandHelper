"""Comandos Linux/Unix reais com argumentos e exemplos."""


def build(entry):
    d = {}
    add = lambda n, desc, ex, args: d.update({n: entry(n, desc, ex, args)})

    # Navegação e ficheiros
    add("ls", "Lista o conteúdo de diretórios.", "ls -lah", {
        "-l": ("Formato longo com permissões, dono e tamanho.", "ls -l"),
        "-a": ("Inclui ficheiros ocultos.", "ls -a"),
        "-h": ("Tamanhos legíveis com -l.", "ls -lh"),
        "-R": ("Lista recursivamente.", "ls -R"),
        "-t": ("Ordena por data.", "ls -lt"),
        "-S": ("Ordena por tamanho.", "ls -lS"),
        "-r": ("Inverte a ordem.", "ls -lr"),
        "-1": ("Um ficheiro por linha.", "ls -1"),
        "-m": ("Lista separada por vírgulas.", "ls -m"),
        "-d": ("Mostra o diretório em si.", "ls -d */"),
    })
    add("cd", "Muda o diretório de trabalho.", "cd /var/log", {
        "-": ("Volta ao diretório anterior.", "cd -"),
        "~": ("Vai para o diretório home.", "cd ~"),
        "..": ("Sobe um nível.", "cd .."),
    })
    add("pwd", "Mostra o diretório atual.", "pwd", {
        "-P": ("Mostra o caminho físico sem links simbólicos.", "pwd -P"),
        "-L": ("Mostra o caminho lógico.", "pwd -L"),
    })
    add("mkdir", "Cria diretórios.", "mkdir -p /tmp/a/b", {
        "-p": ("Cria diretórios intermédios.", "mkdir -p pai/filho"),
        "-m": ("Define permissões na criação.", "mkdir -m 755 pasta"),
        "-v": ("Mostra cada diretório criado.", "mkdir -v pasta"),
        "-Z": ("Define contexto SELinux.", "mkdir -Z pasta"),
    })
    add("rmdir", "Remove diretórios vazios.", "rmdir pasta", {
        "-p": ("Remove diretórios intermédios vazios.", "rmdir -p a/b/c"),
        "-v": ("Mostra cada diretório removido.", "rmdir -v pasta"),
    })
    add("rm", "Remove ficheiros e diretórios.", "rm -rf /tmp/lixo", {
        "-r": ("Remove recursivamente.", "rm -r pasta"),
        "-f": ("Força sem confirmação.", "rm -f ficheiro"),
        "-i": ("Pede confirmação.", "rm -i ficheiro"),
        "-v": ("Mostra o que é removido.", "rm -v ficheiro"),
        "--one-file-system": ("Não cruza pontos de montagem.", "rm -rf --one-file-system /tmp/x"),
    })
    add("cp", "Copia ficheiros e diretórios.", "cp -r origem destino", {
        "-r": ("Copia recursivamente.", "cp -r a b"),
        "-p": ("Preserva permissões e tempos.", "cp -p ficheiro /tmp"),
        "-v": ("Mostra o que é copiado.", "cp -v a b"),
        "-i": ("Pede confirmação ao sobrescrever.", "cp -i a b"),
        "-a": ("Modo arquivo (preserva tudo).", "cp -a /orig /dest"),
        "-u": ("Copia apenas se mais recente.", "cp -u a b"),
        "-l": ("Cria links em vez de copiar.", "cp -l a b"),
    })
    add("mv", "Move ou renomeia ficheiros.", "mv antigo novo", {
        "-i": ("Pede confirmação.", "mv -i a b"),
        "-v": ("Mostra o movimento.", "mv -v a b"),
        "-u": ("Move apenas se mais recente.", "mv -u a b"),
        "-n": ("Não sobrescreve existentes.", "mv -n a b"),
    })
    add("touch", "Cria ficheiros vazios ou atualiza timestamps.", "touch ficheiro.txt", {
        "-a": ("Altera apenas o tempo de acesso.", "touch -a ficheiro"),
        "-m": ("Altera apenas o tempo de modificação.", "touch -m ficheiro"),
        "-d": ("Define data/hora específica.", "touch -d '2024-01-01' ficheiro"),
        "-t": ("Define timestamp com formato [[CC]AA]MMDDhhmm.", "touch -t 202401011200 ficheiro"),
    })
    add("ln", "Cria links entre ficheiros.", "ln -s alvo link", {
        "-s": ("Cria link simbólico.", "ln -s /etc/passwd ~/passwd_link"),
        "-f": ("Remove ficheiro de destino existente.", "ln -sf alvo link"),
        "-v": ("Mostra cada link criado.", "ln -sv alvo link"),
    })
    add("stat", "Mostra informação detalhada de ficheiros.", "stat ficheiro.txt", {
        "-c": ("Formata a saída.", "stat -c '%n %s bytes' ficheiro"),
        "-f": ("Mostra informação do sistema de ficheiros.", "stat -f /tmp"),
        "-L": ("Segue links simbólicos.", "stat -L link"),
    })
    add("file", "Determina o tipo de um ficheiro.", "file ficheiro.bin", {
        "-b": ("Saída breve.", "file -b ficheiro"),
        "-i": ("Mostra tipo MIME.", "file -i ficheiro"),
        "-z": ("Analisa ficheiros comprimidos.", "file -z backup.gz"),
    })
    add("tree", "Mostra a árvore de diretórios.", "tree -L 2", {
        "-L": ("Limita a profundidade.", "tree -L 2"),
        "-a": ("Mostra ficheiros ocultos.", "tree -a"),
        "-d": ("Mostra apenas diretórios.", "tree -d"),
        "-h": ("Mostra tamanhos legíveis.", "tree -h"),
        "-I": ("Exclui padrão.", "tree -I '*.log'"),
    })

    # Visualização e texto
    add("cat", "Mostra o conteúdo de ficheiros.", "cat ficheiro.txt", {
        "-n": ("Numera todas as linhas.", "cat -n ficheiro"),
        "-b": ("Numera apenas linhas não vazias.", "cat -b ficheiro"),
        "-A": ("Mostra fim de linha e tabs.", "cat -A ficheiro"),
        "-s": ("Suprime linhas vazias repetidas.", "cat -s ficheiro"),
    })
    add("less", "Mostra ficheiro pagina para baixo.", "less log.txt", {
        "-N": ("Mostra números de linha.", "less -N log.txt"),
        "-S": ("Não quebra linhas longas.", "less -S log.txt"),
        "+F": ("Segue o fim do ficheiro como tail -f.", "less +F log.txt"),
    })
    add("head", "Mostra as primeiras linhas.", "head -n 20 log.txt", {
        "-n": ("Número de linhas.", "head -n 10 ficheiro"),
        "-c": ("Número de bytes.", "head -c 100 ficheiro"),
        "-q": ("Sem cabeçalho de nome.", "head -q a b"),
        "-v": ("Sempre com cabeçalho.", "head -v a b"),
    })
    add("tail", "Mostra as últimas linhas.", "tail -f log.txt", {
        "-n": ("Número de linhas.", "tail -n 50 ficheiro"),
        "-f": ("Segue alterações em tempo real.", "tail -f /var/log/syslog"),
        "-F": ("Segue mesmo após rotação.", "tail -F /var/log/syslog"),
        "-c": ("Número de bytes.", "tail -c 200 ficheiro"),
    })
    add("grep", "Procura padrões em texto.", "grep -rn 'erro' /var/log", {
        "-r": ("Pesquisa recursiva.", "grep -r erro /var/log"),
        "-i": ("Ignora maiúsculas/minúsculas.", "grep -i ERRO log.txt"),
        "-n": ("Mostra número da linha.", "grep -n erro log.txt"),
        "-v": ("Inverte a seleção.", "grep -v erro log.txt"),
        "-c": ("Conta linhas correspondentes.", "grep -c erro log.txt"),
        "-l": ("Lista só nomes de ficheiros.", "grep -l erro *.log"),
        "-E": ("Expressões regulares estendidas.", "grep -E 'erro|falha' log.txt"),
        "-w": ("Corresponde palavras inteiras.", "grep -w erro log.txt"),
        "-A": ("Mostra N linhas depois.", "grep -A 3 erro log.txt"),
        "-B": ("Mostra N linhas antes.", "grep -B 3 erro log.txt"),
        "--color": ("Coloriza resultados.", "grep --color=auto erro log.txt"),
    })
    add("sed", "Editor de fluxo para transformar texto.", "sed 's/foo/bar/g' ficheiro", {
        "s": ("Substitui texto.", "sed 's/foo/bar/g' ficheiro"),
        "-n": ("Suprime saída automática.", "sed -n '1,5p' ficheiro"),
        "-i": ("Edita o ficheiro no local.", "sed -i 's/foo/bar/g' ficheiro"),
        "p": ("Imprime linhas.", "sed -n '/erro/p' log.txt"),
        "d": ("Apaga linhas.", "sed '/^#/d' ficheiro"),
    })
    add("awk", "Processamento de texto por colunas.", "awk '{print $1}' ficheiro", {
        "-F": ("Define separador de campo.", "awk -F: '{print $1}' /etc/passwd"),
        "print": ("Imprime campos.", "awk '{print $1, $3}' ficheiro"),
        "NR": ("Número do registo atual.", "awk 'NR==5' ficheiro"),
    })
    add("cut", "Corta colunas de linhas.", "cut -d: -f1 /etc/passwd", {
        "-d": ("Define delimitador.", "cut -d: -f1 /etc/passwd"),
        "-f": ("Seleciona campos.", "cut -f1,3 ficheiro"),
        "-c": ("Seleciona caracteres por posição.", "cut -c1-10 ficheiro"),
    })
    add("sort", "Ordena linhas de texto.", "sort ficheiro.txt", {
        "-r": ("Ordem inversa.", "sort -r ficheiro"),
        "-n": ("Ordenação numérica.", "sort -n numeros.txt"),
        "-u": ("Remove duplicados.", "sort -u ficheiro"),
        "-k": ("Ordena por campo.", "sort -k2 ficheiro"),
        "-f": ("Ignora maiúsculas/minúsculas.", "sort -f ficheiro"),
    })
    add("uniq", "Filtra linhas repetidas adjacentes.", "sort f | uniq -c", {
        "-c": ("Conta ocorrências.", "sort f | uniq -c"),
        "-d": ("Mostra apenas duplicados.", "sort f | uniq -d"),
        "-u": ("Mostra apenas únicos.", "sort f | uniq -u"),
        "-i": ("Ignora maiúsculas/minúsculas.", "sort f | uniq -i"),
    })
    add("wc", "Conta linhas, palavras e bytes.", "wc -l ficheiro.txt", {
        "-l": ("Conta linhas.", "wc -l ficheiro"),
        "-w": ("Conta palavras.", "wc -w ficheiro"),
        "-c": ("Conta bytes.", "wc -c ficheiro"),
        "-m": ("Conta caracteres.", "wc -m ficheiro"),
        "-L": ("Mostra maior linha.", "wc -L ficheiro"),
    })
    add("tr", "Traduz ou elimina caracteres.", "tr 'a-z' 'A-Z' < ficheiro", {
        "-d": ("Elimina caracteres.", "tr -d '\\r' < ficheiro"),
        "-s": ("Comprime repetidos.", "tr -s ' ' < ficheiro"),
        "-c": ("Complementa o conjunto.", "tr -cd '[:print:]' < ficheiro"),
    })
    add("tee", "Lê da entrada e escreve na saída e em ficheiros.", "ls | tee saida.txt", {
        "-a": ("Acrescenta ao ficheiro.", "ls | tee -a saida.txt"),
        "-i": ("Ignora sinais de interrupção.", "ls | tee -i saida.txt"),
    })
    add("diff", "Compara ficheiros linha a linha.", "diff a.txt b.txt", {
        "-u": ("Formato unificado.", "diff -u a.txt b.txt"),
        "-r": ("Compara diretórios.", "diff -r dir1 dir2"),
        "-w": ("Ignora espaços em branco.", "diff -w a b"),
        "-q": ("Mostra apenas se diferem.", "diff -q a b"),
        "-y": ("Lado a lado.", "diff -y a b"),
    })
    add("paste", "Junta linhas de vários ficheiros.", "paste a.txt b.txt", {
        "-d": ("Define delimitador.", "paste -d: a b"),
        "-s": ("Junta em série.", "paste -s a b"),
    })
    add("join", "Junta linhas de dois ficheiros por campo comum.", "join -t: a b", {
        "-t": ("Define separador.", "join -t: a b"),
        "-1": ("Campo do primeiro ficheiro.", "join -1 1 -2 1 a b"),
        "-2": ("Campo do segundo ficheiro.", "join -1 2 -2 1 a b"),
    })
    add("comm", "Compara dois ficheiros ordenados.", "comm a.txt b.txt", {
        "-1": ("Suprime linhas únicas ao primeiro.", "comm -1 a b"),
        "-2": ("Suprime linhas únicas ao segundo.", "comm -2 a b"),
        "-3": ("Suprime linhas comuns.", "comm -3 a b"),
    })
    add("fold", "Quebra linhas com largura definida.", "fold -w 80 ficheiro", {
        "-w": ("Largura em colunas.", "fold -w 80 ficheiro"),
        "-s": ("Quebra no espaço mais próximo.", "fold -sw 80 ficheiro"),
    })
    add("expand", "Converte tabs em espaços.", "expand ficheiro.txt", {
        "-t": ("Define tamanho do tab.", "expand -t 4 ficheiro"),
        "-i": ("Converte apenas tabs iniciais.", "expand -i ficheiro"),
    })
    add("unexpand", "Converte espaços em tabs.", "unexpand ficheiro.txt", {
        "-a": ("Converte todos os espaços.", "unexpand -a ficheiro"),
        "-t": ("Define tamanho do tab.", "unexpand -t 4 ficheiro"),
    })
    add("nl", "Numera linhas de ficheiros.", "nl ficheiro.txt", {
        "-b": ("Controla que linhas numerar.", "nl -b a ficheiro"),
        "-w": ("Largura do número.", "nl -w 3 ficheiro"),
        "-s": ("Separador após número.", "nl -s ': ' ficheiro"),
    })
    add("fmt", "Reformata parágrafos de texto.", "fmt -w 80 ficheiro.txt", {
        "-w": ("Largura máxima.", "fmt -w 80 ficheiro"),
        "-s": ("Quebra apenas linhas longas.", "fmt -s ficheiro"),
        "-u": ("Espaçamento uniforme.", "fmt -u ficheiro"),
    })
    add("pr", "Formata ficheiros para impressão.", "pr ficheiro.txt", {
        "-h": ("Define cabeçalho.", "pr -h 'Relatorio' ficheiro"),
        "-n": ("Numera linhas.", "pr -n ficheiro"),
        "-t": ("Omite cabeçalho e rodapé.", "pr -t ficheiro"),
        "-w": ("Define largura.", "pr -w 100 ficheiro"),
    })
    add("od", "Mostra ficheiros em octal/hexadecimal.", "od -c ficheiro.bin", {
        "-c": ("Caracteres ASCII.", "od -c ficheiro"),
        "-x": ("Hexadecimal.", "od -x ficheiro"),
        "-d": ("Decimal.", "od -d ficheiro"),
        "-A": ("Define base dos offsets.", "od -Ax ficheiro"),
    })
    add("xxd", "Cria um hexdump de um ficheiro.", "xxd ficheiro.bin", {
        "-g": ("Bytes por grupo.", "xxd -g 1 ficheiro"),
        "-l": ("Limita bytes.", "xxd -l 256 ficheiro"),
        "-r": ("Converte hexdump de volta.", "xxd -r dump.txt ficheiro"),
        "-p": ("Formato contínuo.", "xxd -p ficheiro"),
    })
    add("base64", "Codifica/descodifica em base64.", "base64 ficheiro.txt", {
        "-d": ("Descodifica.", "base64 -d codificado.txt"),
        "-w": ("Quebra linhas com largura.", "base64 -w 0 ficheiro"),
        "-i": ("Ignora caracteres inválidos ao descodificar.", "base64 -di codificado.txt"),
    })
    add("strings", "Extrai strings imprimíveis de binários.", "strings binario", {
        "-n": ("Comprimento mínimo.", "strings -n 6 binario"),
        "-a": ("Analisa todo o ficheiro.", "strings -a binario"),
        "-t": ("Mostra offsets.", "strings -t x binario"),
    })
    add("iconv", "Converte codificação de caracteres.", "iconv -f ISO-8859-1 -t UTF-8 a.txt", {
        "-f": ("Codificação de origem.", "iconv -f WINDOWS-1252 -t UTF-8 a.txt"),
        "-t": ("Codificação de destino.", "iconv -f UTF-8 -t ASCII//TRANSLIT a.txt"),
        "-l": ("Lista codificações.", "iconv -l"),
    })
    add("rev", "Inverte as linhas de um ficheiro.", "rev ficheiro.txt", {})
    add("tac", "Mostra ficheiro de trás para diante.", "tac ficheiro.txt", {})
    add("shuf", "Embaralha linhas de texto.", "shuf ficheiro.txt", {
        "-n": ("Número de linhas de saída.", "shuf -n 5 ficheiro"),
        "-o": ("Ficheiro de saída.", "shuf -o saida.txt ficheiro"),
    })
    add("seq", "Gera sequências de números.", "seq 1 10", {
        "-s": ("Define separador.", "seq -s, 1 5"),
        "-f": ("Formato printf.", "seq -f 'linha %03g' 1 3"),
        "-w": ("Preenche com zeros.", "seq -w 1 100"),
    })
    add("yes", "Repete uma string indefinidamente.", "yes | head -n 5", {})
    add("echo", "Escreve texto na saída.", "echo 'Olá mundo'", {
        "-n": ("Não acrescenta nova linha.", "echo -n 'texto'"),
        "-e": ("Interpreta escapes.", "echo -e 'a\\nb'"),
        "-E": ("Não interpreta escapes.", "echo -E 'a\\nb'"),
    })
    add("printf", "Formata e mostra texto.", "printf '%s\\n' valor", {
        "--": ("Fim das opções.", "printf '%s\\n' -- '-valor'"),
    })

    # Pesquisa e localização
    add("find", "Procura ficheiros numa hierarquia.", "find / -name '*.conf'", {
        "-name": ("Procura pelo nome.", "find . -name '*.log'"),
        "-iname": ("Procura ignorando maiúsculas.", "find . -iname '*.LOG'"),
        "-type": ("Filtra por tipo (f, d, l).", "find . -type f"),
        "-size": ("Filtra por tamanho.", "find . -size +10M"),
        "-mtime": ("Filtra por tempo de modificação.", "find . -mtime -7"),
        "-path": ("Corresponde ao caminho.", "find . -path './src/*'"),
        "-exec": ("Executa comando nos resultados.", "find . -name '*.tmp' -exec rm {} \\;"),
        "-delete": ("Apaga os resultados.", "find . -name '*.tmp' -delete"),
        "-maxdepth": ("Profundidade máxima.", "find . -maxdepth 2"),
        "-mindepth": ("Profundidade mínima.", "find . -mindepth 1"),
        "-empty": ("Ficheiros/diretórios vazios.", "find . -empty"),
        "-user": ("Pertencente a utilizador.", "find . -user root"),
        "-group": ("Pertencente a grupo.", "find . -group users"),
        "-perm": ("Filtra por permissões.", "find . -perm 644"),
        "-newer": ("Mais recente que ficheiro.", "find . -newer ref.txt"),
    })
    add("locate", "Localiza ficheiros via base de dados atualizada.", "locate passwd", {
        "-i": ("Ignora maiúsculas/minúsculas.", "locate -i PASSWD"),
        "-c": ("Conta correspondências.", "locate -c passwd"),
        "-r": ("Usa expressão regular.", "locate -r '.*\\.conf$'"),
        "-n": ("Limita resultados.", "locate -n 10 passwd"),
    })
    add("updatedb", "Atualiza a base de dados do locate.", "sudo updatedb", {
        "-v": ("Mostra progresso.", "sudo updatedb -v"),
        "-U": ("Restringe a um diretório.", "sudo updatedb -U /home"),
    })
    add("which", "Mostra o caminho de executáveis no PATH.", "which python3", {
        "-a": ("Mostra todas as ocorrências.", "which -a python"),
        "-s": ("Não mostra nada, só status.", "which -s python"),
    })
    add("whereis", "Localiza binário, fontes e manual.", "whereis python3", {
        "-b": ("Apenas binários.", "whereis -b python"),
        "-s": ("Apenas fontes.", "whereis -s python"),
        "-m": ("Apenas manuais.", "whereis -m python"),
    })
    add("ype", "Mostra o tipo de um comando.", "type ls", {
        "-a": ("Mostra todas as definições.", "type -a ls"),
        "-t": ("Mostra apenas o tipo.", "type -t ls"),
        "-p": ("Mostra apenas caminho.", "type -p ls"),
    })
    add("apropos", "Procura comandos por descrição no manual.", "apropos compress", {
        "-a": ("Procura todas as palavras.", "apropos -a file compress"),
        "-r": ("Expressão regular.", "apropos -r '^zip'"),
    })
    add("whatis", "Mostra descrição curta de um comando.", "whatis ls", {
        "-w": ("Curinga no nome.", "whatis -w 'git*'"),
    })
    add("man", "Mostra o manual de um comando.", "man ls", {
        "-k": ("Pespora por palavra-chave.", "man -k compress"),
        "-f": ("Equivalente a whatis.", "man -f ls"),
        "-w": ("Mostra caminho da página.", "man -w ls"),
        "-P": ("Define o paginador.", "man -P less ls"),
    })
    add("info", "Mostra documentação GNU info.", "info coreutils", {
        "-k": ("Pesquisa por palavra-chave.", "info -k compress"),
        "-w": ("Mostra nome do ficheiro.", "info -w ls"),
    })
    add("help", "Mostra ajuda de comandos internos da shell.", "help cd", {
        "-d": ("Descrição curta.", "help -d cd"),
        "-s": ("Formato curto.", "help -s cd"),
    })

    # Permissões e utilizadores
    add("chmod", "Altera permissões de ficheiros.", "chmod 755 script.sh", {
        "+x": ("Adiciona execução.", "chmod +x script.sh"),
        "-w": ("Remove escrita.", "chmod -w ficheiro"),
        "-R": ("Aplica recursivamente.", "chmod -R 644 pasta"),
        "-v": ("Mostra alterações.", "chmod -v +x script.sh"),
        "--reference": ("Copia permissões de referência.", "chmod --reference=ref ficheiro"),
    })
    add("chown", "Altera proprietário e grupo.", "chown user:group ficheiro", {
        "-R": ("Aplica recursivamente.", "chown -R user:group pasta"),
        "-v": ("Mostra alterações.", "chown -v user ficheiro"),
        "--reference": ("Copia de referência.", "chown --reference=ref ficheiro"),
    })
    add("chgrp", "Altera o grupo de ficheiros.", "chgrp users ficheiro", {
        "-R": ("Aplica recursivamente.", "chgrp -R users pasta"),
        "-v": ("Mostra alterações.", "chgrp -v users ficheiro"),
    })
    add("umask", "Define máscara de permissões para novos ficheiros.", "umask 022", {
        "-S": ("Mostra em notação simbólica.", "umask -S"),
        "-p": ("Mostra em notação octal.", "umask -p"),
    })
    add("getfacl", "Mostra ACLs de ficheiros.", "getfacl ficheiro", {
        "-R": ("Mostra recursivamente.", "getfacl -R pasta"),
        "-t": ("Mostra tabela resumida.", "getfacl -t ficheiro"),
    })
    add("setfacl", "Define ACLs de ficheiros.", "setfacl -m u:joao:rw ficheiro", {
        "-m": ("Modifica ACL.", "setfacl -m u:joao:rw ficheiro"),
        "-x": ("Remove entrada ACL.", "setfacl -x u:joao ficheiro"),
        "-R": ("Aplica recursivamente.", "setfacl -R -m g:dev:rx pasta"),
        "-b": ("Remove todas as ACLs.", "setfacl -b ficheiro"),
    })
    add("sudo", "Executa comando como outro utilizador (root por omissão).", "sudo apt update", {
        "-u": ("Executa como utilizador indicado.", "sudo -u nobody whoami"),
        "-i": ("Simula login inicial.", "sudo -i"),
        "-s": ("Inicia shell.", "sudo -s"),
        "-l": ("Lista comandos permitidos.", "sudo -l"),
        "-k": ("Invalida cache de credenciais.", "sudo -k"),
        "-v": ("Valida credenciais.", "sudo -v"),
        "-n": ("Modo não interativo.", "sudo -n true"),
        "-H": ("Define HOME do utilizador alvo.", "sudo -H pip install x"),
    })
    add("su", "Muda de utilizador.", "su - root", {
        "-": ("Simula login completo.", "su - joao"),
        "-c": ("Executa comando e sai.", "su -c 'whoami' joao"),
        "-l": ("Igual a -. ", "su -l joao"),
        "-s": ("Define shell.", "su -s /bin/sh joao"),
    })
    add("passwd", "Altera palavra-passe de utilizador.", "passwd joao", {
        "-l": ("Bloqueia conta.", "sudo passwd -l joao"),
        "-u": ("Desbloqueia conta.", "sudo passwd -u joao"),
        "-d": ("Remove palavra-passe.", "sudo passwd -d joao"),
        "-e": ("Força expiração.", "sudo passwd -e joao"),
        "-S": ("Mostra estado da conta.", "sudo passwd -S joao"),
    })
    add("useradd", "Cria novo utilizador.", "sudo useradd -m joao", {
        "-m": ("Cria diretório home.", "sudo useradd -m joao"),
        "-s": ("Define shell de login.", "sudo useradd -s /bin/bash joao"),
        "-G": ("Adiciona a grupos suplementares.", "sudo useradd -G wheel joao"),
        "-g": ("Define grupo primário.", "sudo useradd -g users joao"),
        "-e": ("Define data de expiração.", "sudo useradd -e 2026-12-31 joao"),
        "-c": ("Define comentário/nome completo.", "sudo useradd -c 'Joao Silva' joao"),
    })
    add("usermod", "Modifica utilizador existente.", "sudo usermod -aG wheel joao", {
        "-aG": ("Adiciona a grupos.", "sudo usermod -aG docker joao"),
        "-l": ("Muda nome de login.", "sudo usermod -l novo joao"),
        "-d": ("Muda diretório home.", "sudo usermod -d /home/novo joao"),
        "-s": ("Muda shell.", "sudo usermod -s /bin/zsh joao"),
        "-L": ("Bloqueia conta.", "sudo usermod -L joao"),
        "-U": ("Desbloqueia conta.", "sudo usermod -U joao"),
    })
    add("userdel", "Remove utilizador.", "sudo userdel joao", {
        "-r": ("Remove também o home e mail.", "sudo userdel -r joao"),
        "-f": ("Força remoção.", "sudo userdel -f joao"),
    })
    add("groupadd", "Cria grupo.", "sudo groupadd devs", {
        "-g": ("Define GID.", "sudo groupadd -g 1001 devs"),
        "-f": ("Sai com sucesso se existir.", "sudo groupadd -f devs"),
    })
    add("groupdel", "Remove grupo.", "sudo groupdel devs", {})
    add("groups", "Mostra grupos de um utilizador.", "groups joao", {})
    add("id", "Mostra identificadores de utilizador e grupo.", "id joao", {
        "-u": ("Mostra apenas UID.", "id -u"),
        "-g": ("Mostra apenas GID primário.", "id -g"),
        "-G": ("Mostra todos os GIDs.", "id -G"),
        "-n": ("Mostra nomes em vez de números.", "id -un"),
    })
    add("whoami", "Mostra o nome do utilizador atual.", "whoami", {})
    add("who", "Mostra quem está ligado.", "who", {
        "-a": ("Mostra todas as informações.", "who -a"),
        "-q": ("Mostra apenas nomes e contagem.", "who -q"),
        "-u": ("Mostra tempo de inatividade.", "who -u"),
    })
    add("w", "Mostra utilizadores ligados e o que fazem.", "w", {
        "-h": ("Sem cabeçalho.", "w -h"),
        "-s": ("Formato curto.", "w -s"),
        "-u": ("Ignora nome de utilizador.", "w -u"),
    })
    add("last", "Mostra histórico de logins.", "last", {
        "-n": ("Limita número de entradas.", "last -n 10"),
        "-f": ("Mostra entradas de um ficheiro.", "last -f /var/log/wtmp"),
        "-u": ("Mostra nomes de utilizador completos.", "last -u joao"),
    })
    add("finger", "Mostra informações de utilizador.", "finger joao", {
        "-s": ("Formato curto.", "finger -s joao"),
        "-l": ("Formato longo.", "finger -l joao"),
    })
    add("chage", "Altera validade da conta e palavra-passe.", "chage -l joao", {
        "-l": ("Lista configuração.", "chage -l joao"),
        "-M": ("Dias máximos da palavra-passe.", "sudo chage -M 90 joao"),
        "-m": ("Dias mínimos entre alterações.", "sudo chage -m 7 joao"),
        "-E": ("Data de expiração.", "sudo chage -E 2026-12-31 joao"),
        "-I": ("Dias de inatividade antes de bloquear.", "sudo chage -I 30 joao"),
        "-W": ("Dias de aviso antes de expirar.", "sudo chage -W 14 joao"),
    })
    add("getent", "Obtém entradas de bases de dados do sistema.", "getent passwd joao", {
        "-s": ("Fontes específicas.", "getent -s files passwd joao"),
    })
    add("visudo", "Edita ficheiro sudoers com validação.", "sudo visudo", {
        "-c": ("Apenas verifica sintaxe.", "sudo visudo -c"),
        "-f": ("Edita ficheiro alternativo.", "sudo visudo -f /etc/sudoers.d/meu"),
    })

    # Processos
    add("ps", "Mostra processos em execução.", "ps aux", {
        "aux": ("Todos os processos com detalhe.", "ps aux"),
        "-ef": ("Formato completo com hierarquia.", "ps -ef"),
        "-e": ("Todos os processos.", "ps -e"),
        "-f": ("Formato completo.", "ps -f"),
        "-u": ("Processos de utilizador.", "ps -u joao"),
        "-p": ("Processos por PID.", "ps -p 1234"),
        "--forest": ("Mostra árvore de processos.", "ps -ef --forest"),
        "-o": ("Colunas personalizadas.", "ps -eo pid,user,cmd"),
        "-C": ("Processos pelo nome do comando.", "ps -C nginx"),
        "-L": ("Mostra threads.", "ps -L -p 1234"),
    })
    add("top", "Monitor de processos em tempo real.", "top", {
        "-u": ("Filtra por utilizador.", "top -u root"),
        "-p": ("Monitoriza PIDs específicos.", "top -p 1234,5678"),
        "-b": ("Modo batch para scripts.", "top -b -n 1"),
        "-n": ("Número de iterações.", "top -b -n 3"),
        "-d": ("Intervalo de atualização.", "top -d 2"),
        "-H": ("Mostra threads.", "top -H -p 1234"),
        "-o": ("Ordena por campo.", "top -o %MEM"),
    })
    add("htop", "Monitor interativo de processos (colorido).", "htop", {
        "-u": ("Filtra por utilizador.", "htop -u root"),
        "-p": ("Mostra PIDs específicos.", "htop -p 1234"),
        "-d": ("Intervalo em décimos de segundo.", "htop -d 10"),
    })
    add("kill", "Envia sinal a um processo.", "kill -9 1234", {
        "-9": ("SIGKILL - terminação forçada.", "kill -9 1234"),
        "-15": ("SIGTERM - terminação graceful.", "kill -15 1234"),
        "-HUP": ("Recarrega configuração.", "kill -HUP 1234"),
        "-STOP": ("Pausa o processo.", "kill -STOP 1234"),
        "-CONT": ("Continua processo pausado.", "kill -CONT 1234"),
        "-l": ("Lista sinais.", "kill -l"),
        "-0": ("Verifica se processo existe.", "kill -0 1234"),
    })
    add("killall", "Mata processos pelo nome.", "killall nginx", {
        "-9": ("Força terminação.", "killall -9 nginx"),
        "-u": ("Apenas de um utilizador.", "killall -u joao nginx"),
        "-i": ("Pede confirmação.", "killall -i nginx"),
        "-q": ("Sem avisos se não encontrar.", "killall -q nginx"),
    })
    add("pkill", "Mata processos por padrão.", "pkill -f 'python.*app'", {
        "-f": ("Corresponde à linha de comando completa.", "pkill -f 'meuapp'"),
        "-u": ("Filtra por utilizador.", "pkill -u joao nginx"),
        "-9": ("Força terminação.", "pkill -9 nginx"),
        "-i": ("Ignora maiúsculas.", "pkill -i NGINX"),
        "-o": ("Apenas o mais antigo.", "pkill -o nginx"),
        "-n": ("Apenas o mais recente.", "pkill -n nginx"),
    })
    add("pgrep", "Procura PIDs por nome.", "pgrep -f nginx", {
        "-f": ("Corresponde à linha completa.", "pgrep -f nginx"),
        "-u": ("Filtra por utilizador.", "pgrep -u joao"),
        "-l": ("Mostra também o nome.", "pgrep -l nginx"),
        "-a": ("Mostra linha completa.", "pgrep -a nginx"),
        "-c": ("Conta correspondências.", "pgrep -c nginx"),
        "-x": ("Correspondência exata.", "pgrep -x nginx"),
    })
    add("nice", "Executa comando com prioridade ajustada.", "nice -n 10 script.sh", {
        "-n": ("Ajuste de prioridade.", "nice -n 10 comando"),
        "--priority": ("Alias longo para -n.", "nice --priority 5 comando"),
    })
    add("renice", "Altera prioridade de processo em execução.", "renice -n 5 -p 1234", {
        "-n": ("Novo valor de nice.", "renice -n 5 -p 1234"),
        "-p": ("PID do processo.", "renice -n 5 -p 1234"),
        "-u": ("Todos os processos do utilizador.", "renice -n 5 -u joao"),
        "-g": ("Todos os processos do grupo.", "renice -n 5 -g devs"),
    })
    add("jobs", "Lista trabalhos da shell atual.", "jobs -l", {
        "-l": ("Mostra PIDs.", "jobs -l"),
        "-p": ("Mostra apenas PIDs.", "jobs -p"),
        "-r": ("Apenas em execução.", "jobs -r"),
        "-s": ("Apenas parados.", "jobs -s"),
    })
    add("fg", "Traz trabalho para primeiro plano.", "fg %1", {
        "%n": ("Número do trabalho.", "fg %1"),
    })
    add("bg", "Coloca trabalho em segundo plano.", "bg %1", {
        "%n": ("Número do trabalho.", "bg %1"),
    })
    add("disown", "Remove trabalho da tabela da shell.", "disown %1", {
        "-h": ("Marca para não receber SIGHUP.", "disown -h %1"),
        "-a": ("Remove todos os trabalhos.", "disown -a"),
        "-r": ("Remove apenas trabalhos em execução.", "disown -r"),
    })
    add("nohup", "Executa comando imune a logout.", "nohup script.sh &", {
        "--help": ("Mostra ajuda.", "nohup --help"),
    })
    add("timeout", "Executa comando com limite de tempo.", "timeout 10 comando", {
        "-s": ("Sinal a enviar.", "timeout -s KILL 10 comando"),
        "-k": ("Tempo até matar após sinal.", "timeout -k 5 10 comando"),
        "--preserve-status": ("Preserva status do comando.", "timeout --preserve-status 10 comando"),
        "--foreground": ("Não cria grupo de processo.", "timeout --foreground 10 comando"),
    })
    add("time", "Mede tempo de execução de comando.", "time comando", {
        "-p": ("Formato POSIX.", "time -p comando"),
        "-v": ("Saída detalhada (GNU).", "/usr/bin/time -v comando"),
        "-f": ("Formato personalizado.", "/usr/bin/time -f '%e segundos' comando"),
    })
    add("watch", "Executa comando periodicamente.", "watch -n 1 'date'", {
        "-n": ("Intervalo de atualização.", "watch -n 2 comando"),
        "-d": ("Destaca diferenças.", "watch -d comando"),
        "-t": ("Sem cabeçalho.", "watch -t comando"),
        "-c": ("Interpreta cores ANSI.", "watch -c comando"),
        "-g": ("Sai quando saída muda.", "watch -g comando"),
    })
    add("sleep", "Aguarda um período de tempo.", "sleep 5", {
        "s": ("Segundos.", "sleep 5s"),
        "m": ("Minutos.", "sleep 2m"),
        "h": ("Horas.", "sleep 1h"),
        "d": ("Dias.", "sleep 1d"),
    })
    add("strace", "Rastreia chamadas de sistema.", "strace -f comando", {
        "-f": ("Segue processos filhos.", "strace -f comando"),
        "-e": ("Filtra chamadas.", "strace -e trace=network comando"),
        "-p": ("Anexa a PID.", "strace -p 1234"),
        "-o": ("Escreve num ficheiro.", "strace -o saida.log comando"),
        "-c": ("Conta e resume chamadas.", "strace -c comando"),
        "-s": ("Define tamanho de strings.", "strace -s 200 comando"),
        "-tt": ("Mostra timestamps.", "strace -tt comando"),
    })
    add("ltrace", "Rastreia chamadas de bibliotecas.", "ltrace comando", {
        "-f": ("Segue processos filhos.", "ltrace -f comando"),
        "-e": ("Filtra bibliotecas.", "ltrace -e malloc comando"),
        "-p": ("Anexa a PID.", "ltrace -p 1234"),
        "-o": ("Escreve num ficheiro.", "ltrace -o saida.log comando"),
        "-c": ("Resume chamadas.", "ltrace -c comando"),
    })
    add("gdb", "Depurador de programas.", "gdb ./programa", {
        "-q": ("Modo silencioso.", "gdb -q ./programa"),
        "-p": ("Anexa a processo.", "gdb -p 1234"),
        "-batch": ("Modo batch.", "gdb -batch -ex run ./programa"),
        "-ex": ("Executa comando ao iniciar.", "gdb -ex 'break main' ./programa"),
        "-x": ("Lê comandos de ficheiro.", "gdb -x comandos.gdb ./programa"),
    })
    add("valgrind", "Deteta erros de memória.", "valgrind ./programa", {
        "--leak-check": ("Verifica fugas de memória.", "valgrind --leak-check=full ./programa"),
        "--track-origins": ("Rastreia origem de valores não inicializados.", "valgrind --track-origins=yes ./programa"),
        "-v": ("Saída detalhada.", "valgrind -v ./programa"),
    })
    add("perf", "Analisador de desempenho do kernel.", "perf stat comando", {
        "stat": ("Estatísticas de desempenho.", "perf stat comando"),
        "record": ("Grava amostras.", "perf record -g comando"),
        "report": ("Mostra relatório.", "perf report"),
        "top": ("Mostra funções mais caras.", "perf top"),
        "list": ("Lista eventos disponíveis.", "perf list"),
    })
    add("lsof", "Lista ficheiros abertos por processos.", "lsof -i :80", {
        "-i": ("Mostra sockets de rede.", "lsof -i TCP:80"),
        "-p": ("Ficheiros abertos por PID.", "lsof -p 1234"),
        "-u": ("Ficheiros abertos por utilizador.", "lsof -u joao"),
        "-c": ("Ficheiros abertos por comando.", "lsof -c nginx"),
        "+D": ("Ficheiros abertos num diretório.", "lsof +D /var/log"),
        "-n": ("Não resolve nomes de host.", "lsof -n -i"),
        "-P": ("Não resolve nomes de portas.", "lsof -P -i"),
        "-t": ("Mostra apenas PIDs.", "lsof -t -i:80"),
    })
    add("fuser", "Identifica processos que usam ficheiros/portas.", "fuser -v /dev/sda1", {
        "-v": ("Modo detalhado.", "fuser -v /tmp"),
        "-k": ("Mata processos que usam o recurso.", "fuser -k /dev/sda1"),
        "-n": ("Espaço de nomes (tcp/udp/file).", "fuser -n tcp 80"),
        "-i": ("Pede confirmação antes de matar.", "fuser -ki /dev/sda1"),
    })

    # Rede
    add("ip", "Mostra e configura rede.", "ip addr show", {
        "addr": ("Mostra endereços.", "ip addr"),
        "a": ("Alias de addr.", "ip a"),
        "link": ("Mostra interfaces.", "ip link"),
        "route": ("Mostra rotas.", "ip route"),
        "neigh": ("Mostra vizinhos (ARP).", "ip neigh"),
        "-s": ("Mostra estatísticas.", "ip -s link"),
        "-br": ("Formato resumido.", "ip -br addr"),
        "-4": ("Apenas IPv4.", "ip -4 addr"),
        "-6": ("Apenas IPv6.", "ip -6 addr"),
    })
    add("ifconfig", "Configura interfaces de rede (legado).", "ifconfig eth0", {
        "-a": ("Mostra todas as interfaces.", "ifconfig -a"),
        "up": ("Ativa interface.", "sudo ifconfig eth0 up"),
        "down": ("Desativa interface.", "sudo ifconfig eth0 down"),
    })
    add("ss", "Estatísticas de sockets.", "ss -tuln", {
        "-t": ("Sockets TCP.", "ss -t"),
        "-u": ("Sockets UDP.", "ss -u"),
        "-l": ("Sockets em escuta.", "ss -l"),
        "-n": ("Não resolve nomes.", "ss -n"),
        "-p": ("Mostra processos.", "ss -p"),
        "-s": ("Resumo de estatísticas.", "ss -s"),
        "-a": ("Todos os sockets.", "ss -a"),
        "-x": ("Sockets Unix.", "ss -x"),
        "-4": ("Apenas IPv4.", "ss -4"),
        "-6": ("Apenas IPv6.", "ss -6"),
    })
    add("netstat", "Estatísticas de rede (legado).", "netstat -tuln", {
        "-t": ("Conexões TCP.", "netstat -t"),
        "-u": ("Conexões UDP.", "netstat -u"),
        "-l": ("Portas em escuta.", "netstat -l"),
        "-n": ("Não resolve nomes.", "netstat -n"),
        "-p": ("Mostra PID.", "netstat -p"),
        "-r": ("Tabela de rotas.", "netstat -r"),
        "-s": ("Resumo por protocolo.", "netstat -s"),
        "-i": ("Estatísticas de interfaces.", "netstat -i"),
        "-c": ("Atualiza continuamente.", "netstat -c"),
    })
    add("ping", "Testa conectividade com ICMP.", "ping -c 4 8.8.8.8", {
        "-c": ("Número de pacotes.", "ping -c 4 google.com"),
        "-i": ("Intervalo entre pacotes.", "ping -i 2 8.8.8.8"),
        "-W": ("Timeout de espera.", "ping -W 2 8.8.8.8"),
        "-s": ("Tamanho do pacote.", "ping -s 1000 8.8.8.8"),
        "-q": ("Saída resumida.", "ping -q -c 4 google.com"),
        "-4": ("Força IPv4.", "ping -4 google.com"),
        "-6": ("Força IPv6.", "ping -6 google.com"),
    })
    add("traceroute", "Mostra o percurso de pacotes até um host.", "traceroute google.com", {
        "-n": ("Não resolve nomes.", "traceroute -n google.com"),
        "-m": ("Máximo de saltos.", "traceroute -m 15 google.com"),
        "-q": ("Consultas por salto.", "traceroute -q 1 google.com"),
        "-w": ("Timeout.", "traceroute -w 2 google.com"),
        "-I": ("Usa ICMP.", "traceroute -I google.com"),
        "-T": ("Usa TCP SYN.", "traceroute -T google.com"),
    })
    add("mtr", "Combina ping e traceroute continuamente.", "mtr google.com", {
        "-r": ("Modo relatório.", "mtr -r -c 5 google.com"),
        "-c": ("Número de consultas.", "mtr -r -c 10 google.com"),
        "-w": ("Modo wide.", "mtr -w google.com"),
        "-4": ("Força IPv4.", "mtr -4 google.com"),
        "-6": ("Força IPv6.", "mtr -6 google.com"),
    })
    add("dig", "Consulta servidores DNS.", "dig google.com", {
        "+short": ("Saída resumida.", "dig +short google.com"),
        "+trace": ("Segue delegação desde a raiz.", "dig +trace google.com"),
        "-t": ("Tipo de registo.", "dig -t MX google.com"),
        "@": ("Servidor específico.", "dig @8.8.8.8 google.com"),
        "-x": ("Pesquisa reversa.", "dig -x 8.8.8.8"),
        "+noall": ("Sem cabeçalho.", "dig +noall +answer google.com"),
    })
    add("nslookup", "Consulta DNS de forma interativa ou não.", "nslookup google.com", {
        "-type": ("Tipo de registo.", "nslookup -type=MX google.com"),
        "-server": ("Define servidor DNS.", "nslookup -server=8.8.8.8 google.com"),
        "-debug": ("Modo debug.", "nslookup -debug google.com"),
    })
    add("host", "Consulta DNS de forma simples.", "host google.com", {
        "-t": ("Tipo de registo.", "host -t MX google.com"),
        "-a": ("Todos os registos.", "host -a google.com"),
        "-W": ("Tempo de espera.", "host -W 2 google.com"),
    })
    add("curl", "Transfere dados via URL.", "curl -L https://example.com", {
        "-O": ("Guarda com nome remoto.", "curl -O https://example.com/file.zip"),
        "-o": ("Define nome de saída.", "curl -o saida.html https://example.com"),
        "-L": ("Segue redirecionamentos.", "curl -L https://example.com"),
        "-I": ("Apenas cabeçalhos.", "curl -I https://example.com"),
        "-s": ("Modo silencioso.", "curl -s https://example.com"),
        "-v": ("Modo detalhado.", "curl -v https://example.com"),
        "-d": ("Envia dados POST.", "curl -d 'a=1' https://example.com"),
        "-H": ("Adiciona cabeçalho.", "curl -H 'Authorization: Bearer x' https://api"),
        "-u": ("Autenticação básica.", "curl -u user:pass https://example.com"),
        "-k": ("Ignora certificado SSL inválido.", "curl -k https://auto-assinado"),
        "-C": ("Retoma transferência.", "curl -C - -o arquivo https://example.com/arquivo"),
        "-A": ("Define User-Agent.", "curl -A 'MeuApp/1.0' https://example.com"),
        "-e": ("Define referrer.", "curl -e https://example.com https://outro.com"),
        "-F": ("Envia formulário multipart.", "curl -F 'file=@foto.jpg' https://example.com"),
        "-X": ("Define método HTTP.", "curl -X DELETE https://api/recurso/1"),
        "--compressed": ("Aceita compressão.", "curl --compressed https://example.com"),
        "--max-time": ("Tempo máximo total.", "curl --max-time 30 https://example.com"),
        "--connect-timeout": ("Timeout de ligação.", "curl --connect-timeout 5 https://example.com"),
        "--retry": ("Número de tentativas.", "curl --retry 3 https://example.com"),
    })
    add("wget", "Descarrega ficheiros da web.", "wget https://example.com/file.zip", {
        "-O": ("Nome de saída.", "wget -O novo.zip https://example.com/file.zip"),
        "-c": ("Continua download interrompido.", "wget -c https://example.com/file.zip"),
        "-r": ("Download recursivo.", "wget -r https://example.com/"),
        "-np": ("Não sobe para diretórios superiores.", "wget -r -np https://example.com/docs/"),
        "-A": ("Aceita apenas certos padrões.", "wget -r -A '*.pdf' https://example.com/"),
        "-R": ("Rejeita certos padrões.", "wget -r -R '*.gif' https://example.com/"),
        "--no-check-certificate": ("Ignora certificado.", "wget --no-check-certificate https://example.com"),
        "-q": ("Modo silencioso.", "wget -q https://example.com/file.zip"),
        "-b": ("Executa em segundo plano.", "wget -b https://example.com/file.zip"),
        "-t": ("Número de tentativas.", "wget -t 3 https://example.com/file.zip"),
        "-T": ("Timeout.", "wget -T 10 https://example.com/file.zip"),
        "--limit-rate": ("Limita velocidade.", "wget --limit-rate=500k https://example.com/file.zip"),
        "--spider": ("Verifica sem descarregar.", "wget --spider https://example.com"),
        "-i": ("Lê URLs de ficheiro.", "wget -i urls.txt"),
    })
    add("scp", "Copia ficheiros via SSH.", "scp ficheiro.txt user@host:/tmp/", {
        "-P": ("Porta SSH (maiúscula).", "scp -P 2222 ficheiro user@host:/tmp/"),
        "-r": ("Copia recursivamente.", "scp -r pasta user@host:/tmp/"),
        "-i": ("Chave privada.", "scp -i ~/.ssh/id_ed25519 ficheiro user@host:/tmp/"),
        "-p": ("Preserva permissões e tempos.", "scp -p ficheiro user@host:/tmp/"),
        "-q": ("Modo silencioso.", "scp -q ficheiro user@host:/tmp/"),
        "-C": ("Comprime dados.", "scp -C ficheiro user@host:/tmp/"),
        "-v": ("Modo detalhado.", "scp -v ficheiro user@host:/tmp/"),
        "-3": ("Tráfego via máquina local.", "scp -3 host1:/f host2:/f"),
        "-l": ("Limita largura de banda (Kbit/s).", "scp -l 1000 ficheiro user@host:/tmp/"),
    })
    add("sftp", "Transferência de ficheiros interativa via SSH.", "sftp user@host", {
        "-P": ("Porta SSH.", "sftp -P 2222 user@host"),
        "-i": ("Chave privada.", "sftp -i ~/.ssh/id_ed25519 user@host"),
        "-b": ("Executa comandos de ficheiro.", "sftp -b comandos.txt user@host"),
        "-r": ("Recursivo em get/put.", "sftp -r user@host"),
        "-v": ("Modo detalhado.", "sftp -v user@host"),
    })
    add("rsync", "Sincroniza ficheiros de forma eficiente.", "rsync -avz origem/ destino/", {
        "-a": ("Modo arquivo.", "rsync -a origem/ destino/"),
        "-v": ("Detalhado.", "rsync -av origem/ destino/"),
        "-z": ("Comprime dados.", "rsync -az origem/ destino/"),
        "-h": ("Tamanhos legíveis.", "rsync -ah --progress origem/ destino/"),
        "--progress": ("Mostra progresso.", "rsync -av --progress origem/ destino/"),
        "--delete": ("Apaga no destino o que não existe na origem.", "rsync -av --delete origem/ destino/"),
        "-n": ("Simulação (dry-run).", "rsync -avn origem/ destino/"),
        "-e": ("Define transporte (ssh).", "rsync -av -e ssh origem/ user@host:/destino/"),
        "-P": ("Equivalente a --partial --progress.", "rsync -avP origem/ destino/"),
        "--exclude": ("Exclui padrão.", "rsync -av --exclude '*.tmp' origem/ destino/"),
        "--include": ("Inclui padrão.", "rsync -av --include '*.txt' --exclude '*' origem/ destino/"),
        "--bwlimit": ("Limita banda (KB/s).", "rsync -av --bwlimit=1000 origem/ destino/"),
        "-c": ("Compara por checksum.", "rsync -ac origem/ destino/"),
    })
    add("ssh", "Ligação remota segura.", "ssh user@host", {
        "-p": ("Porta SSH.", "ssh -p 2222 user@host"),
        "-i": ("Chave privada.", "ssh -i ~/.ssh/id_ed25519 user@host"),
        "-L": ("Encaminhamento local.", "ssh -L 8080:localhost:80 user@host"),
        "-R": ("Encaminhamento remoto.", "ssh -R 9090:localhost:3000 user@host"),
        "-D": ("Proxy SOCKS dinâmico.", "ssh -D 1080 user@host"),
        "-N": ("Sem comando remoto.", "ssh -N -L 8080:localhost:80 user@host"),
        "-f": ("Executa em segundo plano.", "ssh -fN -L 8080:localhost:80 user@host"),
        "-t": ("Força alocação de terminal.", "ssh -t user@host 'top'"),
        "-X": ("Encaminha X11.", "ssh -X user@host"),
        "-Y": ("Encaminha X11 confiável.", "ssh -Y user@host"),
        "-A": ("Encaminha agente SSH.", "ssh -A user@host"),
        "-v": ("Modo detalhado.", "ssh -v user@host"),
        "-vvv": ("Depuração máxima.", "ssh -vvv user@host"),
        "-J": ("Servidor de salto.", "ssh -J bastiao user@interno"),
        "-o": ("Opção de configuração.", "ssh -o StrictHostKeyChecking=no user@host"),
        "-F": ("Ficheiro de configuração alternativo.", "ssh -F config user@host"),
        "-C": ("Compressão.", "ssh -C user@host"),
        "-q": ("Modo silencioso.", "ssh -q user@host"),
        "-b": ("Endereço de origem.", "ssh -b 192.168.1.10 user@host"),
    })
    add("ssh-keygen", "Gere chaves de autenticação SSH.", "ssh-keygen -t ed25519", {
        "-t": ("Tipo de chave.", "ssh-keygen -t rsa -b 4096"),
        "-b": ("Número de bits.", "ssh-keygen -t rsa -b 4096"),
        "-f": ("Ficheiro de saída.", "ssh-keygen -f ~/.ssh/minha_chave"),
        "-C": ("Comentário.", "ssh-keygen -t ed25519 -C 'email@exemplo.com'"),
        "-N": ("Passphrase.", "ssh-keygen -t ed25519 -N 'senha'"),
        "-p": ("Muda passphrase.", "ssh-keygen -p -f ~/.ssh/id_ed25519"),
        "-y": ("Lê chave privada e mostra pública.", "ssh-keygen -y -f ~/.ssh/id_ed25519"),
        "-l": ("Mostra fingerprint.", "ssh-keygen -l -f ~/.ssh/id_ed25519.pub"),
        "-F": ("Procura host em known_hosts.", "ssh-keygen -F github.com"),
        "-R": ("Remove host de known_hosts.", "ssh-keygen -R github.com"),
        "-H": ("Faz hash de known_hosts.", "ssh-keygen -H"),
        "-s": ("Assina chave (certificado).", "ssh-keygen -s ca_key -I id user.pub"),
        "-e": ("Exporta chave.", "ssh-keygen -e -f chave.pub"),
        "-i": ("Importa chave.", "ssh-keygen -i -f chave_exportada"),
        "-q": ("Modo silencioso.", "ssh-keygen -q -t ed25519 -N ''"),
    })
    add("ssh-agent", "Gestor de chaves SSH em memória.", "eval $(ssh-agent)", {
        "-s": ("Gera comandos shell (sh).", "eval $(ssh-agent -s)"),
        "-c": ("Gera comandos shell (csh).", "eval $(ssh-agent -c)"),
        "-k": ("Mata o agente.", "ssh-agent -k"),
        "-D": ("Modo de depuração.", "ssh-agent -D"),
        "-a": ("Endereço do socket.", "ssh-agent -a /tmp/agent.sock"),
    })
    add("ssh-add", "Adiciona chaves ao agente SSH.", "ssh-add ~/.ssh/id_ed25519", {
        "-l": ("Lista chaves carregadas.", "ssh-add -l"),
        "-L": ("Lista chaves públicas.", "ssh-add -L"),
        "-d": ("Remove chave do agente.", "ssh-add -d ~/.ssh/id_ed25519"),
        "-D": ("Remove todas as chaves.", "ssh-add -D"),
        "-t": ("Define tempo de vida.", "ssh-add -t 3600 ~/.ssh/id_ed25519"),
        "-c": ("Confirma uso da chave.", "ssh-add -c ~/.ssh/id_ed25519"),
        "-s": ("Agente específico.", "ssh-add -s /usr/lib/opensc-pkcs11.so"),
    })
    add("ssh-copy-id", "Instala chave pública num servidor remoto.", "ssh-copy-id user@host", {
        "-i": ("Chave a copiar.", "ssh-copy-id -i ~/.ssh/id_ed25519.pub user@host"),
        "-p": ("Porta SSH.", "ssh-copy-id -p 2222 user@host"),
        "-o": ("Opção SSH.", "ssh-copy-id -o 'StrictHostKeyChecking=no' user@host"),
        "-f": ("Força sem verificar.", "ssh-copy-id -f user@host"),
        "-n": ("Mostra o que faria.", "ssh-copy-id -n user@host"),
    })
    add("ssh-keyscan", "Obtém chaves públicas de servidores SSH.", "ssh-keyscan github.com", {
        "-t": ("Tipo de chave.", "ssh-keyscan -t rsa,ecdsa github.com"),
        "-p": ("Porta.", "ssh-keyscan -p 2222 host"),
        "-H": ("Faz hash do nome do host.", "ssh-keyscan -H github.com"),
        "-v": ("Modo detalhado.", "ssh-keyscan -v github.com"),
        "-T": ("Timeout.", "ssh-keyscan -T 5 github.com"),
    })
    add("nc", "Netcat - lê/escreve dados via TCP/UDP.", "nc -l 1234", {
        "-l": ("Escuta numa porta.", "nc -l 1234"),
        "-p": ("Porta de origem.", "nc -p 1234 host 80"),
        "-v": ("Modo detalhado.", "nc -v host 80"),
        "-z": ("Modo scan (sem dados).", "nc -zv host 20-30"),
        "-w": ("Timeout.", "nc -w 3 host 80"),
        "-u": ("Usa UDP.", "nc -u host 53"),
        "-k": ("Mantém escuta após ligação.", "nc -lk 1234"),
        "-e": ("Executa programa após ligação.", "nc -l -e /bin/sh 1234"),
        "-n": ("Sem resolução DNS.", "nc -nv 1.2.3.4 80"),
        "-C": ("Fecha em EOF na stdin.", "nc -C host 80"),
    })
    add("ncat", "Versão melhorada do netcat.", "ncat -l 1234", {
        "-l": ("Escuta.", "ncat -l 1234"),
        "--ssl": ("Usa SSL.", "ncat --ssl -l 1234"),
        "-k": ("Aceita múltiplas ligações.", "ncat -lk 1234"),
        "-v": ("Modo detalhado.", "ncat -v host 80"),
        "-w": ("Timeout.", "ncat -w 5 host 80"),
        "-c": ("Executa comando.", "ncat -l -c 'cat' 1234"),
    })
    add("tcpdump", "Captura tráfego de rede.", "sudo tcpdump -i eth0", {
        "-i": ("Interface.", "sudo tcpdump -i eth0"),
        "-n": ("Não resolve nomes.", "sudo tcpdump -ni eth0"),
        "-c": ("Número de pacotes.", "sudo tcpdump -c 10"),
        "-w": ("Grava em ficheiro.", "sudo tcpdump -w captura.pcap"),
        "-r": ("Lê de ficheiro.", "tcpdump -r captura.pcap"),
        "-A": ("Mostra conteúdo ASCII.", "sudo tcpdump -A -i eth0"),
        "-X": ("Mostra hex e ASCII.", "sudo tcpdump -X -i eth0"),
        "-v": ("Mais detalhe.", "sudo tcpdump -v -i eth0"),
        "-s": ("Tamanho de snapshot.", "sudo tcpdump -s 0 -i eth0"),
        "-Q": ("Direção (in/out).", "sudo tcpdump -Q in -i eth0"),
        "host": ("Filtra por host.", "sudo tcpdump host 8.8.8.8"),
        "port": ("Filtra por porta.", "sudo tcpdump port 80"),
        "tcp": ("Filtra TCP.", "sudo tcpdump tcp"),
        "udp": ("Filtra UDP.", "sudo tcpdump udp"),
    })
    add("wireshark", "Analisador gráfico de tráfego de rede.", "wireshark captura.pcap", {
        "-r": ("Abre captura.", "wireshark -r captura.pcap"),
        "-i": ("Captura em interface.", "wireshark -i eth0"),
        "-k": ("Inicia captura imediatamente.", "wireshark -k -i eth0"),
        "-a": ("Define condição de paragem.", "wireshark -a duration:60 -i eth0"),
        "-o": ("Define preferência.", "wireshark -o gui.geometry:800x600"),
    })
    add("tshark", "Versão CLI do Wireshark.", "tshark -r captura.pcap", {
        "-r": ("Lê ficheiro de captura.", "tshark -r captura.pcap"),
        "-i": ("Captura em interface.", "sudo tshark -i eth0"),
        "-c": ("Número de pacotes.", "sudo tshark -c 100 -i eth0"),
        "-f": ("Filtro de captura.", "sudo tshark -f 'port 80' -i eth0"),
        "-Y": ("Filtro de exibição.", "tshark -Y 'http' -r captura.pcap"),
        "-T": ("Formato de saída.", "tshark -T json -r captura.pcap"),
        "-w": ("Grava captura.", "sudo tshark -w saida.pcap -i eth0"),
        "-V": ("Saída detalhada.", "tshark -V -r captura.pcap"),
    })
    add("ethtool", "Consulta e configura placas de rede.", "ethtool eth0", {
        "-s": ("Altera configuração.", "sudo ethtool -s eth0 speed 1000 duplex full"),
        "-i": ("Mostra informações do driver.", "ethtool -i eth0"),
        "-S": ("Mostra estatísticas.", "ethtool -S eth0"),
        "-p": ("Faz piscar LED.", "sudo ethtool -p eth0 10"),
        "-r": ("Reinicia negociação automática.", "sudo ethtool -r eth0"),
        "-k": ("Mostra offloads.", "ethtool -k eth0"),
        "-K": ("Altera offloads.", "sudo ethtool -K eth0 gso off"),
    })
    add("iw", "Configura redes sem fios.", "iw dev", {
        "dev": ("Lista dispositivos.", "iw dev"),
        "scan": ("Procura redes.", "sudo iw dev wlan0 scan"),
        "link": ("Mostra ligação atual.", "iw dev wlan0 link"),
        "connect": ("Liga a rede.", "sudo iw dev wlan0 connect SSID"),
        "disconnect": ("Desliga da rede.", "sudo iw dev wlan0 disconnect"),
        "list": ("Lista interfaces.", "iw list"),
    })
    add("iwconfig", "Configura interfaces wireless (legado).", "iwconfig wlan0", {
        "essid": ("Define SSID.", "sudo iwconfig wlan0 essid 'MinhaRede'"),
        "channel": ("Define canal.", "sudo iwconfig wlan0 channel 6"),
        "mode": ("Define modo.", "sudo iwconfig wlan0 mode managed"),
        "key": ("Define chave WEP.", "sudo iwconfig wlan0 key s:senha"),
        "power": ("Define gestão de energia.", "sudo iwconfig wlan0 power on"),
    })
    add("route", "Mostra e altera tabela de rotas (legado).", "route -n", {
        "-n": ("Não resolve nomes.", "route -n"),
        "add": ("Adiciona rota.", "sudo route add default gw 192.168.1.1"),
        "del": ("Remove rota.", "sudo route del default gw 192.168.1.1"),
    })
    add("arp", "Mostra cache ARP (legado).", "arp -a", {
        "-a": ("Mostra todas as entradas.", "arp -a"),
        "-d": ("Remove entrada.", "sudo arp -d 192.168.1.10"),
        "-s": ("Adiciona entrada estática.", "sudo arp -s 192.168.1.10 aa:bb:cc:dd:ee:ff"),
        "-n": ("Não resolve nomes.", "arp -an"),
    })
    add("hostname", "Mostra ou define o nome da máquina.", "hostname", {
        "-f": ("Mostra nome completo (FQDN).", "hostname -f"),
        "-s": ("Mostra nome curto.", "hostname -s"),
        "-i": ("Mostra endereço IP.", "hostname -i"),
        "-I": ("Mostra todos os IPs.", "hostname -I"),
        "-d": ("Mostra domínio DNS.", "hostname -d"),
    })
    add("hostnamectl", "Consulta e altera nome da máquina via systemd.", "hostnamectl", {
        "status": ("Mostra estado.", "hostnamectl status"),
        "set-hostname": ("Define nome.", "sudo hostnamectl set-hostname servidor1"),
        "set-icon-name": ("Define ícone.", "sudo hostnamectl set-icon-name computer"),
        "set-chassis": ("Define tipo de chassis.", "sudo hostnamectl set-chassis server"),
        "set-deployment": ("Define ambiente.", "sudo hostnamectl set-deployment production"),
        "--transient": ("Apenas até reboot.", "sudo hostnamectl --transient set-hostname temp"),
        "--pretty": ("Define nome descritivo.", "sudo hostnamectl --pretty set-hostname 'Servidor Principal'"),
    })
    add("resolvectl", "Consulta e configura DNS via systemd-resolved.", "resolvectl status", {
        "status": ("Mostra estado.", "resolvectl status"),
        "query": ("Consulta DNS.", "resolvectl query google.com"),
        "flush-caches": ("Limpa cache DNS.", "sudo resolvectl flush-caches"),
        "dns": ("Define DNS.", "sudo resolvectl dns eth0 8.8.8.8"),
        "domain": ("Define domínio de pesquisa.", "sudo resolvectl domain eth0 exemplo.com"),
        "statistics": ("Mostra estatísticas.", "resolvectl statistics"),
    })

    # Arquivos e compressão
    add("tar", "Cria e extrai arquivos.", "tar -czvf backup.tar.gz pasta", {
        "-c": ("Cria arquivo.", "tar -cvf backup.tar pasta"),
        "-x": ("Extrai arquivo.", "tar -xvf backup.tar"),
        "-z": ("Comprime com gzip.", "tar -czvf backup.tar.gz pasta"),
        "-j": ("Comprime com bzip2.", "tar -cjvf backup.tar.bz2 pasta"),
        "-J": ("Comprime com xz.", "tar -cJvf backup.tar.xz pasta"),
        "-v": ("Modo detalhado.", "tar -cvf backup.tar pasta"),
        "-f": ("Nome do arquivo.", "tar -cf backup.tar pasta"),
        "-C": ("Muda de diretório.", "tar -xf backup.tar -C /tmp"),
        "-t": ("Lista conteúdo.", "tar -tf backup.tar"),
        "-r": ("Acrescenta ficheiros.", "tar -rf backup.tar novo.txt"),
        "-u": ("Atualiza ficheiros mais recentes.", "tar -uf backup.tar ficheiro"),
        "-p": ("Preserva permissões.", "tar -cpf backup.tar pasta"),
        "--exclude": ("Exclui padrão.", "tar -czf backup.tar.gz --exclude='*.tmp' pasta"),
        "--wildcards": ("Permite curingas.", "tar -cf b.tar --wildcards '*.txt'"),
    })
    add("gzip", "Comprime ficheiros com gzip.", "gzip ficheiro.txt", {
        "-d": ("Descomprime.", "gzip -d ficheiro.gz"),
        "-c": ("Comprime para saída padrão.", "gzip -c ficheiro > ficheiro.gz"),
        "-k": ("Mantém o ficheiro original.", "gzip -k ficheiro"),
        "-r": ("Comprime recursivamente.", "gzip -r pasta"),
        "-v": ("Modo detalhado.", "gzip -v ficheiro"),
        "-1": ("Compressão rápida.", "gzip -1 ficheiro"),
        "-9": ("Compressão máxima.", "gzip -9 ficheiro"),
        "-t": ("Testa integridade.", "gzip -t ficheiro.gz"),
        "-l": ("Lista informação do comprimido.", "gzip -l ficheiro.gz"),
    })
    add("gunzip", "Descomprime ficheiros gzip.", "gunzip ficheiro.gz", {
        "-c": ("Escreve na saída padrão.", "gunzip -c ficheiro.gz > ficheiro"),
        "-k": ("Mantém o .gz.", "gunzip -k ficheiro.gz"),
        "-r": ("Descomprime recursivamente.", "gunzip -r pasta"),
        "-v": ("Modo detalhado.", "gunzip -v ficheiro.gz"),
        "-t": ("Testa integridade.", "gunzip -t ficheiro.gz"),
    })
    add("zcat", "Mostra conteúdo de ficheiro gzip sem descomprimir.", "zcat ficheiro.gz", {
        "-v": ("Modo detalhado.", "zcat -v ficheiro.gz"),
    })
    add("bzip2", "Comprime com bzip2.", "bzip2 ficheiro.txt", {
        "-d": ("Descomprime.", "bzip2 -d ficheiro.bz2"),
        "-k": ("Mantém original.", "bzip2 -k ficheiro"),
        "-v": ("Modo detalhado.", "bzip2 -v ficheiro"),
        "-1": ("Compressão rápida.", "bzip2 -1 ficheiro"),
        "-9": ("Compressão máxima.", "bzip2 -9 ficheiro"),
        "-c": ("Para saída padrão.", "bzip2 -c ficheiro > f.bz2"),
        "-t": ("Testa integridade.", "bzip2 -t ficheiro.bz2"),
    })
    add("bunzip2", "Descomprime bzip2.", "bunzip2 ficheiro.bz2", {
        "-k": ("Mantém original.", "bunzip2 -k ficheiro.bz2"),
        "-v": ("Modo detalhado.", "bunzip2 -v ficheiro.bz2"),
        "-c": ("Para saída padrão.", "bunzip2 -c f.bz2 > ficheiro"),
    })
    add("xz", "Comprime com xz (alta compressão).", "xz ficheiro.txt", {
        "-d": ("Descomprime.", "xz -d ficheiro.xz"),
        "-k": ("Mantém original.", "xz -k ficheiro"),
        "-c": ("Para saída padrão.", "xz -c ficheiro > f.xz"),
        "-0": ("Compressão mínima.", "xz -0 ficheiro"),
        "-9": ("Compressão máxima.", "xz -9 ficheiro"),
        "-v": ("Modo detalhado.", "xz -v ficheiro"),
        "-t": ("Testa integridade.", "xz -t ficheiro.xz"),
        "-l": ("Lista informação.", "xz -l ficheiro.xz"),
        "--threads": ("Número de threads.", "xz --threads=4 ficheiro"),
    })
    add("unxz", "Descomprime xz.", "unxz ficheiro.xz", {
        "-k": ("Mantém original.", "unxz -k ficheiro.xz"),
        "-c": ("Para saída padrão.", "unxz -c f.xz > ficheiro"),
    })
    add("zip", "Cria arquivos ZIP.", "zip backup.zip ficheiro.txt", {
        "-r": ("Inclui diretórios.", "zip -r backup.zip pasta"),
        "-q": ("Modo silencioso.", "zip -q backup.zip ficheiro"),
        "-v": ("Modo detalhado.", "zip -v backup.zip ficheiro"),
        "-9": ("Compressão máxima.", "zip -9 backup.zip ficheiro"),
        "-0": ("Sem compressão.", "zip -0 backup.zip ficheiro"),
        "-e": ("Protege com palavra-passe.", "zip -e backup.zip ficheiro"),
        "-u": ("Atualiza entradas.", "zip -u backup.zip ficheiro"),
        "-d": ("Remove entradas.", "zip -d backup.zip ficheiro.txt"),
        "-x": ("Exclui padrão.", "zip -r backup.zip pasta -x '*.tmp'"),
        "-@": ("Lê nomes da stdin.", "find . -type f | zip -@ backup.zip"),
        "-j": ("Achatamento de caminhos.", "zip -j backup.zip pasta/ficheiro"),
        "-T": ("Testa arquivo.", "zip -T backup.zip"),
    })
    add("unzip", "Extrai arquivos ZIP.", "unzip backup.zip", {
        "-d": ("Diretório de destino.", "unzip backup.zip -d /tmp"),
        "-l": ("Lista conteúdo.", "unzip -l backup.zip"),
        "-t": ("Testa integridade.", "unzip -t backup.zip"),
        "-o": ("Sobrescreve sem perguntar.", "unzip -o backup.zip"),
        "-n": ("Nunca sobrescreve.", "unzip -n backup.zip"),
        "-q": ("Modo silencioso.", "unzip -q backup.zip"),
        "-v": ("Modo detalhado.", "unzip -v backup.zip"),
        "-Z": ("Modo zipinfo.", "unzip -Z backup.zip"),
        "-P": ("Palavra-passe.", "unzip -P senha backup.zip"),
        "-j": ("Achatamento de caminhos.", "unzip -j backup.zip"),
        "-x": ("Exclui padrão.", "unzip backup.zip -x '*.txt'"),
    })
    add("7z", "Arquivador 7-Zip.", "7z a backup.7z pasta", {
        "a": ("Adiciona a arquivo.", "7z a backup.7z pasta"),
        "x": ("Extrai com caminhos.", "7z x backup.7z"),
        "e": ("Extrai sem caminhos.", "7z e backup.7z"),
        "l": ("Lista conteúdo.", "7z l backup.7z"),
        "t": ("Testa integridade.", "7z t backup.7z"),
        "d": ("Remove entradas.", "7z d backup.7z ficheiro"),
        "u": ("Atualiza arquivo.", "7z u backup.7z ficheiro"),
        "rn": ("Renomeia entradas.", "7z rn backup.7z antigo novo"),
        "-p": ("Palavra-passe.", "7z a -p senha backup.7z pasta"),
        "-mx": ("Nível de compressão.", "7z a -mx=9 backup.7z pasta"),
        "-y": ("Assume sim para todas.", "7z x -y backup.7z"),
    })
    add("rar", "Cria arquivos RAR.", "rar a backup.rar pasta", {
        "a": ("Adiciona a arquivo.", "rar a backup.rar pasta"),
        "x": ("Extrai com caminhos.", "rar x backup.rar"),
        "e": ("Extrai sem caminhos.", "rar e backup.rar"),
        "l": ("Lista conteúdo.", "rar l backup.rar"),
        "t": ("Testa.", "rar t backup.rar"),
        "-p": ("Palavra-passe.", "rar a -p senha backup.rar pasta"),
        "-m5": ("Compressão máxima.", "rar a -m5 backup.rar pasta"),
        "-r": ("Recursivo.", "rar a -r backup.rar pasta"),
    })
    add("unrar", "Extrai arquivos RAR.", "unrar x backup.rar", {
        "x": ("Extrai com caminhos.", "unrar x backup.rar"),
        "e": ("Extrai sem caminhos.", "unrar e backup.rar"),
        "l": ("Lista conteúdo.", "unrar l backup.rar"),
        "t": ("Testa.", "unrar t backup.rar"),
        "p": ("Imprime para stdout.", "unrar p backup.rar ficheiro"),
    })
    add("cpio", "Copia ficheiros para/abs de arquivos cpio.", "find . | cpio -ov > backup.cpio", {
        "-o": ("Cria arquivo.", "find . | cpio -ov > backup.cpio"),
        "-i": ("Extrai arquivo.", "cpio -id < backup.cpio"),
        "-t": ("Lista conteúdo.", "cpio -t < backup.cpio"),
        "-v": ("Modo detalhado.", "cpio -iv < backup.cpio"),
        "-d": ("Cria diretórios.", "cpio -id < backup.cpio"),
        "--gzip": ("Comprime com gzip.", "find . | cpio -o --gzip > backup.cpio.gz"),
    })
    add("dd", "Copia e converte ficheiros em baixo nível.", "dd if=/dev/zero of=ficheiro bs=1M count=10", {
        "if": ("Ficheiro de entrada.", "dd if=/dev/zero of=ficheiro bs=1M count=1"),
        "of": ("Ficheiro de saída.", "dd if=entrada of=saida"),
        "bs": ("Tamanho de bloco.", "dd if=/dev/zero of=f bs=1M count=10"),
        "count": ("Número de blocos.", "dd if=/dev/zero of=f bs=1M count=10"),
        "status": ("Nível de progresso.", "dd if=/dev/zero of=f bs=1M count=10 status=progress"),
        "seek": ("Salta blocos na saída.", "dd if=f of=g bs=512 seek=1"),
        "skip": ("Salta blocos na entrada.", "dd if=f of=g bs=512 skip=1"),
        "conv": ("Conversões (ex: notrunc, sync).", "dd if=f of=g conv=notrunc"),
        "iflag": ("Flags de entrada.", "dd iflag=direct if=f of=g"),
        "oflag": ("Flags de saída.", "dd oflag=direct if=f of=g"),
    })
    add("mkisofs", "Cria imagem ISO.", "mkisofs -o imagem.iso pasta", {
        "-o": ("Ficheiro de saída.", "mkisofs -o imagem.iso pasta"),
        "-r": ("Usa Rock Ridge.", "mkisofs -r -o imagem.iso pasta"),
        "-J": ("Usa Joliet.", "mkisofs -J -r -o imagem.iso pasta"),
        "-V": ("Define volume label.", "mkisofs -V MEU_DVD -o imagem.iso pasta"),
        "-b": ("Define imagem de boot.", "mkisofs -b boot.img -o imagem.iso pasta"),
        "-graft-points": ("Permite graft points.", "mkisofs -graft-points -o i.iso /dir=pasta"),
    })
    add("mount", "Monta sistemas de ficheiros.", "sudo mount /dev/sdb1 /mnt", {
        "-t": ("Tipo de sistema de ficheiros.", "sudo mount -t ext4 /dev/sdb1 /mnt"),
        "-o": ("Opções de montagem.", "sudo mount -o ro /dev/sdb1 /mnt"),
        "-a": ("Monta tudo do fstab.", "sudo mount -a"),
        "-v": ("Modo detalhado.", "sudo mount -v /dev/sdb1 /mnt"),
        "-r": ("Só leitura.", "sudo mount -r /dev/sdb1 /mnt"),
        "-w": ("Leitura/escrita.", "sudo mount -w /dev/sdb1 /mnt"),
        "-n": ("Não grava em /etc/mtab.", "sudo mount -n /dev/sdb1 /mnt"),
        "-L": ("Monta por label.", "sudo mount -L DADOS /mnt"),
        "-U": ("Monta por UUID.", "sudo mount -U 1234-ABCD /mnt"),
        "--bind": ("Monta vinculativo.", "sudo mount --bind /orig /dest"),
    })
    add("umount", "Desmonta sistemas de ficheiros.", "sudo umount /mnt", {
        "-a": ("Desmonta tudo.", "sudo umount -a"),
        "-f": ("Força desmontagem.", "sudo umount -f /mnt"),
        "-l": ("Desmonta lazy.", "sudo umount -l /mnt"),
        "-v": ("Modo detalhado.", "sudo umount -v /mnt"),
        "-t": ("Apenas certo tipo.", "sudo umount -t nfs /mnt"),
        "-R": ("Desmonta recursivamente.", "sudo umount -R /mnt"),
    })
    add("df", "Mostra espaço livre em disco.", "df -h", {
        "-h": ("Tamanhos legíveis.", "df -h"),
        "-H": ("Tamanhos SI (1000).", "df -H"),
        "-T": ("Mostra tipo de sistema.", "df -Th"),
        "-i": ("Mostra inodes.", "df -i"),
        "-a": ("Inclui sistemas fictícios.", "df -a"),
        "-k": ("Blocos de 1KB.", "df -k"),
        "-x": ("Exclui tipo.", "df -x tmpfs"),
        "-t": ("Apenas tipo.", "df -t ext4"),
        "--sync": ("Sincroniza antes.", "df --sync -h"),
        "--total": ("Mostra total.", "df -h --total"),
    })
    add("du", "Estima uso de espaço de ficheiros.", "du -sh pasta", {
        "-s": ("Resumo por argumento.", "du -sh pasta"),
        "-h": ("Tamanhos legíveis.", "du -h pasta"),
        "-a": ("Todos os ficheiros.", "du -ah pasta"),
        "-d": ("Profundidade.", "du -h -d 1 pasta"),
        "-c": ("Inclui total.", "du -ch pasta"),
        "-x": ("Não cruza montagens.", "du -xh pasta"),
        "-L": ("Segue links simbólicos.", "du -Lh pasta"),
        "-B": ("Tamanho de bloco.", "du -B 1M pasta"),
        "--exclude": ("Exclui padrão.", "du -sh --exclude='*.log' pasta"),
        "--apparent-size": ("Tamanho aparente.", "du -sh --apparent-size pasta"),
    })
    add("fsck", "Verifica e repara sistemas de ficheiros.", "sudo fsck /dev/sdb1", {
        "-a": ("Repara automaticamente.", "sudo fsck -a /dev/sdb1"),
        "-r": ("Pede confirmação.", "sudo fsck -r /dev/sdb1"),
        "-n": ("Apenas verifica.", "sudo fsck -n /dev/sdb1"),
        "-y": ("Assume sim.", "sudo fsck -y /dev/sdb1"),
        "-t": ("Define tipo.", "sudo fsck -t ext4 /dev/sdb1"),
        "-f": ("Força verificação.", "sudo fsck -f /dev/sdb1"),
        "-V": ("Modo detalhado.", "sudo fsck -V /dev/sdb1"),
    })
    add("fdisk", "Manipula tabelas de partições MBR.", "sudo fdisk -l", {
        "-l": ("Lista partições.", "sudo fdisk -l"),
        "-u": ("Usa setores.", "sudo fdisk -lu /dev/sda"),
        "-n": ("Cria nova partição (interativo).", "sudo fdisk -n /dev/sda"),
        "-d": ("Apaga partição (interativo).", "sudo fdisk -d /dev/sda"),
        "-w": ("Grava alterações.", "sudo fdisk -w /dev/sda"),
        "-q": ("Sai sem gravar.", "sudo fdisk -q /dev/sda"),
    })
    add("parted", "Manipula tabelas de partições (GPT/MBR).", "sudo parted -l", {
        "-l": ("Lista partições.", "sudo parted -l"),
        "-s": ("Modo script.", "sudo parted -s /dev/sda print"),
        "-m": ("Saída machine-readable.", "parted -m /dev/sda unit s print"),
        "mklabel": ("Cria nova tabela.", "sudo parted /dev/sda mklabel gpt"),
        "mkpart": ("Cria partição.", "sudo parted /dev/sda mkpart primary ext4 1MiB 10GiB"),
        "resizepart": ("Redimensiona partição.", "sudo parted /dev/sda resizepart 1 20GiB"),
        "rm": ("Remove partição.", "sudo parted /dev/sda rm 1"),
        "print": ("Mostra tabela.", "sudo parted /dev/sda print"),
        "unit": ("Define unidade.", "parted /dev/sda unit GiB print"),
    })
    add("mkfs", "Cria sistema de ficheiros.", "sudo mkfs.ext4 /dev/sdb1", {
        "-t": ("Define tipo.", "sudo mkfs -t xfs /dev/sdb1"),
        "-L": ("Define label.", "sudo mkfs.ext4 -L DADOS /dev/sdb1"),
        "-F": ("Força.", "sudo mkfs.ext4 -F /dev/sdb1"),
        "-b": ("Define tamanho de bloco.", "sudo mkfs.ext4 -b 4096 /dev/sdb1"),
        "-q": ("Modo silencioso.", "sudo mkfs.ext4 -q /dev/sdb1"),
    })
    add("lsblk", "Lista dispositivos de bloco.", "lsblk", {
        "-a": ("Inclui dispositivos vazios.", "lsblk -a"),
        "-f": ("Mostra sistemas de ficheiros.", "lsblk -f"),
        "-o": ("Colunas personalizadas.", "lsblk -o NAME,SIZE,TYPE,MOUNTPOINT"),
        "-t": ("Mostra tipos.", "lsblk -t"),
        "-J": ("Saída JSON.", "lsblk -J"),
        "-p": ("Caminhos completos.", "lsblk -p"),
        "-n": ("Sem cabeçalho.", "lsblk -n"),
        "-i": ("Sem caracteres de árvore.", "lsblk -i"),
        "-r": ("Formato bruto.", "lsblk -r"),
        "-S": ("Lista dispositivos SCSI.", "lsblk -S"),
    })
    add("blkid", "Mostra atributos de dispositivos de bloco.", "sudo blkid", {
        "-L": ("Procura por label.", "sudo blkid -L DADOS"),
        "-U": ("Procura por UUID.", "sudo blkid -U 1234-ABCD"),
        "-p": ("Sonda baixo nível.", "sudo blkid -p /dev/sdb1"),
        "-o": ("Formato de saída.", "sudo blkid -o value -s TYPE /dev/sdb1"),
        "-s": ("Mostra atributo específico.", "sudo blkid -s UUID /dev/sdb1"),
        "-c": ("Ficheiro de cache.", "sudo blkid -c /dev/null /dev/sdb1"),
    })
    add("smartctl", "Consulta SMART de discos.", "sudo smartctl -a /dev/sda", {
        "-a": ("Mostra todos os atributos.", "sudo smartctl -a /dev/sda"),
        "-H": ("Mostra saúde.", "sudo smartctl -H /dev/sda"),
        "-t": ("Executa teste.", "sudo smartctl -t short /dev/sda"),
        "-X": ("Ativa SMART.", "sudo smartctl -s on /dev/sda"),
        "-i": ("Informações do dispositivo.", "sudo smartctl -i /dev/sda"),
        "-l": ("Mostra log.", "sudo smartctl -l selftest /dev/sda"),
        "-c": ("Mostra capacidades.", "sudo smartctl -c /dev/sda"),
        "-d": ("Tipo de dispositivo.", "sudo smartctl -d sat -a /dev/sda"),
    })
    add("hdparm", "Ajusta parâmetros de discos SATA.", "sudo hdparm -tT /dev/sda", {
        "-t": ("Teste de leitura.", "sudo hdparm -t /dev/sda"),
        "-T": ("Teste de cache.", "sudo hdparm -T /dev/sda"),
        "-i": ("Mostra informações.", "sudo hdparm -i /dev/sda"),
        "-I": ("Identificação detalhada.", "sudo hdparm -I /dev/sda"),
        "-a": ("Define read-ahead.", "sudo hdparm -a 256 /dev/sda"),
        "-S": ("Timeout de standby.", "sudo hdparm -S 120 /dev/sda"),
        "-Y": ("Coloca em standby.", "sudo hdparm -Y /dev/sda"),
        "-B": ("Nível de gestão de energia.", "sudo hdparm -B 128 /dev/sda"),
        "-W": ("Ativa/desativa write-cache.", "sudo hdparm -W 1 /dev/sda"),
    })
    add("lvm", "Gestor de volumes lógicos.", "sudo lvm", {
        "pvcreate": ("Cria volume físico.", "sudo pvcreate /dev/sdb1"),
        "vgcreate": ("Cria grupo de volumes.", "sudo vgcreate vg0 /dev/sdb1"),
        "lvcreate": ("Cria volume lógico.", "sudo lvcreate -L 10G -n lv1 vg0"),
        "pvdisplay": ("Mostra volumes físicos.", "sudo pvdisplay"),
        "vgdisplay": ("Mostra grupos de volumes.", "sudo vgdisplay"),
        "lvdisplay": ("Mostra volumes lógicos.", "sudo lvdisplay"),
        "lvextend": ("Estende volume lógico.", "sudo lvextend -L +5G /dev/vg0/lv1"),
        "lvremove": ("Remove volume lógico.", "sudo lvremove /dev/vg0/lv1"),
        "vgremove": ("Remove grupo de volumes.", "sudo vgremove vg0"),
        "pvremove": ("Remove volume físico.", "sudo pvremove /dev/sdb1"),
        "pvs": ("Resumo de volumes físicos.", "sudo pvs"),
        "vgs": ("Resumo de grupos.", "sudo vgs"),
        "lvs": ("Resumo de volumes lógicos.", "sudo lvs"),
    })
    add("zpool", "Gere pools ZFS.", "sudo zpool status", {
        "status": ("Mostra estado do pool.", "sudo zpool status"),
        "list": ("Lista pools.", "sudo zpool list"),
        "create": ("Cria pool.", "sudo zpool create tank /dev/sdb"),
        "destroy": ("Destrói pool.", "sudo zpool destroy tank"),
        "add": ("Adiciona dispositivo.", "sudo zpool add tank /dev/sdc"),
        "attach": ("Anexa mirror.", "sudo zpool attach tank /dev/sdb /dev/sdc"),
        "detach": ("Destaca dispositivo.", "sudo zpool detach tank /dev/sdc"),
        "replace": ("Substitui dispositivo.", "sudo zpool replace tank /dev/sdb /dev/sdd"),
        "scrub": ("Verifica integridade.", "sudo zpool scrub tank"),
        "clear": ("Limpa erros.", "sudo zpool clear tank"),
        "import": ("Importa pool.", "sudo zpool import tank"),
        "export": ("Exporta pool.", "sudo zpool export tank"),
        "history": ("Mostra histórico.", "sudo zpool history"),
        "iostat": ("Estatísticas de I/O.", "sudo zpool iostat 2"),
    })
    add("zfs", "Gere sistemas de ficheiros ZFS.", "sudo zfs list", {
        "list": ("Lista datasets.", "sudo zfs list"),
        "create": ("Cria dataset.", "sudo zfs create tank/dados"),
        "destroy": ("Destrói dataset.", "sudo zfs destroy tank/dados"),
        "snapshot": ("Cria snapshot.", "sudo zfs snapshot tank/dados@hoje"),
        "rollback": ("Reverte para snapshot.", "sudo zfs rollback tank/dados@hoje"),
        "clone": ("Cria clone.", "sudo zfs clone tank/dados@hoje tank/clone"),
        "send": ("Envia snapshot.", "sudo zfs send tank/dados@hoje | ssh host zfs recv backup/dados"),
        "recv": ("Recebe snapshot.", "ssh host zfs send tank/dados@hoje | sudo zfs recv backup/dados"),
        "set": ("Define propriedade.", "sudo zfs set compression=lz4 tank/dados"),
        "get": ("Lê propriedade.", "sudo zfs get compression tank/dados"),
        "mount": ("Monta dataset.", "sudo zfs mount tank/dados"),
        "unmount": ("Desmonta dataset.", "sudo zfs unmount tank/dados"),
        "hold": ("Protege snapshot.", "sudo zfs hold manter tank/dados@hoje"),
        "release": ("Liberta snapshot.", "sudo zfs release manter tank/dados@hoje"),
        "diff": ("Compara snapshots.", "sudo zfs diff tank/dados@ontem tank/dados@hoje"),
        "destroy": ("Destrói dataset ou snapshot.", "sudo zfs destroy tank/dados@hoje"),
    })
    add("btrfs", "Gere sistemas de ficheiros Btrfs.", "sudo btrfs filesystem show", {
        "show": ("Mostra sistemas de ficheiros.", "sudo btrfs filesystem show"),
        "df": ("Mostra espaço usado.", "sudo btrfs filesystem df /mnt"),
        "usage": ("Mostra uso detalhado.", "sudo btrfs filesystem usage /mnt"),
        "balance": ("Equilibra blocos.", "sudo btrfs balance start /mnt"),
        "scrub": ("Verifica integridade.", "sudo btrfs scrub start /mnt"),
        "subvolume": ("Gere subvolumes.", "sudo btrfs subvolume list /mnt"),
        "snapshot": ("Cria snapshot.", "sudo btrfs subvolume snapshot /mnt /mnt/snap"),
        "send": ("Envia subvolume.", "sudo btrfs send /mnt/snap | btrfs receive /backup/"),
        "receive": ("Recebe subvolume.", "sudo btrfs receive /backup/"),
        "device": ("Gere dispositivos.", "sudo btrfs device add /dev/sdc /mnt"),
        "resize": ("Redimensiona.", "sudo btrfs filesystem resize +10G /mnt"),
        "defrag": ("Desfragmenta.", "sudo btrfs filesystem defrag -r /mnt"),
        "restore": ("Restaura ficheiros.", "sudo btrfs restore /dev/sdb1 /tmp/restaurado"),
        "check": ("Verifica consistência.", "sudo btrfs check /dev/sdb1"),
    })

    # Serviços e sistema
    add("systemctl", "Controla systemd e serviços.", "systemctl status ssh", {
        "status": ("Mostra estado.", "systemctl status ssh"),
        "start": ("Inicia serviço.", "sudo systemctl start ssh"),
        "stop": ("Para serviço.", "sudo systemctl stop ssh"),
        "restart": ("Reinicia serviço.", "sudo systemctl restart ssh"),
        "reload": ("Recarrega configuração.", "sudo systemctl reload nginx"),
        "enable": ("Ativa no arranque.", "sudo systemctl enable nginx"),
        "disable": ("Desativa no arranque.", "sudo systemctl disable nginx"),
        "mask": ("Mascara serviço.", "sudo systemctl mask nginx"),
        "unmask": ("Desmascara serviço.", "sudo systemctl unmask nginx"),
        "daemon-reload": ("Recarrega unidades.", "sudo systemctl daemon-reload"),
        "list-units": ("Lista unidades.", "systemctl list-units --type=service"),
        "list-unit-files": ("Lista ficheiros de unidade.", "systemctl list-unit-files"),
        "is-active": ("Verifica se está ativo.", "systemctl is-active ssh"),
        "is-enabled": ("Verifica se está ativado.", "systemctl is-enabled ssh"),
        "cat": ("Mostra unidade.", "systemctl cat ssh"),
        "show": ("Mostra propriedades.", "systemctl show ssh"),
        "edit": ("Edita unidade.", "sudo systemctl edit ssh"),
        "reset-failed": ("Limpa estado falhado.", "sudo systemctl reset-failed"),
        "set-default": ("Define target padrão.", "sudo systemctl set-default multi-user.target"),
        "isolate": ("Muda para target.", "sudo systemctl isolate graphical.target"),
        "suspend": ("Suspende sistema.", "sudo systemctl suspend"),
        "hibernate": ("Hiberna sistema.", "sudo systemctl hibernate"),
        "reboot": ("Reinicia sistema.", "sudo systemctl reboot"),
        "poweroff": ("Desliga sistema.", "sudo systemctl poweroff"),
        "--user": ("Opera no gestor do utilizador.", "systemctl --user status app.service"),
        "--system": ("Opera no gestor do sistema.", "systemctl --system status ssh"),
        "--now": ("Inicia e ativa em simultâneo.", "sudo systemctl enable --now nginx"),
        "--failed": ("Mostra unidades falhadas.", "systemctl --failed"),
        "-H": ("Opera em host remoto.", "systemctl -H user@host status ssh"),
    })
    add("journalctl", "Consulta logs do systemd journal.", "journalctl -u ssh", {
        "-u": ("Filtra por unidade.", "journalctl -u nginx"),
        "-b": ("Desde o último boot.", "journalctl -b"),
        "-k": ("Mensagens do kernel.", "journalctl -k"),
        "-f": ("Segue logs em tempo real.", "journalctl -f"),
        "-n": ("Últimas N linhas.", "journalctl -n 50"),
        "-o": ("Formato de saída.", "journalctl -o json"),
        "--since": ("Desde uma data.", "journalctl --since '2026-01-01'"),
        "--until": ("Até uma data.", "journalctl --until '2026-01-02'"),
        "-p": ("Filtra por prioridade.", "journalctl -p err"),
        "-S": ("Alias de --since.", "journalctl -S yesterday"),
        "-U": ("Alias de --until.", "journalctl -U today"),
        "--disk-usage": ("Mostra espaço usado.", "journalctl --disk-usage"),
        "--vacuum-size": ("Reduz tamanho.", "sudo journalctl --vacuum-size=500M"),
        "--vacuum-time": ("Reduz por tempo.", "sudo journalctl --vacuum-time=7d"),
        "--no-pager": ("Sem paginador.", "journalctl --no-pager -n 20"),
        "--flush": ("Grava buffers em disco.", "sudo journalctl --flush"),
        "--rotate": ("Roda ficheiros.", "sudo journalctl --rotate"),
        "-D": ("Diretório de journal alternativo.", "journalctl -D /var/log/journal"),
        "-t": ("Filtra por tag/syslog identifier.", "journalctl -t sshd"),
        "_PID": ("Filtra por PID.", "journalctl _PID=1234"),
        "_UID": ("Filtra por UID.", "journalctl _UID=1000"),
    })
    add("service", "Controla serviços (SysVinit, legado).", "sudo service ssh status", {
        "start": ("Inicia serviço.", "sudo service ssh start"),
        "stop": ("Para serviço.", "sudo service ssh stop"),
        "restart": ("Reinicia.", "sudo service ssh restart"),
        "status": ("Mostra estado.", "service ssh status"),
        "reload": ("Recarrega configuração.", "sudo service nginx reload"),
        "--status-all": ("Mostra estado de todos.", "service --status-all"),
    })
    add("chkconfig", "Gere serviços no arranque (SysVinit).", "chkconfig --list", {
        "--list": ("Lista serviços.", "chkconfig --list"),
        "--add": ("Adiciona serviço.", "sudo chkconfig --add meu"),
        "--del": ("Remove serviço.", "sudo chkconfig --del meu"),
        "--level": ("Define níveis de execução.", "sudo chkconfig --level 35 meu on"),
        "on": ("Ativa.", "sudo chkconfig meu on"),
        "off": ("Desativa.", "sudo chkconfig meu off"),
    })
    add("crontab", "Gere tarefas agendadas do utilizador.", "crontab -l", {
        "-l": ("Lista tarefas.", "crontab -l"),
        "-e": ("Edita tarefas.", "crontab -e"),
        "-r": ("Remove todas as tarefas.", "crontab -r"),
        "-i": ("Pede confirmação ao remover.", "crontab -ri"),
        "-u": ("Utilizador específico.", "sudo crontab -u joao -l"),
        "-": ("Instala de stdin.", "crontab - < tarefas.txt"),
    })
    add("at", "Agenda comando para execução única.", "echo 'comando' | at 10:00", {
        "-l": ("Lista tarefas agendadas.", "at -l"),
        "-d": ("Remove tarefa.", "at -d 1"),
        "-c": ("Mostra conteúdo da tarefa.", "at -c 1"),
        "-f": ("Lê comando de ficheiro.", "at -f script.sh 10:00"),
        "-m": ("Envia mail mesmo sem saída.", "echo 'cmd' | at -m 10:00"),
        "-q": ("Define fila.", "echo 'cmd' | at -q b 10:00"),
        "-v": ("Mostra hora de execução.", "at -v 10:00"),
    })
    add("uname", "Mostra informação do sistema.", "uname -a", {
        "-a": ("Todas as informações.", "uname -a"),
        "-s": ("Nome do kernel.", "uname -s"),
        "-n": ("Nome do nó.", "uname -n"),
        "-r": ("Versão do kernel.", "uname -r"),
        "-v": ("Data da versão.", "uname -v"),
        "-m": ("Arquitetura da máquina.", "uname -m"),
        "-p": ("Arquitetura do processador.", "uname -p"),
        "-i": ("Plataforma.", "uname -i"),
        "-o": ("Sistema operativo.", "uname -o"),
        "-p": ("Processador.", "uname -p"),
    })
    add("free", "Mostra uso de memória.", "free -h", {
        "-h": ("Tamanhos legíveis.", "free -h"),
        "-m": ("Em MB.", "free -m"),
        "-g": ("Em GB.", "free -g"),
        "-t": ("Inclui total.", "free -t"),
        "-s": ("Atualiza a cada N segundos.", "free -s 2"),
        "-c": ("Número de atualizações.", "free -s 2 -c 5"),
        "-b": ("Em bytes.", "free -b"),
        "-k": ("Em KB.", "free -k"),
        "-w": ("Mostra colunas swap separadas.", "free -w"),
        "-L": ("Corresponde ao estilo de argv0.", "free -L"),
    })
    add("uptime", "Mostra tempo de atividade e carga.", "uptime", {
        "-p": ("Formato bonito.", "uptime -p"),
        "-s": ("Mostra hora de arranque.", "uptime -s"),
        "-V": ("Mostra versão.", "uptime -V"),
    })
    add("vmstat", "Mostra estatísticas de memória, processos e I/O.", "vmstat 1 5", {
        "-a": ("Mostra memória ativa/inativa.", "vmstat -a"),
        "-f": ("Conta forks desde o arranque.", "vmstat -f"),
        "-s": ("Resumo de estatísticas.", "vmstat -s"),
        "-d": ("Estatísticas de disco.", "vmstat -d"),
        "-p": ("Estatísticas de partição.", "vmstat -p /dev/sda1"),
        "-S": ("Unidade de memória.", "vmstat -S M"),
        "-n": ("Sem cabeçalho repetido.", "vmstat -n 1"),
        "-t": ("Inclui timestamp.", "vmstat -t 1"),
    })
    add("mpstat", "Mostra estatísticas por CPU.", "mpstat -P ALL 1", {
        "-P": ("CPU específica ou ALL.", "mpstat -P ALL 1"),
        "-u": ("Utilização de CPU.", "mpstat -u 1"),
        "-I": ("Interrupções.", "mpstat -I SUM 1"),
        "-o": ("Formato JSON.", "mpstat -o JSON -P ALL 1"),
    })
    add("pidstat", "Mostra estatísticas por processo.", "pidstat 1", {
        "-u": ("Utilização de CPU.", "pidstat -u 1"),
        "-r": ("Utilização de memória.", "pidstat -r 1"),
        "-d": ("I/O de disco.", "pidstat -d 1"),
        "-p": ("PID específico.", "pidstat -p 1234 1"),
        "-u": ("CPU.", "pidstat -u -p ALL 1"),
        "-t": ("Mostra threads.", "pidstat -t -p 1234 1"),
        "-h": ("Formato hierárquico.", "pidstat -h 1"),
    })
    add("iostat", "Mostra estatísticas de CPU e dispositivos de bloco.", "iostat -xz 1", {
        "-x": ("Estatísticas estendidas.", "iostat -x 1"),
        "-z": ("Omite dispositivos inativos.", "iostat -z 1"),
        "-d": ("Apenas dispositivos.", "iostat -d 1"),
        "-c": ("Apenas CPU.", "iostat -c 1"),
        "-k": ("Blocos em KB.", "iostat -k 1"),
        "-m": ("Blocos em MB.", "iostat -m 1"),
        "-N": ("Mostra nomes de LVM.", "iostat -N 1"),
        "-p": ("Dispositivo/partição.", "iostat -p sda 1"),
        "-t": ("Mostra timestamp.", "iostat -t 1"),
    })
    add("sar", "Coleta e reporta estatísticas do sistema.", "sar -u 1 5", {
        "-u": ("Utilização de CPU.", "sar -u 1 5"),
        "-r": ("Memória.", "sar -r 1 5"),
        "-n": ("Rede.", "sar -n DEV 1 5"),
        "-d": ("Discos.", "sar -d 1 5"),
        "-q": ("Carga do sistema.", "sar -q 1 5"),
        "-P": ("CPU específica.", "sar -P ALL 1 5"),
        "-W": ("Context switches.", "sar -W 1 5"),
        "-f": ("Lê de ficheiro.", "sar -f /var/log/sa/sa01"),
        "-o": ("Grava em ficheiro.", "sar -o /tmp/sa01 1 5"),
        "-A": ("Todos os relatórios.", "sar -A"),
        "-b": ("Estatísticas de I/O.", "sar -b 1 5"),
        "-v": ("Inodes e ficheiros.", "sar -v 1 5"),
        "-S": ("Swap.", "sar -S 1 5"),
    })
    add("dmesg", "Mostra mensagens do kernel.", "dmesg | tail", {
        "-T": ("Mostra timestamps legíveis.", "dmesg -T"),
        "-H": ("Formato legível com cores.", "dmesg -H"),
        "-w": ("Segue mensagens em tempo real.", "dmesg -w"),
        "-n": ("Define nível de console.", "sudo dmesg -n 4"),
        "-l": ("Filtra por nível.", "dmesg -l err,warn"),
        "-f": ("Filtra por facility.", "dmesg -f kern,user"),
        "-c": ("Limpa buffer.", "sudo dmesg -c"),
        "-C": ("Limpa buffer completamente.", "sudo dmesg -C"),
        "-s": ("Tamanho do buffer.", "dmesg -s 8192"),
        "-r": ("Formato bruto.", "dmesg -r"),
        "-t": ("Sem timestamps.", "dmesg -t"),
        "-x": ("Decodifica facility e nível.", "dmesg -x"),
    })
    add("sysctl", "Lê e altera parâmetros do kernel.", "sysctl -a", {
        "-a": ("Mostra todos os parâmetros.", "sysctl -a"),
        "-w": ("Altera parâmetro.", "sudo sysctl -w net.ipv4.ip_forward=1"),
        "-p": ("Carrega de ficheiro.", "sudo sysctl -p /etc/sysctl.conf"),
        "-n": ("Mostra apenas valor.", "sysctl -n kernel.hostname"),
        "-e": ("Ignora erros de chaves inexistentes.", "sudo sysctl -e -p /etc/sysctl.conf"),
        "-q": ("Modo silencioso.", "sudo sysctl -q -w net.ipv4.ip_forward=1"),
        "-r": ("Define padrão de sysctl.d.", "sudo sysctl --system"),
        "--system": ("Aplica todos os ficheiros de configuração.", "sudo sysctl --system"),
    })
    add("lsmod", "Lista módulos do kernel carregados.", "lsmod", {
        "-r": ("Formato bruto.", "lsmod -r"),
    })
    add("modprobe", "Carrega/descarrega módulos do kernel.", "sudo modprobe v4l2loopback", {
        "-r": ("Remove módulo.", "sudo modprobe -r v4l2loopback"),
        "-a": ("Carrega vários módulos.", "sudo modprobe -a m1 m2"),
        "-v": ("Modo detalhado.", "sudo modprobe -v módulo"),
        "-n": ("Simulação.", "modprobe -n módulo"),
        "-l": ("Lista módulos.", "modprobe -l"),
        "-f": ("Força carga.", "sudo modprobe -f módulo"),
        "-D": ("Mostra dependências.", "modprobe -D módulo"),
        "-c": ("Mostra configuração.", "modprobe -c"),
    })
    add("insmod", "Insere módulo no kernel.", "sudo insmod modulo.ko", {
        "-f": ("Força inserção.", "sudo insmod -f modulo.ko"),
        "-v": ("Modo detalhado.", "sudo insmod -v modulo.ko"),
        "-p": ("Testa inserção.", "sudo insmod -p modulo.ko"),
    })
    add("rmmod", "Remove módulo do kernel.", "sudo rmmod modulo", {
        "-f": ("Força remoção.", "sudo rmmod -f modulo"),
        "-v": ("Modo detalhado.", "sudo rmmod -v modulo"),
        "-s": ("Modo silencioso.", "sudo rmmod -s modulo"),
        "-w": ("Espera até poder remover.", "sudo rmmod -w modulo"),
    })
    add("modinfo", "Mostra informação sobre módulo.", "modinfo modulo", {
        "-F": ("Campo específico.", "modinfo -F version modulo"),
        "-a": ("Mostra autor.", "modinfo -a modulo"),
        "-d": ("Mostra descrição.", "modinfo -d modulo"),
        "-l": ("Mostra licença.", "modinfo -l modulo"),
        "-p": ("Mostra parâmetros.", "modinfo -p modulo"),
        "-n": ("Mostra caminho do ficheiro.", "modinfo -n modulo"),
        "-0": ("Separa campos por NUL.", "modinfo -0 modulo"),
    })
    add("lspci", "Lista dispositivos PCI.", "lspci", {
        "-v": ("Modo detalhado.", "lspci -v"),
        "-vv": ("Muito detalhado.", "lspci -vv"),
        "-nn": ("Mostra IDs numéricos.", "lspci -nn"),
        "-k": ("Mostra driver do kernel.", "lspci -k"),
        "-t": ("Árvore hierárquica.", "lspci -t"),
        "-s": ("Filtra por slot.", "lspci -s 00:02.0"),
        "-m": ("Formato legível por máquina.", "lspci -m"),
        "-M": ("Formato legível por máquina (antigo).", "lspci -M"),
        "-xxx": ("Mostra config space em hex.", "lspci -xxx"),
    })
    add("lsusb", "Lista dispositivos USB.", "lsusb", {
        "-v": ("Modo detalhado.", "lsusb -v"),
        "-t": ("Árvore hierárquica.", "lsusb -t"),
        "-s": ("Filtra por barramento/dispositivo.", "lsusb -s 001:005"),
        "-d": ("Filtra por vendor:product.", "lsusb -d 8087:0024"),
        "-D": ("Mostra ficheiro de dispositivo.", "lsusb -D /dev/bus/usb/001/005"),
        "-vv": ("Muito detalhado.", "lsusb -vv"),
    })
    add("lscpu", "Mostra informação sobre CPUs.", "lscpu", {
        "-a": ("Todas as CPUs.", "lscpu -a"),
        "-b": ("CPUs online e offline.", "lscpu -b"),
        "-c": ("Formato legível por máquina.", "lscpu -c"),
        "-C": ("CPUs específicas.", "lscpu -C 0-3"),
        "-e": ("Formato estendido.", "lscpu -e"),
        "-J": ("Saída JSON.", "lscpu -J"),
        "-p": ("Formato legível por máquina.", "lscpu -p"),
        "-s": ("Ordenar saída.", "lscpu -s"),
        "-x": ("Formato hex.", "lscpu -x"),
        "-y": ("Formato YAML.", "lscpu -y"),
    })
    add("lsblk", "Lista dispositivos de bloco.", "lsblk -f", {
        "-f": ("Mostra sistemas de ficheiros.", "lsblk -f"),
        "-a": ("Inclui vazios.", "lsblk -a"),
        "-o": ("Colunas.", "lsblk -o NAME,SIZE,FSTYPE,UUID,MOUNTPOINT"),
        "-J": ("JSON.", "lsblk -J"),
        "-t": ("Mostra detalhes de topologia.", "lsblk -t"),
        "-p": ("Caminhos completos.", "lsblk -p"),
        "-i": ("Sem caracteres de árvore.", "lsblk -i"),
        "-n": ("Sem cabeçalho.", "lsblk -n"),
        "-r": ("Bruto.", "lsblk -r"),
        "-S": (" SCSI.", "lsblk -S"),
        "-d": ("Sem slaves/holders.", "lsblk -d"),
        "-e": ("Exclui tipos.", "lsblk -e 7"),
        "-I": ("Inclui tipos.", "lsblk -I 8"),
    })
    add("getconf", "Mostra valores de configuração do sistema.", "getconf LONG_BIT", {
        "-v": ("Mostra todas as variáveis.", "getconf -a"),
        "_NPROCESSORS_ONLN": ("Número de CPUs online.", "getconf _NPROCESSORS_ONLN"),
        "LONG_BIT": ("Arquitetura (32/64).", "getconf LONG_BIT"),
        "PAGE_SIZE": ("Tamanho da página.", "getconf PAGE_SIZE"),
        "ARG_MAX": ("Tamanho máximo de argumentos.", "getconf ARG_MAX"),
        "PATH": ("PATH padrão.", "getconf PATH"),
    })
    add("locale", "Mostra ou define configuração regional.", "locale", {
        "-a": ("Lista locales disponíveis.", "locale -a"),
        "-c": ("Nomes canónicos.", "locale -c"),
        "-k": ("Lista palavras-chave.", "locale -k"),
        "-m": ("Lista módulos de charmap.", "locale -m"),
        "-v": ("Modo detalhado.", "locale -v"),
    })
    add("localedef", "Compila definições de locale.", "sudo localedef -i pt_PT -f UTF-8 pt_PT.UTF-8", {
        "-i": ("Ficheiro de entrada.", "sudo localedef -i pt_PT -f UTF-8 pt_PT.UTF-8"),
        "-f": ("Charmap.", "sudo localedef -f UTF-8 -i pt_PT pt_PT.UTF-8"),
        "-c": ("Força apesar de avisos.", "sudo localedef -c -i pt_PT -f UTF-8 pt_PT.UTF-8"),
        "-v": ("Modo detalhado.", "sudo localedef -v -i pt_PT -f UTF-8 pt_PT.UTF-8"),
        "--no-archive": ("Sem archive.", "sudo localedef --no-archive -i pt_PT -f UTF-8 pt_PT.UTF-8"),
        "--delete-from-archive": ("Remove do archive.", "sudo localedef --delete-from-archive pt_PT.UTF-8"),
        "--list-archive": ("Lista archive.", "localedef --list-archive"),
    })
    add("timedatectl", "Consulta e ajusta hora e data.", "timedatectl", {
        "status": ("Mostra estado.", "timedatectl status"),
        "set-time": ("Define hora.", "sudo timedatectl set-time '2026-01-01 12:00:00'"),
        "set-timezone": ("Define fuso horário.", "sudo timedatectl set-timezone Europe/Lisbon"),
        "set-ntp": ("Ativa/desativa NTP.", "sudo timedatectl set-ntp true"),
        "list-timezones": ("Lista fusos horários.", "timedatectl list-timezones"),
        "set-local-rtc": ("Define RTC local.", "sudo timedatectl set-local-rtc 0"),
        "show": ("Mostra propriedades.", "timedatectl show"),
    })
    add("hwclock", "Consulta ou ajusta relógio de hardware.", "sudo hwclock --show", {
        "--show": ("Mostra hora.", "sudo hwclock --show"),
        "--set": ("Define hora.", "sudo hwclock --set --date '2026-01-01 12:00:00'"),
        "--systohc": ("Sincroniza sys → hardware.", "sudo hwclock --systohc"),
        "--hctosys": ("Sincroniza hardware → sys.", "sudo hwclock --hctosys"),
        "--synchronize": ("Sincroniza com ajuste.", "sudo hwclock --synchronize"),
        "--localtime": ("RTC em hora local.", "sudo hwclock --localtime"),
        "--utc": ("RTC em UTC.", "sudo hwclock --utc"),
        "--adjust": ("Ajusta deriva.", "sudo hwclock --adjust"),
        "--getepoch": ("Mostra epoch.", "sudo hwclock --getepoch"),
    })
    add("date", "Mostra ou define data e hora.", "date '+%Y-%m-%d %H:%M'", {
        "+": ("Formato personalizado.", "date '+%Y-%m-%d'"),
        "-s": ("Define data/hora.", "sudo date -s '2026-01-01 12:00'"),
        "-u": ("Usa UTC.", "date -u"),
        "-R": ("Formato RFC 2822.", "date -R"),
        "-I": ("Formato ISO 8601.", "date -Iseconds"),
        "-d": ("Mostra data descrita.", "date -d 'next Friday'"),
        "-f": ("Lê datas de ficheiro.", "date -f datas.txt"),
        "--rfc-3339": ("Formato RFC 3339.", "date --rfc-3339=ns"),
        "--debug": ("Mostra análise da entrada.", "date --debug -d '2026-01-01'"),
    })
    add("cal", "Mostra calendário.", "cal 2026", {
        "-m": ("Mostra mês indicado.", "cal -m 12 2026"),
        "-y": ("Mostra ano completo.", "cal -y 2026"),
        "-3": ("Mostra três meses.", "cal -3"),
        "-h": ("Destaca dia atual.", "cal -h"),
        "-j": ("Dias julianos.", "cal -j 2026"),
        "-s": ("Dias semanais.", "cal -s"),
        "-w": ("Semanal.", "cal -w"),
        "-A": ("Meses seguintes.", "cal -A 2"),
        "-B": ("Meses anteriores.", "cal -B 2"),
    })
    add("shutdown", "Desliga ou reinicia o sistema.", "sudo shutdown -h now", {
        "-h": ("Desliga.", "sudo shutdown -h now"),
        "-r": ("Reinicia.", "sudo shutdown -r now"),
        "-c": ("Cancela agendamento.", "sudo shutdown -c"),
        "-P": ("Desliga (poweroff).", "sudo shutdown -P +10"),
        "+": ("Agenda daqui a N minutos.", "sudo shutdown -h +30"),
        "hh:mm": ("Agenda para hora.", "sudo shutdown -h 22:00"),
        "-k": ("Apenas avisa sem desligar.", "sudo shutdown -k now"),
        "--no-wall": ("Sem mensagem.", "sudo shutdown --no-wall now"),
    })
    add("reboot", "Reinicia o sistema.", "sudo reboot", {
        "-f": ("Força reboot.", "sudo reboot -f"),
        "-n": ("Sem sincronização.", "sudo reboot -n"),
        "-d": ("Não grava em wtmp.", "sudo reboot -d"),
    })
    add("halt", "Para o sistema.", "sudo halt", {
        "-f": ("Força.", "sudo halt -f"),
        "-n": ("Sem sincronização.", "sudo halt -n"),
        "-p": ("Desliga energia.", "sudo halt -p"),
        "-d": ("Sem wtmp.", "sudo halt -d"),
    })
    add("poweroff", "Desliga o sistema.", "sudo poweroff", {
        "-f": ("Força.", "sudo poweroff -f"),
        "-n": ("Sem sincronização.", "sudo poweroff -n"),
        "-w": ("Apenas grava em wtmp.", "sudo poweroff -w"),
        "-d": ("Sem wtmp.", "sudo poweroff -d"),
    })
    add("init", "Muda o nível de execução.", "sudo init 3", {
        "0": ("Desliga.", "sudo init 0"),
        "1": ("Modo single-user.", "sudo init 1"),
        "3": ("Multi-utilizador sem GUI.", "sudo init 3"),
        "5": ("Multi-utilizador com GUI.", "sudo init 5"),
        "6": ("Reinicia.", "sudo init 6"),
    })
    add("runlevel", "Mostra nível de execução atual e anterior.", "runlevel", {})
    add("lastlog", "Mostra último login de todos os utilizadores.", "lastlog", {
        "-u": ("Utilizador específico.", "lastlog -u joao"),
        "-t": ("Utilizadores que entraram nos últimos N dias.", "lastlog -t 7"),
        "-b": ("Utilizadores que entraram antes de N dias.", "lastlog -b 30"),
        "-c": ("Limpa registo de utilizador.", "sudo lastlog -c joao"),
    })
    add("faillog", "Mostra registos de falhas de login.", "faillog", {
        "-a": ("Mostra todos.", "faillog -a"),
        "-u": ("Utilizador específico.", "faillog -u joao"),
        "-r": ("Reinicia contador.", "sudo faillog -r -u joao"),
        "-m": ("Define máximo de falhas.", "sudo faillog -m 3"),
        "-t": ("Define tempo de bloqueio.", "sudo faillog -t 3600"),
        "-l": ("Define tempo de lockout em segundos.", "sudo faillog -l 60"),
    })

    # Segurança e firewall
    add("iptables", "Configura firewall netfilter (IPv4).", "sudo iptables -L -n", {
        "-L": ("Lista regras.", "sudo iptables -L -n -v"),
        "-F": ("Apaga todas as regras.", "sudo iptables -F"),
        "-A": ("Acrescenta regra.", "sudo iptables -A INPUT -p tcp --dport 22 -j ACCEPT"),
        "-I": ("Insere regra.", "sudo iptables -I INPUT 1 -p tcp --dport 80 -j ACCEPT"),
        "-D": ("Elimina regra.", "sudo iptables -D INPUT 1"),
        "-P": ("Define política padrão.", "sudo iptables -P INPUT DROP"),
        "-N": ("Cria chain.", "sudo iptables -N MINHA"),
        "-X": ("Elimina chain.", "sudo iptables -X MINHA"),
        "-s": ("Endereço de origem.", "sudo iptables -A INPUT -s 192.168.1.0/24 -j DROP"),
        "-d": ("Endereço de destino.", "sudo iptables -A OUTPUT -d 8.8.8.8 -j DROP"),
        "-p": ("Protocolo.", "sudo iptables -A INPUT -p udp --dport 53 -j ACCEPT"),
        "-j": ("Alvo (ACCEPT, DROP, REJECT, LOG).", "sudo iptables -A INPUT -j DROP"),
        "--dport": ("Porta de destino.", "sudo iptables -A INPUT -p tcp --dport 443 -j ACCEPT"),
        "--sport": ("Porta de origem.", "sudo iptables -A OUTPUT -p tcp --sport 80 -j ACCEPT"),
        "-i": ("Interface de entrada.", "sudo iptables -A INPUT -i lo -j ACCEPT"),
        "-o": ("Interface de saída.", "sudo iptables -A OUTPUT -o eth0 -j ACCEPT"),
        "-m": ("Módulo de correspondência.", "sudo iptables -A INPUT -m state --state ESTABLISHED -j ACCEPT"),
        "-t": ("Tabela (filter, nat, mangle).", "sudo iptables -t nat -L -n"),
        "-v": ("Modo detalhado.", "sudo iptables -L -v"),
        "-n": ("Sem resolução DNS.", "sudo iptables -L -n"),
        "--line-numbers": ("Mostra números de linha.", "sudo iptables -L --line-numbers"),
        "-S": ("Mostra regras em formato de comando.", "sudo iptables -S"),
        "-Z": ("Zera contadores.", "sudo iptables -Z"),
        "-C": ("Verifica se regra existe.", "sudo iptables -C INPUT -i lo -j ACCEPT"),
    })
    add("ip6tables", "Configura firewall netfilter (IPv6).", "sudo ip6tables -L -n", {
        "-L": ("Lista regras.", "sudo ip6tables -L -n"),
        "-F": ("Apaga regras.", "sudo ip6tables -F"),
        "-A": ("Acrescenta regra.", "sudo ip6tables -A INPUT -p tcp --dport 22 -j ACCEPT"),
        "-P": ("Política padrão.", "sudo ip6tables -P INPUT DROP"),
        "-D": ("Elimina regra.", "sudo ip6tables -D INPUT 1"),
        "-N": ("Cria chain.", "sudo ip6tables -N MINHA"),
        "-X": ("Elimina chain.", "sudo ip6tables -X MINHA"),
        "-S": ("Mostra regras.", "sudo ip6tables -S"),
        "-t": ("Tabela.", "sudo ip6tables -t nat -L"),
    })
    add("nft", "Configura firewall nftables.", "sudo nft list ruleset", {
        "list": ("Lista regras.", "sudo nft list ruleset"),
        "add": ("Adiciona regra/elemento.", "sudo nft add rule inet filter input tcp dport 22 accept"),
        "delete": ("Elimina regra.", "sudo nft delete rule inet filter input handle 5"),
        "flush": ("Apaga regras.", "sudo nft flush ruleset"),
        "insert": ("Insere regra.", "sudo nft insert rule inet filter input tcp dport 80 accept"),
        "replace": ("Substitui regra.", "sudo nft replace rule inet filter input handle 5 drop"),
        "-a": ("Mostra handles.", "sudo nft -a list ruleset"),
        "-n": ("Sem resolução.", "sudo nft -n list ruleset"),
        "-f": ("Lê ficheiro.", "sudo nft -f regras.nft"),
        "-c": ("Verifica sintaxe.", "sudo nft -c -f regras.nft"),
        "-i": ("Modo interativo.", "sudo nft -i"),
        "-j": ("Saída JSON.", "nft -j list ruleset"),
        "--debug": ("Modo debug.", "sudo nft --debug=all list ruleset"),
    })
    add("firewall-cmd", "Configura firewall firewalld.", "sudo firewall-cmd --state", {
        "--state": ("Mostra estado.", "sudo firewall-cmd --state"),
        "--get-active-zones": ("Zonas ativas.", "sudo firewall-cmd --get-active-zones"),
        "--list-all": ("Lista configuração.", "sudo firewall-cmd --list-all"),
        "--add-service": ("Adiciona serviço.", "sudo firewall-cmd --add-service=http"),
        "--remove-service": ("Remove serviço.", "sudo firewall-cmd --remove-service=http"),
        "--add-port": ("Adiciona porta.", "sudo firewall-cmd --add-port=8080/tcp"),
        "--remove-port": ("Remove porta.", "sudo firewall-cmd --remove-port=8080/tcp"),
        "--permanent": ("Persiste alteração.", "sudo firewall-cmd --permanent --add-service=https"),
        "--reload": ("Recarrega configuração.", "sudo firewall-cmd --reload"),
        "--zone": ("Zona específica.", "sudo firewall-cmd --zone=public --list-all"),
        "--add-source": ("Adiciona origem.", "sudo firewall-cmd --add-source=192.168.1.0/24"),
        "--remove-source": ("Remove origem.", "sudo firewall-cmd --remove-source=192.168.1.0/24"),
        "--list-services": ("Lista serviços.", "sudo firewall-cmd --list-services"),
        "--list-ports": ("Lista portas.", "sudo firewall-cmd --list-ports"),
        "--get-services": ("Lista serviços disponíveis.", "firewall-cmd --get-services"),
        "--get-default-zone": ("Zona padrão.", "firewall-cmd --get-default-zone"),
        "--set-default-zone": ("Define zona padrão.", "sudo firewall-cmd --set-default-zone=public"),
        "--add-forward-port": ("Port forwarding.", "sudo firewall-cmd --add-forward-port=port=80:proto=tcp:toport=8080"),
        "--panic-on": ("Ativa modo pânico.", "sudo firewall-cmd --panic-on"),
        "--panic-off": ("Desativa modo pânico.", "sudo firewall-cmd --panic-off"),
        "--query-service": ("Verifica serviço.", "firewall-cmd --query-service=http"),
        "--info-service": ("Info de serviço.", "firewall-cmd --info-service=http"),
    })
    add("ufw", "Firewall simplificado (Ubuntu).", "sudo ufw status", {
        "enable": ("Ativa firewall.", "sudo ufw enable"),
        "disable": ("Desativa firewall.", "sudo ufw disable"),
        "status": ("Mostra estado.", "sudo ufw status verbose"),
        "allow": ("Permite.", "sudo ufw allow 22/tcp"),
        "deny": ("Nega.", "sudo ufw deny 23/tcp"),
        "reject": ("Rejeita.", "sudo ufw reject 23/tcp"),
        "delete": ("Elimina regra.", "sudo ufw delete allow 22/tcp"),
        "reset": ("Repõe configuração.", "sudo ufw reset"),
        "reload": ("Recarrega.", "sudo ufw reload"),
        "logging": ("Configura logs.", "sudo ufw logging on"),
        "limit": ("Limita tentativas.", "sudo ufw limit 22/tcp"),
        "allow from": ("Permite de origem.", "sudo ufw allow from 192.168.1.0/24"),
        "allow to": ("Permite para destino/porta.", "sudo ufw allow to any port 80 proto tcp"),
        "--dry-run": ("Simulação.", "sudo ufw --dry-run allow 80/tcp"),
        "default": ("Define política padrão.", "sudo ufw default deny incoming"),
        "app": ("Lista/aplica perfis.", "sudo ufw app list"),
        "show": ("Mostra perfil.", "sudo ufw app info 'Nginx Full'"),
        "status numbered": ("Estado numerado.", "sudo ufw status numbered"),
    })
    add("fail2ban-client", "Gere o fail2ban.", "sudo fail2ban-client status", {
        "status": ("Mostra estado.", "sudo fail2ban-client status"),
        "status sshd": ("Estado de jail.", "sudo fail2ban-client status sshd"),
        "start": ("Inicia.", "sudo fail2ban-client start"),
        "stop": ("Para.", "sudo fail2ban-client stop"),
        "reload": ("Recarrega.", "sudo fail2ban-client reload"),
        "set": ("Define parâmetro.", "sudo fail2ban-client set sshd banip 1.2.3.4"),
        "unban": ("Desbloqueia IP.", "sudo fail2ban-client set sshd unbanip 1.2.3.4"),
        "add": ("Adiciona jail.", "sudo fail2ban-client add meu"),
        "delete": ("Elimina jail.", "sudo fail2ban-client delete meu"),
        "get": ("Lê parâmetro.", "sudo fail2ban-client get sshd maxretry"),
        "ping": ("Testa conexão com servidor.", "fail2ban-client ping"),
        "-q": ("Modo silencioso.", "sudo fail2ban-client -q status"),
        "-x": ("Modo socket.", "fail2ban-client -x status"),
    })
    add("openssl", "Kit de ferramentas criptográficas.", "openssl version", {
        "version": ("Mostra versão.", "openssl version -a"),
        "req": ("Gere pedidos de certificado.", "openssl req -new -key chave.pem -out pedido.csr"),
        "x509": ("Gere certificados X.509.", "openssl x509 -in cert.pem -text -noout"),
        "genrsa": ("Gera chave RSA.", "openssl genrsa -out chave.pem 2048"),
        "genpkey": ("Gera chave privada.", "openssl genpkey -algorithm RSA -out chave.pem"),
        "rsa": ("Processa chaves RSA.", "openssl rsa -in chave.pem -check"),
        "pkcs12": ("Gere ficheiros PKCS#12.", "openssl pkcs12 -export -in cert.pem -inkey chave.pem -out bundle.p12"),
        "dgst": ("Calcula digests.", "openssl dgst -sha256 ficheiro"),
        "enc": ("Encripta/desencripta.", "openssl enc -aes-256-cbc -in ficheiro -out ficheiro.enc"),
        "rand": ("Gera dados aleatórios.", "openssl rand -hex 32"),
        "s_client": ("Testa ligação SSL/TLS.", "openssl s_client -connect host:443"),
        "s_server": ("Servidor SSL de teste.", "openssl s_server -accept 4433 -cert cert.pem -key chave.pem"),
        "verify": ("Verifica certificado.", "openssl verify -CAfile ca.pem cert.pem"),
        "crl": ("Gere listas de revogação.", "openssl crl -in crl.pem -text -noout"),
        "ca": ("Ferramenta de CA.", "openssl ca -config openssl.cnf -in pedido.csr -out cert.pem"),
        "cms": ("Mensagens CMS.", "openssl cms -encrypt -in ficheiro -out f.enc cert.pem"),
        "pkey": ("Processa chaves.", "openssl pkey -in chave.pem -pubout -out publica.pem"),
        "speed": ("Testa desempenho.", "openssl speed aes-256-cbc"),
        "ciphers": ("Lista cifras.", "openssl ciphers -v 'HIGH'"),
        "list": ("Lista algoritmos.", "openssl list -digest-algorithms"),
        "-in": ("Ficheiro de entrada.", "openssl dgst -sha256 -in ficheiro"),
        "-out": ("Ficheiro de saída.", "openssl genrsa -out chave.pem 2048"),
        "-noout": ("Sem saída codificada.", "openssl x509 -in cert.pem -noout -text"),
        "-text": ("Saída em texto.", "openssl x509 -in cert.pem -text"),
    })
    add("gpg", "Encriptação e assinatura GNU Privacy Guard.", "gpg --encrypt --recipient user ficheiro", {
        "--gen-key": ("Gera par de chaves.", "gpg --gen-key"),
        "--full-gen-key": ("Geração completa.", "gpg --full-gen-key"),
        "--list-keys": ("Lista chaves públicas.", "gpg --list-keys"),
        "--list-secret-keys": ("Lista chaves privadas.", "gpg --list-secret-keys"),
        "--import": ("Importa chave.", "gpg --import chave.asc"),
        "--export": ("Exporta chave.", "gpg --export user > chave.gpg"),
        "--export-keys": ("Exporta chaves.", "gpg --export > todas.gpg"),
        "--armor": ("Saída ASCII.", "gpg --armor --export user > chave.asc"),
        "--encrypt": ("Encripta.", "gpg --encrypt --recipient user ficheiro"),
        "--decrypt": ("Desencripta.", "gpg --decrypt ficheiro.gpg > ficheiro"),
        "--sign": ("Assina.", "gpg --sign ficheiro"),
        "--clearsign": ("Assinatura legível.", "gpg --clearsign ficheiro"),
        "--detach-sign": ("Assinatura separada.", "gpg --detach-sign ficheiro"),
        "--verify": ("Verifica assinatura.", "gpg --verify ficheiro.sig ficheiro"),
        "--recv-keys": ("Recebe chave de servidor.", "gpg --recv-keys ABCD1234"),
        "--send-keys": ("Envia chave para servidor.", "gpg --send-keys ABCD1234"),
        "--delete-key": ("Elimina chave.", "gpg --delete-key user"),
        "--edit-key": ("Edita chave.", "gpg --edit-key user"),
        "--fingerprint": ("Mostra impressão digital.", "gpg --fingerprint user"),
        "--trustdb-name": ("Base de confiança alternativa.", "gpg --trustdb-name out.gpg --list-keys"),
        "--homedir": ("Diretório de chaves alternativo.", "gpg --homedir /tmp/gnupg --list-keys"),
        "--batch": ("Modo batch.", "gpg --batch --yes --encrypt --recipient user ficheiro"),
        "--yes": ("Assume sim.", "gpg --yes --delete-key user"),
        "--passphrase": ("Passphrase em linha.", "gpg --batch --passphrase 'senha' --decrypt f.gpg"),
        "--symmetric": ("Encriptação simétrica.", "gpg --symmetric ficheiro"),
        "--output": ("Ficheiro de saída.", "gpg --output saida.gpg --encrypt --recipient user ficheiro"),
    })
    add("cryptsetup", "Configura encriptação de discos LUKS.", "sudo cryptsetup luksFormat /dev/sdb1", {
        "luksFormat": ("Formata dispositivo LUKS.", "sudo cryptsetup luksFormat /dev/sdb1"),
        "open": ("Abre volume encriptado.", "sudo cryptsetup open /dev/sdb1 meu_volume"),
        "close": ("Fecha volume.", "sudo cryptsetup close meu_volume"),
        "luksAddKey": ("Adiciona chave.", "sudo cryptsetup luksAddKey /dev/sdb1"),
        "luksRemoveKey": ("Remove chave.", "sudo cryptsetup luksRemoveKey /dev/sdb1"),
        "luksChangeKey": ("Altera chave.", "sudo cryptsetup luksChangeKey /dev/sdb1"),
        "luksDump": ("Mostra cabeçalho LUKS.", "sudo cryptsetup luksDump /dev/sdb1"),
        "status": ("Mostra estado.", "sudo cryptsetup status meu_volume"),
        "resize": ("Redimensiona volume.", "sudo cryptsetup resize meu_volume"),
        "benchmark": ("Testa desempenho.", "sudo cryptsetup benchmark"),
        "erase": ("Apaga dados de forma segura.", "sudo cryptsetup erase /dev/sdb1"),
        "luksHeaderBackup": ("Guarda cabeçalho.", "sudo cryptsetup luksHeaderBackup /dev/sdb1 --header-backup-file header.bak"),
        "luksHeaderRestore": ("Restaura cabeçalho.", "sudo cryptsetup luksHeaderRestore /dev/sdb1 --header-backup-file header.bak"),
        "--type": ("Tipo de LUKS (luks1/luks2).", "sudo cryptsetup --type luks2 luksFormat /dev/sdb1"),
        "--cipher": ("Define cifra.", "sudo cryptsetup --cipher aes-xts-plain64 luksFormat /dev/sdb1"),
        "--key-size": ("Tamanho da chave.", "sudo cryptsetup --key-size 512 luksFormat /dev/sdb1"),
        "--iter-time": ("Tempo de iteração PBKDF.", "sudo cryptsetup --iter-time 5000 luksFormat /dev/sdb1"),
        "--verify-passphrase": ("Confirma passphrase.", "sudo cryptsetup --verify-passphrase luksFormat /dev/sdb1"),
    })
    add("selinux", "Ferramentas SELinux.", "sestatus", {
        "getenforce": ("Mostra modo atual.", "getenforce"),
        "setenforce": ("Altera modo.", "sudo setenforce 1"),
        "sestatus": ("Mostra estado detalhado.", "sestatus"),
        "seinfo": ("Mostra informações de política.", "seinfo -t"),
        "sesearch": ("Pesquisa regras.", "sesearch -A -s httpd_t"),
        "semanage": ("Gere política.", "sudo semanage port -a -t http_port_t -p tcp 8080"),
        "chcon": ("Altera contexto.", "sudo chcon -t httpd_sys_content_t /var/www/html/index.html"),
        "restorecon": ("Restaura contexto padrão.", "sudo restorecon -v /var/www/html/index.html"),
        "audit2allow": ("Gera regras a partir de logs.", "sudo audit2allow -a -M meu"),
        "audit2why": ("Explica negações.", "sudo audit2why -a"),
        "sealert": ("Analisa alertas SELinux.", "sealert -a /var/log/audit/audit.log"),
        "getsebool": ("Mostra booleanos.", "getsebool -a"),
        "setsebool": ("Define booleano.", "sudo setsebool -P httpd_can_network_connect on"),
        "semeditor": ("Edita módulos de política.", "semeditor modulo.te"),
        "checkmodule": ("Compila módulo.", "checkmodule -M -m -o modulo.mod modulo.te"),
        "semodule_package": ("Empacota módulo.", "semodule_package -o modulo.pp -m modulo.mod"),
        "semodule": ("Gere módulos.", "sudo semodule -i modulo.pp"),
        "seobject": ("Objetos SELinux.", "seobject --list"),
        "sepolicy": ("Analisa política.", "sepolicy network -t httpd_t"),
    })
    add("auditctl", "Configura auditoria do kernel (auditd).", "sudo auditctl -l", {
        "-l": ("Lista regras.", "sudo auditctl -l"),
        "-D": ("Elimina todas as regras.", "sudo auditctl -D"),
        "-e": ("Ativa/desativa auditoria.", "sudo auditctl -e 1"),
        "-f": ("Define falha.", "sudo auditctl -f 2"),
        "-b": ("Define backlog.", "sudo auditctl -b 8192"),
        "-a": ("Adiciona regra.", "sudo auditctl -a always,exit -F arch=b64 -S openat"),
        "-d": ("Elimina regra.", "sudo auditctl -d always,exit -F arch=b64 -S openat"),
        "-w": ("Vigia ficheiro/diretório.", "sudo auditctl -w /etc/passwd -p wa -k identidade"),
        "-W": ("Remove vigilância.", "sudo auditctl -W /etc/passwd -p wa"),
        "-s": ("Mostra estado.", "sudo auditctl -s"),
        "-v": ("Modo detalhado.", "sudo auditctl -v"),
        "-R": ("Lê regras de ficheiro.", "sudo auditctl -R /etc/audit/rules.d/audit.rules"),
    })
    add("ausearch", "Pesquisa eventos de auditoria.", "sudo ausearch -k identidade", {
        "-k": ("Pesquisa por chave.", "sudo ausearch -k identidade"),
        "-m": ("Por tipo de mensagem.", "sudo ausearch -m USER_LOGIN"),
        "-u": ("Por utilizador.", "sudo ausearch -u joao"),
        "-x": ("Por executável.", "sudo ausearch -x /usr/bin/sudo"),
        "-f": ("Por ficheiro.", "sudo ausearch -f /etc/passwd"),
        "-ts": ("Desde timestamp.", "sudo ausearch -ts today"),
        "-te": ("Até timestamp.", "sudo ausearch -te 12:00"),
        "-sv": ("Por valor de sucesso.", "sudo ausearch -sv no"),
        "-i": ("Interpreta números.", "sudo ausearch -i -k identidade"),
        "-a": ("Por evento.", "sudo ausearch -a 1234"),
        "-p": ("Por PID.", "sudo ausearch -p 1234"),
        "-c": ("Por comando.", "sudo ausearch -c sudo"),
        "--raw": ("Saída bruta.", "sudo ausearch --raw -k identidade"),
        "--format": ("Formato de saída.", "sudo ausearch --format json -k identidade"),
    })
    add("aureport", "Gera relatórios de auditoria.", "sudo aureport -au", {
        "-au": ("Relatório de autenticação.", "sudo aureport -au"),
        "-a": ("Relatório de eventos.", "sudo aureport -a"),
        "-f": ("Relatório de ficheiros.", "sudo aureport -f"),
        "-x": ("Relatório de executáveis.", "sudo aureport -x"),
        "-l": ("Relatório de login.", "sudo aureport -l"),
        "-m": ("Relatório de mods de conta.", "sudo aureport -m"),
        "-tm": ("Relatório de terminal.", "sudo aureport -tm"),
        "-hn": ("Relatório de host.", "sudo aureport -hn"),
        "-u": ("Relatório de utilizadores.", "sudo aureport -u"),
        "-c": ("Relatório de comandos.", "sudo aureport -c"),
        "-e": ("Relatório de eventos.", "sudo aureport -e"),
        "-i": ("Interpreta números.", "sudo aureport -au -i"),
        "-ts": ("Desde timestamp.", "sudo aureport -au -ts today"),
        "-te": ("Até timestamp.", "sudo aureport -au -te 12:00"),
        "--summary": ("Resumo.", "sudo aureport --summary"),
        "-n": ("Número de itens.", "sudo aureport -au -n 10"),
    })
    add("tripwire", "Verificação de integridade de ficheiros.", "sudo tripwire --check", {
        "--check": ("Verifica integridade.", "sudo tripwire --check"),
        "--init": ("Inicializa base de dados.", "sudo tripwire --init"),
        "--update": ("Atualiza base de dados.", "sudo tripwire --update"),
        "--update-policy": ("Atualiza política.", "sudo tripwire --update-policy nova.pol"),
        "--test": ("Testa configuração.", "sudo tripwire --test"),
        "-- interactive": ("Modo interativo.", "sudo tripwire --check --interactive"),
        "--twrfile": ("Ficheiro de relatório.", "sudo tripwire --check --twrfile relatorio.twr"),
        "--polfile": ("Ficheiro de política.", "sudo tripwire --check --polfile politica.twpol"),
        "--dbfile": ("Base de dados.", "sudo tripwire --check --dbfile base.twdb"),
        "--verbose": ("Modo detalhado.", "sudo tripwire --check --verbose"),
        "--quiet": ("Modo silencioso.", "sudo tripwire --check --quiet"),
    })
    add("aide", "Deteta alterações em ficheiros (Advanced Intrusion Detection).", "sudo aide --check", {
        "--init": ("Cria base de dados.", "sudo aide --init"),
        "--check": ("Verifica alterações.", "sudo aide --check"),
        "--update": ("Atualiza base de dados.", "sudo aide --update"),
        "--config": ("Ficheiro de configuração.", "sudo aide --config /etc/aide/aide.conf --check"),
        "--verbose": ("Modo detalhado.", "sudo aide --check --verbose"),
        "--quiet": ("Modo silencioso.", "sudo aide --check --quiet"),
        "-v": ("Versão.", "aide -v"),
    })

    # Compilação e programação
    add("gcc", "Compilador C/GNU.", "gcc -o programa programa.c", {
        "-o": ("Nome de saída.", "gcc -o programa programa.c"),
        "-c": ("Compila sem linkar.", "gcc -c programa.c"),
        "-Wall": ("Ativa todos os avisos.", "gcc -Wall -o programa programa.c"),
        "-Wextra": ("Avisos extra.", "gcc -Wall -Wextra -o programa programa.c"),
        "-Werror": ("Transforma avisos em erros.", "gcc -Werror -o programa programa.c"),
        "-g": ("Inclui símbolos de debug.", "gcc -g -o programa programa.c"),
        "-O0": ("Sem otimização.", "gcc -O0 -o programa programa.c"),
        "-O2": ("Otimização média.", "gcc -O2 -o programa programa.c"),
        "-O3": ("Otimização máxima.", "gcc -O3 -o programa programa.c"),
        "-Os": ("Otimiza para tamanho.", "gcc -Os -o programa programa.c"),
        "-std": ("Define padrão C.", "gcc -std=c11 -o programa programa.c"),
        "-I": ("Diretório de includes.", "gcc -I include -o programa programa.c"),
        "-L": ("Diretório de bibliotecas.", "gcc -L lib -o programa programa.c -lmath"),
        "-l": ("Linka biblioteca.", "gcc -o programa programa.c -lm"),
        "-D": ("Define macro.", "gcc -DDEBUG -o programa programa.c"),
        "-U": ("Remove macro.", "gcc -UDEBUG -o programa programa.c"),
        "-E": ("Apenas pré-processamento.", "gcc -E programa.c"),
        "-S": ("Gera assembly.", "gcc -S programa.c"),
        "-fPIC": ("Código independente de posição.", "gcc -fPIC -c lib.c"),
        "-shared": ("Gera biblioteca compartilhada.", "gcc -shared -o lib.so lib.o"),
        "-static": ("Linkagem estática.", "gcc -static -o programa programa.c"),
        "-pthread": ("Habilita threads POSIX.", "gcc -pthread -o programa programa.c"),
        "-pipe": ("Usa pipes entre fases.", "gcc -pipe -o programa programa.c"),
        "-v": ("Modo detalhado.", "gcc -v -o programa programa.c"),
        "-M": ("Gera dependências make.", "gcc -M programa.c"),
        "-MM": ("Dependências sem system headers.", "gcc -MM programa.c"),
        "-x": ("Define linguagem do input.", "gcc -x c++ -o prog ficheiro.txt"),
        "-w": ("Suprime avisos.", "gcc -w -o programa programa.c"),
        "-pedantic": ("Avisos pedantes.", "gcc -pedantic -o programa programa.c"),
        "-fopenmp": ("Habilita OpenMP.", "gcc -fopenmp -o programa programa.c"),
        "-march": ("Define arquitetura alvo.", "gcc -march=native -O2 -o prog prog.c"),
        "-mtune": ("Ajusta para CPU.", "gcc -mtune=native -O2 -o prog prog.c"),
    })
    add("g++", "Compilador C++ GNU.", "g++ -o programa programa.cpp", {
        "-o": ("Saída.", "g++ -o programa programa.cpp"),
        "-c": ("Compila sem linkar.", "g++ -c programa.cpp"),
        "-Wall": ("Avisos.", "g++ -Wall -o programa programa.cpp"),
        "-std": ("Padrão C++.", "g++ -std=c++17 -o programa programa.cpp"),
        "-g": ("Debug.", "g++ -g -o programa programa.cpp"),
        "-O2": ("Otimização.", "g++ -O2 -o programa programa.cpp"),
        "-I": ("Includes.", "g++ -I include -o prog prog.cpp"),
        "-l": ("Biblioteca.", "g++ -o prog prog.cpp -lpthread"),
        "-pthread": ("Threads.", "g++ -pthread -o prog prog.cpp"),
        "-fPIC": ("PIC.", "g++ -fPIC -c lib.cpp"),
        "-shared": ("Shared.", "g++ -shared -o lib.so lib.o"),
        "-E": ("Pré-processar.", "g++ -E programa.cpp"),
        "-S": ("Assembly.", "g++ -S programa.cpp"),
        "-Werror": ("Erros em avisos.", "g++ -Werror -o prog prog.cpp"),
        "-Wextra": ("Avisos extra.", "g++ -Wextra -o prog prog.cpp"),
        "-D": ("Macro.", "g++ -DDEBUG -o prog prog.cpp"),
        "-M": ("Dependências.", "g++ -M programa.cpp"),
        "-v": ("Detalhado.", "g++ -v -o prog prog.cpp"),
    })
    add("clang", "Compilador Clang C/C++/Objective-C.", "clang -o programa programa.c", {
        "-o": ("Saída.", "clang -o prog prog.c"),
        "-c": ("Sem linkar.", "clang -c prog.c"),
        "-Wall": ("Avisos.", "clang -Wall -o prog prog.c"),
        "-std": ("Padrão.", "clang -std=c17 -o prog prog.c"),
        "-g": ("Debug.", "clang -g -o prog prog.c"),
        "-O2": ("Otimização.", "clang -O2 -o prog prog.c"),
        "-I": ("Includes.", "clang -I include -o prog prog.c"),
        "-L": ("Bibliotecas.", "clang -L lib -o prog prog.c -lm"),
        "-l": ("Linkar.", "clang -o prog prog.c -lm"),
        "-emit-llvm": ("IR LLVM.", "clang -emit-llvm -c prog.c -o prog.bc"),
        "-S": ("Assembly.", "clang -S prog.c -o prog.s"),
        "-E": ("Pré-processar.", "clang -E prog.c"),
        "-Werror": ("Avisos como erros.", "clang -Werror -o prog prog.c"),
        "-fsanitize": ("Sanitizadores.", "clang -fsanitize=address -o prog prog.c"),
        "-fcolor-diagnostics": ("Diagnósticos coloridos.", "clang -fcolor-diagnostics -o prog prog.c"),
        "--target": ("Alvo.", "clang --target=x86_64-linux-gnu -o prog prog.c"),
        "-v": ("Detalhado.", "clang -v -o prog prog.c"),
    })
    add("make", "Executa tarefas de build a partir de Makefile.", "make -j4", {
        "-j": ("Trabalhos paralelos.", "make -j4"),
        "-f": ("Makefile alternativo.", "make -f Makefile.linux"),
        "-C": ("Muda de diretório.", "make -C src"),
        "-n": ("Simulação.", "make -n"),
        "-k": ("Continua após erros.", "make -k"),
        "-B": ("Força recriação.", "make -B"),
        "-t": ("Atualiza timestamps.", "make -t"),
        "-q": ("Verifica se está atualizado.", "make -q"),
        "-s": ("Silencioso.", "make -s"),
        "-v": ("Versão.", "make -v"),
        "-e": ("Variáveis de ambiente prevalecem.", "make -e"),
        "-i": ("Ignora erros.", "make -i"),
        "-I": ("Diretório de includes.", "make -I includes"),
        "-L": ("Não reexecuta.", "make -L"),
        "-o": ("Considera ficheiro antigo.", "make -o ficheiro"),
        "-W": ("Considera ficheiro novo.", "make -W ficheiro"),
        "--debug": ("Modo debug.", "make --debug=a"),
        "--no-print-directory": ("Sem mensagens de diretório.", "make --no-print-directory"),
        "--always-make": ("Sempre recompila.", "make --always-make"),
    })
    add("cmake", "Gerador de sistemas de build multiplataforma.", "cmake -B build -S .", {
        "-B": ("Diretório de build.", "cmake -B build"),
        "-S": ("Diretório de source.", "cmake -S . -B build"),
        "-DCMAKE_BUILD_TYPE": ("Tipo de build.", "cmake -B build -DCMAKE_BUILD_TYPE=Release"),
        "-DCMAKE_INSTALL_PREFIX": ("Prefixo de instalação.", "cmake -B build -DCMAKE_INSTALL_PREFIX=/usr/local"),
        "-G": ("Gerador.", "cmake -G 'Unix Makefiles' -B build"),
        "--build": ("Constrói.", "cmake --build build"),
        "--install": ("Instala.", "cmake --install build"),
        "--target": ("Alvo específico.", "cmake --build build --target clean"),
        "--config": ("Configuração.", "cmake --build build --config Release"),
        "--parallel": ("Paralelismo.", "cmake --build build --parallel 4"),
        "--clean-first": ("Limpa antes.", "cmake --build build --clean-first"),
        "--verbose": ("Detalhado.", "cmake --build build --verbose"),
        "--fresh": ("Recria cache.", "cmake --fresh -B build"),
        "--list-presets": ("Lista presets.", "cmake --list-presets"),
        "--preset": ("Usa preset.", "cmake --preset default"),
        "--toolchain": ("Ficheiro toolchain.", "cmake -B build --toolchain toolchain.cmake"),
        "--graphviz": ("Grafo de dependências.", "cmake --graphviz=graph.dot -B build"),
        "--trace": ("Rastreia comandos.", "cmake --trace -B build"),
        "--warn-uninitialized": ("Avisa variáveis não inicializadas.", "cmake --warn-uninitialized -B build"),
    })
    add("ninja", "Sistema de build rápido.", "ninja -C build", {
        "-C": ("Diretório.", "ninja -C build"),
        "-j": ("Paralelismo.", "ninja -j4"),
        "-t": ("Modo de ferramenta.", "ninja -t targets"),
        "-v": ("Mostra comandos.", "ninja -v"),
        "-n": ("Simulação.", "ninja -n"),
        "-d": ("Modo de debug.", "ninja -d explain"),
        "-f": ("Ficheiro de build.", "ninja -f build.ninja"),
        "--version": ("Versão.", "ninja --version"),
        "-w": ("Modo de limpeza.", "ninja -w dupbuild=err"),
    })
    add("meson", "Sistema de build Meson.", "meson setup builddir", {
        "setup": ("Configura build.", "meson setup builddir"),
        "compile": ("Compila.", "meson compile -C builddir"),
        "test": ("Executa testes.", "meson test -C builddir"),
        "install": ("Instala.", "meson install -C builddir"),
        "introspect": ("Introspeciona.", "meson introspect builddir --targets"),
        "configure": ("Reconfigura.", "meson configure builddir -Doption=value"),
        "dist": ("Cria distribuição.", "meson dist -C builddir"),
        "--wipe": ("Recria builddir.", "meson setup --wipe builddir"),
        "--prefix": ("Prefixo.", "meson setup builddir --prefix=/usr/local"),
        "--buildtype": ("Tipo de build.", "meson setup builddir --buildtype=release"),
        "--cross-file": ("Ficheiro cross.", "meson setup builddir --cross-file cross.ini"),
        "--native-file": ("Ficheiro nativo.", "meson setup builddir --native-file native.ini"),
    })
    add("autoconf", "Gera scripts configure.", "autoconf", {
        "-o": ("Ficheiro de saída.", "autoconf -o configure"),
        "-I": ("Diretório de macros.", "autoconf -I m4"),
        "-f": ("Força substituição.", "autoconf -f"),
        "-v": ("Modo detalhado.", "autoconf -v"),
        "--version": ("Versão.", "autoconf --version"),
        "--warnings": ("Controla avisos.", "autoconf --warnings=all"),
    })
    add("automake", "Gera Makefiles a partir de Makefile.am.", "automake --add-missing", {
        "--add-missing": ("Adiciona ficheiros faltantes.", "automake --add-missing"),
        "-a": ("Alias de --add-missing.", "automake -a"),
        "-c": ("Copia ficheiros em vez de linkar.", "automake -a -c"),
        "--copy": ("Copia.", "automake -a --copy"),
        "-f": ("Força.", "automake -f"),
        "-v": ("Detalhado.", "automake -v"),
        "--foreign": ("Relaxa requisitos GNU.", "automake --foreign"),
        "--gnu": ("Requisitos GNU.", "automake --gnu"),
        "--warnings": ("Avisos.", "automake --warnings=all"),
    })
    add("libtool", "Gera bibliotecas portáveis.", "libtool --mode=compile gcc -c lib.c", {
        "--mode": ("Modo (compile/link/install/execute).", "libtool --mode=link gcc -o lib.la lib.lo"),
        "--finish": ("Finaliza.", "libtool --finish /usr/local/lib"),
        "--config": ("Mostra configuração.", "libtool --config"),
        "--version": ("Versão.", "libtool --version"),
        "--debug": ("Debug.", "libtool --debug --mode=compile gcc -c lib.c"),
        "--silent": ("Silencioso.", "libtool --silent --mode=compile gcc -c lib.c"),
    })
    add("pkg-config", "Consulta metadados de bibliotecas.", "pkg-config --cflags --libs glib-2.0", {
        "--cflags": ("Flags de compilação.", "pkg-config --cflags gtk+-3.0"),
        "--libs": ("Flags de linkagem.", "pkg-config --libs glib-2.0"),
        "--cflags-only-I": ("Apenas includes.", "pkg-config --cflags-only-I zlib"),
        "--libs-only-L": ("Apenas diretórios de lib.", "pkg-config --libs-only-L zlib"),
        "--libs-only-l": ("Apenas bibliotecas.", "pkg-config --libs-only-l zlib"),
        "--modversion": ("Versão do pacote.", "pkg-config --modversion glib-2.0"),
        "--exists": ("Verifica existência.", "pkg-config --exists glib-2.0 && echo sim"),
        "--list-all": ("Lista todos.", "pkg-config --list-all"),
        "--variable": ("Variável específica.", "pkg-config --variable=prefix glib-2.0"),
        "--define-variable": ("Define variável.", "pkg-config --define-variable=prefix=/usr --cflags gtk+-3.0"),
        "--static": ("Linkagem estática.", "pkg-config --static --libs glib-2.0"),
        "--print-errors": ("Mostra erros.", "pkg-config --print-errors --exists foo"),
        "--silence-errors": ("Silencia erros.", "pkg-config --silence-errors --exists foo"),
        "--atleast-version": ("Versão mínima.", "pkg-config --atleast-version=2.0 glib-2.0"),
        "--exact-version": ("Versão exata.", "pkg-config --exact-version=2.0 glib-2.0"),
        "--maximum-version": ("Versão máxima.", "pkg-config --maximum-version=2.2 glib-2.0"),
    })
    add("ldconfig", "Atualiza cache de bibliotecas compartilhadas.", "sudo ldconfig", {
        "-v": ("Detalhado.", "sudo ldconfig -v"),
        "-p": ("Mostra cache.", "ldconfig -p"),
        "-N": ("Não recreia cache.", "sudo ldconfig -N"),
        "-X": ("Não atualiza links.", "sudo ldconfig -X"),
        "-f": ("Ficheiro de configuração.", "sudo ldconfig -f /etc/ld.so.conf"),
        "-n": ("Processa apenas diretórios indicados.", "sudo ldconfig -n /usr/local/lib"),
        "-r": ("Define diretório raiz.", "sudo ldconfig -r /tmp/root"),
        "-C": ("Ficheiro de cache.", "sudo ldconfig -C /tmp/ld.so.cache"),
        "-i": ("Ignora arquivo.", "sudo ldconfig -i libc.so.6"),
        "-l": ("Modo de verbosidade.", "sudo ldconfig -v -l libc.so.6"),
        "-c": ("Fica em console.", "sudo ldconfig -c"),
    })
    add("ldd", "Mostra dependências de bibliotecas compartilhadas.", "ldd /bin/ls", {
        "-v": ("Detalhado.", "ldd -v /bin/ls"),
        "-r": ("Reloca dados e funções.", "ldd -r /bin/ls"),
        "-d": ("Reloca dados.", "ldd -d /bin/ls"),
        "-u": ("Mostra dependências diretas.", "ldd -u /bin/ls"),
        "--function-relocs": ("Reloca funções.", "ldd --function-relocs /bin/ls"),
    })
    add("nm", "Lista símbolos de ficheiros objeto.", "nm lib.o", {
        "-a": ("Todos os símbolos.", "nm -a lib.o"),
        "-g": ("Apenas externos.", "nm -g lib.o"),
        "-u": ("Apenas indefinidos.", "nm -u lib.o"),
        "-C": ("Desmangling C++.",
 "nm -C lib.o"),
        "-n": ("Ordena por endereço.", "nm -n lib.o"),
        "-S": ("Mostra tamanho.", "nm -S lib.o"),
        "-D": ("Apenas símbolos dinâmicos.", "nm -D lib.so"),
        "-l": ("Mostra número de linha.", "nm -l lib.o"),
        "-p": ("Sem ordenação.", "nm -p lib.o"),
        "-r": ("Ordem inversa.", "nm -r lib.o"),
        "-A": ("Mostra ficheiro.",
 "nm -A lib.o"),
        "-f": ("Formato.", "nm -f posix lib.o"),
        "--defined-only": ("Apenas definidos.", "nm --defined-only lib.o"),
    })
    add("objdump", "Mostra informação de ficheiros objeto.", "objdump -d programa", {
        "-d": ("Desmonta.", "objdump -d programa"),
        "-D": ("Desmonta tudo.", "objdump -D programa"),
        "-h": ("Mostra secções.", "objdump -h programa"),
        "-t": ("Mostra símbolos.", "objdump -t programa"),
        "-T": ("Símbolos dinâmicos.", "objdump -T programa"),
        "-f": ("Cabeçalho.", "objdump -f programa"),
        "-p": ("Informação privada.", "objdump -p programa"),
        "-s": ("Conteúdo das secções.", "objdump -s programa"),
        "-x": ("Toda a informação.", "objdump -x programa"),
        "-C": ("Desmangling.", "objdump -C -d programa"),
        "-M": ("Sintaxe (intel).", "objdump -M intel -d programa"),
        "-r": ("Mostra relocações.", "objdump -r programa"),
        "-R": ("Relocações dinâmicas.", "objdump -R programa"),
        "-l": ("Mostra linhas.", "objdump -d -l programa"),
        "-S": ("Mistura código e fonte.", "objdump -d -S programa"),
        "--section": ("Secção específica.", "objdump -s -j .data programa"),
        "--disassemble": ("Função específica.", "objdump --disassemble=main programa"),
    })
    add("readelf", "Mostra informação de ficheiros ELF.", "readelf -h programa", {
        "-h": ("Cabeçalho ELF.", "readelf -h programa"),
        "-l": ("Segmentos de programa.", "readelf -l programa"),
        "-S": ("Secções.", "readelf -S programa"),
        "-s": ("Tabela de símbolos.", "readelf -s programa"),
        "-r": ("Relocações.", "readelf -r programa"),
        "-d": ("Secção dinâmica.", "readelf -d programa"),
        "-n": ("Notas.", "readelf -n programa"),
        "-W": ("Formato largo.", "readelf -W -h programa"),
        "-a": ("Todas as informações.", "readelf -a programa"),
        "-e": ("Equivalente a -h -l -S.", "readelf -e programa"),
        "-x": ("Mostra secção.", "readelf -x .data programa"),
        "-p": ("Interpreta strings.", "readelf -p .comment programa"),
        "-L": ("Copia de segurança.", "readelf -L programa"),
        "-V": ("Versão.", "readelf -V programa"),
        "-I": ("Interpreta dinâmico.", "readelf -I programa"),
        "-D": ("Usa tabela dinâmica.", "readelf -D -s programa"),
        "--debug-dump=info": ("Info DWARF.", "readelf --debug-dump=info programa"),
        "--debug-dump=decodedline": ("Linhas decodificadas.", "readelf --debug-dump=decodedline programa"),
    })
    add("ar", "Cria e manipula arquivos estáticos.", "ar rcs lib.a lib.o", {
        "r": ("Substitui/adiciona membros.", "ar r lib.a lib.o"),
        "c": ("Cria arquivo.", "ar rc lib.a lib.o"),
        "s": ("Cria índice.", "ar rcs lib.a lib.o"),
        "t": ("Lista membros.", "ar t lib.a"),
        "x": ("Extrai membros.", "ar x lib.a"),
        "d": ("Elimina membros.", "ar d lib.a lib.o"),
        "p": ("Imprime membro.", "ar p lib.a lib.o"),
        "v": ("Detalhado.", "ar rcsv lib.a lib.o"),
        "q": ("Acrescenta rapidamente.", "ar q lib.a lib.o"),
        "u": ("Atualiza apenas mais recentes.", "ar ru lib.a lib.o"),
        "o": ("Preserva datas originais.", "ar ro lib.a lib.o"),
        "m": ("Move membro.", "ar m lib.a lib.o"),
        "N": ("Vários arquivos.", "ar tN lib.a"),
    })
    add("ranlib", "Gera índice em biblioteca estática.", "ranlib lib.a", {
        "-v": ("Detalhado.", "ranlib -v lib.a"),
        "-t": ("Toca no arquivo mesmo sem mudanças.", "ranlib -t lib.a"),
        "-D": ("Modo determinístico.", "ranlib -D lib.a"),
        "-U": ("Modo não determinístico.", "ranlib -U lib.a"),
    })
    add("strip", "Remove símbolos de binários.", "strip programa", {
        "-s": ("Remove todos os símbolos.", "strip -s programa"),
        "-g": ("Remove símbolos de debug.", "strip -g programa"),
        "-R": ("Remove secção.", "strip -R .comment programa"),
        "-o": ("Saída.", "strip -o programa.limpo programa"),
        "-v": ("Detalhado.", "strip -v programa"),
        "-x": ("Remove símbolos locais.", "strip -x programa"),
        "-X": ("Remove símbolos internos.", "strip -X programa"),
        "-N": ("Remove símbolo específico.", "strip -N simbolo programa"),
        "-K": ("Mantém símbolo.", "strip -K simbolo programa"),
        "-S": ("Remove apenas debug.", "strip -S programa"),
        "-p": ("Preserva datas.", "strip -p programa"),
        "-w": ("Avisos.", "strip -w programa"),
        "--strip-all": ("Equivalente a -s.", "strip --strip-all programa"),
        "--strip-debug": ("Equivalente a -S.", "strip --strip-debug programa"),
        "--strip-unneeded": ("Remove símbolos desnecessários.", "strip --strip-unneeded lib.so"),
        "--keep-symbol": ("Mantém símbolo.", "strip --keep-symbol=main programa"),
        "--remove-section": ("Remove secção.", "strip --remove-section=.note programa"),
    })
    add("gprof", "Analisa perfil de desempenho de programa.", "gprof programa gmon.out", {
        "-b": ("Formato simples.", "gprof -b programa gmon.out"),
        "-p": ("Perfil de funções.", "gprof -p programa gmon.out"),
        "-q": ("Mapa de chamadas.", "gprof -q programa gmon.out"),
        "-C": ("Grafo de chamadas.", "gprof -C programa gmon.out"),
        "-s": ("Resumo.", "gprof -s programa gmon.out"),
        "-f": ("Filtra funções.", "gprof -f main programa gmon.out"),
        "-F": ("Exclui funções.", "gprof -F printf programa gmon.out"),
        "-E": ("Executa comando.", "gprof -E 'foo' programa gmon.out"),
        "-l": ("Lista perfis.", "gprof -l programa gmon.out"),
        "-a": ("Suppressão de dados.", "gprof -a programa gmon.out"),
        "-w": ("Largura.", "gprof -w programa gmon.out"),
        "-L": ("Caminho de bibliotecas.", "gprof -L /usr/lib programa gmon.out"),
    })
    add("valgrind", "Deteta erros de memória e threading.", "valgrind --leak-check=full ./programa", {
        "--tool": ("Ferramenta (memcheck, callgrind, helgrind).", "valgrind --tool=callgrind ./programa"),
        "--leak-check": ("Verificação de fugas.", "valgrind --leak-check=full ./programa"),
        "--show-leak-kinds": ("Tipos de fuga.", "valgrind --leak-check=full --show-leak-kinds=all ./programa"),
        "--track-origins": ("Rastreia origens.", "valgrind --track-origins=yes ./programa"),
        "--error-exitcode": ("Código de saída em erro.", "valgrind --error-exitcode=1 ./programa"),
        "--log-file": ("Ficheiro de log.", "valgrind --log-file=valgrind.log ./programa"),
        "--verbose": ("Detalhado.", "valgrind --verbose ./programa"),
        "--quiet": ("Silencioso.", "valgrind --quiet ./programa"),
        "--num-instrs": ("Número de instruções.", "valgrind --tool=callgrind --dump-instr=yes ./programa"),
        "--separate-threads": ("Separa threads.", "valgrind --separate-threads=yes ./programa"),
        "--read-inline-info": ("Info inline.", "valgrind --read-inline-info=yes ./programa"),
        "--xml": ("Saída XML.", "valgrind --xml=yes --xml-file=out.xml ./programa"),
    })
    add("gdb", "Depurador GNU.", "gdb -q ./programa", {
        "-q": ("Silencioso.", "gdb -q ./programa"),
        "-p": ("Anexar a PID.", "gdb -p 1234"),
        "-batch": ("Modo batch.", "gdb -batch -ex run ./programa"),
        "-ex": ("Executa comando inicial.", "gdb -ex 'break main' -ex run ./programa"),
        "-x": ("Ficheiro de comandos.", "gdb -x comandos.gdb ./programa"),
        "-d": ("Diretório de fontes.", "gdb -d /src ./programa"),
        "-s": ("Ficheiro de símbolos.", "gdb -s simbolos.debug ./programa"),
        "-c": ("Ficheiro core.", "gdb -c core ./programa"),
        "-tui": ("Interface textual.", "gdb -tui ./programa"),
        "-nx": ("Não lê .gdbinit.", "gdb -nx ./programa"),
        "-nq": ("Não imprime banner.", "gdb -nq ./programa"),
        "-cd": ("Diretório de trabalho.", "gdb -cd /tmp ./programa"),
        "-args": ("Argumentos do programa.", "gdb --args ./programa arg1 arg2"),
        "-iex": ("Comando antes de iniciar.", "gdb -iex 'set pagination off' ./programa"),
        "-version": ("Versão.", "gdb --version"),
    })
    add("lldb", "Depurador LLVM.", "lldb ./programa", {
        "-p": ("Anexar a PID.", "lldb -p 1234"),
        "-c": ("Ficheiro core.", "lldb -c core ./programa"),
        "-s": ("Ficheiro de script.", "lldb -s comandos.lldb ./programa"),
        "-o": ("Comando inicial.", "lldb -o 'breakpoint set -n main' ./programa"),
        "-b": ("Modo batch.", "lldb -b -o run ./programa"),
        "--source": ("Fonte.", "lldb --source comandos.lldb ./programa"),
        "--arch": ("Arquitetura.", "lldb --arch x86_64 ./programa"),
        "--env": ("Variável de ambiente.", "lldb --env VAR=valor ./programa"),
        "--version": ("Versão.", "lldb --version"),
    })
    add("perf", "Analisador de desempenho do kernel Linux.", "perf stat ./programa", {
        "stat": ("Estatísticas.", "perf stat -d ./programa"),
        "record": ("Grava amostras.", "perf record -g -F 99 ./programa"),
        "report": ("Relatório.", "perf report --stdio"),
        "top": ("Top de funções.", "perf top -g"),
        "list": ("Lista eventos.", "perf list | head -50"),
        "probe": ("Define probe.", "sudo perf probe -x ./programa funcao"),
        "script": ("Analisa dados.", "perf script -i perf.data"),
        "archive": ("Arquiva dados.", "perf archive"),
        "inject": ("Injeta dados.", "perf inject -i perf.data -o injetado.data"),
        "buildid-cache": ("Cache de build IDs.", "perf buildid-cache list"),
        "bench": ("Benchmarks.", "perf bench sched messaging"),
        "mem": ("Análise de memória.", "perf mem record ./programa"),
        "kmem": ("Memória do kernel.", "sudo perf kmem record"),
        "lock": ("Contenção de locks.", "sudo perf lock record"),
        "timechart": ("Cronograma.", "perf timechart record ./programa"),
        "-e": ("Evento.", "perf stat -e cycles,instructions ./programa"),
        "-g": ("Call graph.", "perf record -g ./programa"),
        "-F": ("Frequência.", "perf record -F 99 ./programa"),
        "-a": ("Todo o sistema.", "sudo perf stat -a sleep 10"),
        "-p": ("PID.", "sudo perf stat -p 1234 sleep 10"),
        "-C": ("CPU.", "sudo perf stat -C 0 sleep 10"),
        "-r": ("Repetições.", "perf stat -r 5 ./programa"),
        "--call-graph": ("Tipo de call graph.", "perf record --call-graph dwarf ./programa"),
    })
    add("bpftrace", "Linguagem de tracing BPF.", "sudo bpftrace -e 'tracepoint:syscalls:sys_enter_openat { print(args->filename); }'", {
        "-e": ("Programa inline.", "sudo bpftrace -e 'kprobe:do_sys_open { printf(\"open: %s\\n\", str(arg1)); }'"),
        "-l": ("Lista sondas.", "bpftrace -l 'tracepoint:syscalls:*'"),
        "-v": ("Detalhado.", "sudo bpftrace -v -e ' BEGIN { printf(\"ola\"); exit(); }'"),
        "-d": ("Modo debug.", "sudo bpftrace -d -e 'BEGIN { exit(); }'"),
        "-D": ("Lista LLVM IR.", "sudo bpftrace -D -e 'BEGIN { exit(); }'"),
        "-o": ("Saída.", "sudo bpftrace -o saida.bt"),
        "-B": ("Modo userspace.", "sudo bpftrace -B -e 'uprobe:/bin/ls:main { printf(\"main\"); }'"),
    })
    add("strace", "Rastreia chamadas de sistema e sinais.", "strace -f -o trace.log ./programa", {
        "-f": ("Segue forks.", "strace -f ./programa"),
        "-ff": ("Ficheiro por processo.", "strace -ff -o trace ./programa"),
        "-p": ("Anexa a PID.", "sudo strace -p 1234"),
        "-e": ("Filtra.", "strace -e trace=file ./programa"),
        "-o": ("Ficheiro de saída.", "strace -o trace.log ./programa"),
        "-c": ("Resumo.", "strace -c ./programa"),
        "-s": ("Tamanho de string.", "strace -s 256 ./programa"),
        "-tt": ("Timestamps.", "strace -tt ./programa"),
        "-T": ("Tempo de cada chamada.", "strace -T ./programa"),
        "-v": ("Detalhado.", "strace -v ./programa"),
        "-xx": ("Strings em hex.", "strace -xx ./programa"),
        "-y": ("Mostra caminhos de fds.", "strace -y ./programa"),
        "-yy": ("Mostra protocolos de sockets.", "strace -yy ./programa"),
        "-q": ("Sem mensagens de attach.", "strace -q -p 1234"),
        "-r": ("Timestamp relativo.", "strace -r ./programa"),
        "-k": ("Stack trace.", "strace -k ./programa"),
        "-P": ("Apenas caminho.", "strace -P /etc/passwd ./programa"),
        "-b": ("Abortar após sinal.", "strace -b SIGINT ./programa"),
        "-I": ("Interruptibilidade.", "strace -I 1 ./programa"),
        "-E": ("Variáveis de ambiente.", "strace -E VAR=valor ./programa"),
        "-u": ("Username.", "sudo strace -u joao ./programa"),
        "-D": ("Sem PTY.", "strace -D ./programa"),
    })
    add("ltrace", "Rastreia chamadas de bibliotecas dinâmicas.", "ltrace -f ./programa", {
        "-f": ("Segue forks.", "ltrace -f ./programa"),
        "-p": ("Anexa a PID.", "sudo ltrace -p 1234"),
        "-e": ("Filtra biblioteca.", "ltrace -e 'malloc+free' ./programa"),
        "-o": ("Ficheiro.", "ltrace -o ltrace.log ./programa"),
        "-c": ("Resumo.", "ltrace -c ./programa"),
        "-s": ("Tamanho de string.", "ltrace -s 256 ./programa"),
        "-n": ("Nível de indentação.", "ltrace -n 4 ./programa"),
        "-r": ("Timestamp relativo.", "ltrace -r ./programa"),
        "-t": ("Timestamp.", "ltrace -t ./programa"),
        "-T": ("Delta de tempo.", "ltrace -T ./programa"),
        "-S": ("Chamadas de sistema.", "ltrace -S ./programa"),
        "-x": ("Símbolo.", "ltrace -x malloc ./programa"),
        "-L": ("Biblioteca.", "ltrace -L libc.so.6 ./programa"),
        "-b": ("Biblioteca.", "ltrace -b libm.so.6 ./programa"),
        "-u": ("Username.", "sudo ltrace -u joao ./programa"),
        "-C": ("Desmangling.", "ltrace -C ./programa"),
    })
    add("time", "Mede tempo de execução.", "/usr/bin/time -v comando", {
        "-p": ("Formato POSIX.", "time -p comando"),
        "-v": ("Detalhado.", "/usr/bin/time -v comando"),
        "-f": ("Formato.", "/usr/bin/time -f '%e s, %M KB' comando"),
        "-o": ("Ficheiro.", "/usr/bin/time -o tempo.txt comando"),
        "-a": ("Acrescenta ao ficheiro.", "/usr/bin/time -a -o tempo.txt comando"),
        "--append": ("Acrescenta.", "/usr/bin/time --append -o tempo.txt comando"),
        "--format": ("Formato.", "/usr/bin/time --format='Tempo: %e' comando"),
        "--output": ("Saída.", "/usr/bin/time --output=tempo.txt comando"),
        "--verbose": ("Verboso.", "/usr/bin/time --verbose comando"),
        "--portability": ("Portável.", "time --portability comando"),
    })
    add("timeout", "Limita tempo de execução de comando.", "timeout 10 comando", {
        "-s": ("Sinal.", "timeout -s INT 10 comando"),
        "-k": ("Kill após tempo.", "timeout -k 5 10 comando"),
        "--signal": ("Sinal.", "timeout --signal=TERM 10 comando"),
        "--kill-after": ("Kill após.", "timeout --kill-after=5 10 comando"),
        "--preserve-status": ("Preserva status.", "timeout --preserve-status 10 comando"),
        "--foreground": ("Sem grupo de processo.", "timeout --foreground 10 comando"),
        "--verbose": ("Verboso.", "timeout --verbose 10 comando"),
        "-d": ("Duração.", "timeout -d 10 comando"),
    })
    add("taskset", "Define afinidade de CPU de um processo.", "taskset -c 0,1 comando", {
        "-c": ("Lista de CPUs.", "taskset -c 0,1 comando"),
        "-p": ("PID existente.", "taskset -cp 0,1 1234"),
        "-a": ("Todas as threads.", "taskset -ap 0,1 1234"),
        "--cpu-list": ("Lista de CPUs.", "taskset --cpu-list 0-3 comando"),
    })
    add("numactl", "Controla política NUMA.", "numactl --cpunodebind=0 comando", {
        "--cpunodebind": ("Liga a CPUs do nó.", "numactl --cpunodebind=0 comando"),
        "--membind": ("Liga memória ao nó.", "numactl --membind=0 comando"),
        "--interleave": ("Intercala memória.", "numactl --interleave=all comando"),
        "--preferred": ("Nó preferido.", "numactl --preferred=0 comando"),
        "--localalloc": ("Alocação local.", "numactl --localalloc comando"),
        "--hardware": ("Mostra hardware.", "numactl --hardware"),
        "--show": ("Mostra política.", "numactl --show"),
        "-H": ("Alias de --hardware.", "numactl -H"),
        "-C": ("CPUs.", "numactl -C 0-3 comando"),
        "-m": ("Mem nodes.", "numactl -m 0 comando"),
    })
    add("cgroups", "Gere grupos de controlo (cgcreate).", "sudo cgcreate -g cpu:/meu_grupo", {
        "cgcreate": ("Cria grupo.", "sudo cgcreate -g cpu,memory:/meu_grupo"),
        "cgdelete": ("Elimina grupo.", "sudo cgdelete -g cpu:/meu_grupo"),
        "cgexec": ("Executa em grupo.", "sudo cgexec -g cpu:/meu_grupo comando"),
        "cgclassify": ("Move processo.", "sudo cgclassify -g cpu:/meu_grupo 1234"),
        "cgset": ("Define parâmetro.", "sudo cgset -r cpu.shares=512 meu_grupo"),
        "cgtop": ("Mostra uso.", "sudo cgtop"),
        "cgget": ("Lê parâmetro.", "cgget -r cpu.shares meu_grupo"),
        "lscgroup": ("Lista grupos.", "lscgroup"),
    })
    add("prlimit", "Define limites de recursos para processo.", "prlimit --nofile=1024:2048 comando", {
        "--nofile": ("Ficheiros abertos.", "prlimit --nofile=1024:2048 comando"),
        "--nproc": ("Processos.", "prlimit --nproc=100 comando"),
        "--as": ("Espaço de endereçamento.", "prlimit --as=1073741824 comando"),
        "--cpu": ("Tempo de CPU.", "prlimit --cpu=60 comando"),
        "--fsize": ("Tamanho de ficheiro.", "prlimit --fsize=1048576 comando"),
        "--stack": ("Stack.", "prlimit --stack=8388608 comando"),
        "--core": ("Core dump.", "prlimit --core=0 comando"),
        "--data": ("Segmento de dados.", "prlimit --data=1048576 comando"),
        "--rss": ("Memória residente.", "prlimit --rss=1048576 comando"),
        "-p": ("PID.", "prlimit -p 1234 --nofile=2048"),
        "--pid": ("PID.", "prlimit --pid=1234 --nofile=2048"),
    })
    add("ulimit", "Controla limites de recursos da shell.", "ulimit -n 1024", {
        "-n": ("Ficheiros abertos.", "ulimit -n 1024"),
        "-u": ("Processos por utilizador.", "ulimit -u 100"),
        "-v": ("Memória virtual.", "ulimit -v 1048576"),
        "-m": ("Memória física.", "ulimit -m 1048576"),
        "-s": ("Stack.", "ulimit -s 8192"),
        "-c": ("Core dump.", "ulimit -c 0"),
        "-f": ("Tamanho de ficheiro.", "ulimit -f 1024"),
        "-t": ("Tempo de CPU.", "ulimit -t 60"),
        "-l": ("Memória bloqueada.", "ulimit -l 64"),
        "-d": ("Segmento de dados.", "ulimit -d 1048576"),
        "-q": ("Mensagens POSIX.", "ulimit -q 10240"),
        "-r": ("Prioridade em tempo real.", "ulimit -r 50"),
        "-H": ("Limite rígido.", "ulimit -Hn"),
        "-S": ("Limite suave.", "ulimit -Sn"),
        "-a": ("Mostra todos.", "ulimit -a"),
    })

    # Base de dados e misc
    add("sqlite3", "Cliente SQLite.", "sqlite3 base.db 'SELECT * FROM tabela;'", {
        "-cmd": ("Executa comando.", "sqlite3 -cmd '.tables' base.db"),
        "-batch": ("Modo batch.", "sqlite3 -batch base.db < script.sql"),
        "-csv": ("Saída CSV.", "sqlite3 -csv base.db 'SELECT * FROM t;'"),
        "-header": ("Mostra cabeçalho.", "sqlite3 -header -column base.db 'SELECT * FROM t;'"),
        "-column": ("Saída em colunas.", "sqlite3 -column base.db 'SELECT * FROM t;'"),
        "-json": ("Saída JSON.", "sqlite3 -json base.db 'SELECT * FROM t;'"),
        "-line": ("Saída por linha.", "sqlite3 -line base.db 'SELECT * FROM t;'"),
        "-list": ("Saída em lista.", "sqlite3 -list base.db 'SELECT * FROM t;'"),
        "-separator": ("Separador.", "sqlite3 -separator ',' base.db 'SELECT * FROM t;'"),
        "-nullvalue": ("Valor para NULL.", "sqlite3 -nullvalue 'N/A' base.db 'SELECT * FROM t;'"),
        "-echo": ("Ecoa comandos.", "sqlite3 -echo base.db < script.sql"),
        "-bail": ("Para no primeiro erro.", "sqlite3 -bail base.db < script.sql"),
        "-readonly": ("Abre só leitura.", "sqlite3 -readonly base.db 'SELECT 1;'"),
        "-interactive": ("Modo interativo.", "sqlite3 -interactive base.db"),
        "-init": ("Ficheiro de inicialização.", "sqlite3 -init config.sql base.db"),
        "-cmd": ("Comando inicial.", "sqlite3 -cmd '.mode json' base.db"),
    })
    add("psql", "Cliente PostgreSQL.", "psql -U user -d base", {
        "-U": ("Utilizador.", "psql -U postgres -d minha_base"),
        "-d": ("Base de dados.", "psql -d minha_base"),
        "-h": ("Host.", "psql -h localhost -U user -d base"),
        "-p": ("Porta.", "psql -p 5433 -U user -d base"),
        "-c": ("Comando SQL.", "psql -U user -d base -c 'SELECT version();'"),
        "-f": ("Ficheiro SQL.", "psql -U user -d base -f script.sql"),
        "-l": ("Lista bases.", "psql -U user -l"),
        "-a": ("Ecoa tudo.", "psql -a -f script.sql"),
        "-q": ("Silencioso.", "psql -q -f script.sql"),
        "-v": ("Variável.", "psql -v nome=valor -f script.sql"),
        "-P": ("Opções de saída.", "psql -P pager=off -c 'SELECT 1;'"),
        "-o": ("Ficheiro de saída.", "psql -o saida.txt -c 'SELECT 1;'"),
        "-A": ("Sem alinhamento.", "psql -A -c 'SELECT 1;'"),
        "-F": ("Separador de campo.", "psql -A -F ',' -c 'SELECT 1;'"),
        "-t": ("Apenas tuplas.", "psql -t -c 'SELECT 1;'"),
        "-X": ("Não lê .psqlrc.", "psql -X -c 'SELECT 1;'"),
        "-w": ("Sem prompt de senha.", "psql -w -c 'SELECT 1;'"),
        "-W": ("Força prompt de senha.", "psql -W -U user -d base"),
        "--version": ("Versão.", "psql --version"),
    })
    add("mysql", "Cliente MySQL/MariaDB.", "mysql -u user -p base", {
        "-u": ("Utilizador.", "mysql -u root -p"),
        "-p": ("Pedir senha.", "mysql -u root -p"),
        "-h": ("Host.", "mysql -h localhost -u user -p"),
        "-P": ("Porta.", "mysql -P 3307 -u user -p"),
        "-D": ("Base de dados.", "mysql -D minha_base -u user -p"),
        "-e": ("Executa comando.", "mysql -u root -e 'SHOW DATABASES;'"),
        "-B": ("Modo batch.", "mysql -B -e 'SELECT 1;'"),
        "-N": ("Sem cabeçalho.", "mysql -N -e 'SELECT 1;'"),
        "-q": ("Rápido.", "mysql -q -e 'SELECT 1;'"),
        "-H": ("HTML.", "mysql -H -e 'SELECT 1;'"),
        "-X": ("XML.", "mysql -X -e 'SELECT 1;'"),
        "-T": ("TSV.", "mysql -T -e 'SELECT 1;'"),
        "-v": ("Verboso.", "mysql -v -e 'SELECT 1;'"),
        "-f": ("Continua após erro.", "mysql -f < script.sql"),
        "--default-character-set": ("Charset.", "mysql --default-character-set=utf8mb4 -u user -p"),
        "--protocol": ("Protocolo.", "mysql --protocol=TCP -u user -p"),
        "--socket": ("Socket.", "mysql --socket=/tmp/mysql.sock -u root"),
    })
    add("mongosh", "Shell do MongoDB.", "mongosh --eval 'db.version()'", {
        "--host": ("Host.", "mongosh --host localhost:27017"),
        "--port": ("Porta.", "mongosh --port 27018"),
        "--username": ("Utilizador.", "mongosh --username user --password"),
        "--password": ("Senha.", "mongosh -u user -p senha"),
        "--authenticationDatabase": ("Base de autenticação.", "mongosh -u user -p --authenticationDatabase admin"),
        "--eval": ("Executa código.", "mongosh --eval 'db.stats()'"),
        "--file": ("Ficheiro de script.", "mongosh --file script.js"),
        "--quiet": ("Silencioso.", "mongosh --quiet"),
        "--verbose": ("Verboso.", "mongosh --verbose"),
        "--norc": ("Não lê .mongoshrc.", "mongosh --norc"),
    })
    add("redis-cli", "Cliente Redis.", "redis-cli ping", {
        "-h": ("Host.", "redis-cli -h 127.0.0.1"),
        "-p": ("Porta.", "redis-cli -p 6380"),
        "-a": ("Senha.",
 "redis-cli -a senha ping"),
        "-n": ("Base de dados.", "redis-cli -n 1"),
        "-c": ("Modo cluster.", "redis-cli -c -h host"),
        "-r": ("Repete comando.", "redis-cli -r 3 ping"),
        "-i": ("Intervalo.", "redis-cli -r 3 -i 1 ping"),
        "-x": ("Lê último argumento da stdin.", "echo valor | redis-cli -x set chave"),
        "-X": ("Lê argumentos da stdin.", "redis-cli -X set < entradas.txt"),
        "--scan": ("Itera chaves.", "redis-cli --scan --pattern 'user:*'"),
        "--raw": ("Saída de bytes bruta.", "redis-cli --raw get chave"),
        "--no-raw": ("Força saída formatada.", "redis-cli --no-raw get chave"),
        "--bigkeys": ("Analisa chaves grandes.", "redis-cli --bigkeys"),
        "--memkeys": ("Analisa uso de memória por chave.", "redis-cli --memkeys"),
        "--hotkeys": ("Analisa chaves quentes.", "redis-cli --hotkeys"),
        "--latency": ("Modo de latência.", "redis-cli --latency"),
        "--stat": ("Estatísticas contínuas.", "redis-cli --stat"),
        "--monitor": ("Mostra comandos em tempo real.", "redis-cli --monitor"),
        "--pipe": ("Modo pipe.", "redis-cli --pipe < comandos.txt"),
        "--rdb": ("Grava RDB remoto.", "redis-cli --rdb dump.rdb"),
        "--replica": ("Configura replicação.", "redis-cli --replica"),
        "--cluster": ("Modo cluster.", "redis-cli --cluster create host1:6379 host2:6379"),
        "--tls": ("Usa TLS.", "redis-cli --tls -h host"),
        "--sni": ("SNI.", "redis-cli --tls --sni nome -h host"),
        "--user": ("Utilizador ACL.", "redis-cli --user joao -a senha"),
        "--pass": ("Senha.", "redis-cli --pass senha ping"),
    })
    add("jq", "Processador de JSON em linha de comando.", "cat data.json | jq '.campo'", {
        ".": ("Identidade/formatar.", "echo '{\"a\":1}' | jq '.'"),
        "-r": ("Saída raw.", "jq -r '.nome' data.json"),
        "-c": ("Compacto.", "jq -c '.' data.json"),
        "-s": ("Slurp (ler tudo como array).", "jq -s '.' *.json"),
        "-n": ("Null input.", "jq -n '{a: 1}'"),
        "-e": ("Exit status baseado no resultado.", "jq -e '.ok' data.json"),
        "-S": ("Ordena chaves.", "jq -S '.' data.json"),
        "--arg": ("Passa variável.", "jq --arg nome value '{nome: $nome}'"),
        "--argjson": ("Passa JSON como variável.", "jq --argjson n 5 '{num: $n}'"),
        "--slurpfile": ("Lê ficheiro como array.", "jq --slurpfile f outro.json '$f'"),
        "--rawfile": ("Lê ficheiro como string.", "jq --rawfile t texto.txt '{texto: $t}'"),
        "-f": ("Ficheiro de programa.", "jq -f programa.jq data.json"),
        "--indent": ("Indentação.", "jq --indent 2 '.' data.json"),
        "-M": ("Sem cores.", "jq -M '.' data.json"),
        "-C": ("Com cores.", "jq -C '.' data.json"),
        "--tab": ("Usa tabs.", "jq --tab '.' data.json"),
        "--stream": ("Parsing em fluxo.", "jq --stream '.' dados.json"),
        "--exit-status": ("Status de saída.", "jq --exit-status '.ok' data.json"),
        "--sort-keys": ("Ordena chaves.", "jq --sort-keys '.' data.json"),
        "-R": ("Input raw.", "jq -R '.' texto.txt"),
        "-a": ("ASCII output.", "jq -a '.' data.json"),
    })
    add("yq", "Processador de YAML/JSON/XML em linha de comando.", "yq '.campo' ficheiro.yaml", {
        ".": ("Identidade.", "yq '.' ficheiro.yaml"),
        "-o": ("Formato de saída.", "yq -o=json '.' ficheiro.yaml"),
        "-I": ("Indentação.", "yq -I=2 '.' ficheiro.yaml"),
        "-i": ("Edita no local.", "yq -i '.campo = \"valor\"' ficheiro.yaml"),
        "-e": ("Exit status.", "yq -e '.campo' ficheiro.yaml"),
        "-n": ("Null input.", "yq -n '{a: 1}'"),
        "-s": ("Slurp.", "yq -s '.' *.yaml"),
        "-r": ("Raw output.", "yq -r '.campo' ficheiro.yaml"),
        "-C": ("Cores.", "yq -C '.' ficheiro.yaml"),
        "-M": ("Sem cores.", "yq -M '.' ficheiro.yaml"),
        "-P": ("Pretty print.", "yq -P '.' ficheiro.yaml"),
        "-p": ("Formato de entrada.", "yq -p=json '.' ficheiro.json"),
        "--arg": ("Variável.", "yq --arg v valor '.a = $v'"),
        "--argjson": ("JSON como variável.", "yq --argjson v 5 '.a = $v'"),
        "-f": ("Ficheiro de programa.", "yq -f programa.yq ficheiro.yaml"),
    })
    add("sshfs", "Monta sistema de ficheiros remoto via SSH.", "sshfs user@host:/remote /mnt", {
        "-p": ("Porta.", "sshfs -p 2222 user@host:/remote /mnt"),
        "-o": ("Opções.", "sshfs -o allow_other user@host:/remote /mnt"),
        "-i": ("Chave privada.", "sshfs -o IdentityFile=~/.ssh/id_ed25519 user@host:/remote /mnt"),
        "-C": ("Compressão.", "sshfs -C user@host:/remote /mnt"),
        "-d": ("Debug.", "sshfs -d user@host:/remote /mnt"),
        "-f": ("Foreground.", "sshfs -f user@host:/remote /mnt"),
        "-s": ("Modo single-thread.", "sshfs -s user@host:/remote /mnt"),
        "--volname": ("Nome do volume.", "sshfs --volname Remoto user@host:/remote /mnt"),
    })
    add("git", "Sistema de controlo de versões distribuído.", "git status", {
        "clone": ("Clona repositório.", "git clone https://github.com/user/repo.git"),
        "init": ("Inicializa repositório.", "git init"),
        "status": ("Estado do repositório.", "git status -s"),
        "add": ("Adiciona ao staging.", "git add ."),
        "commit": ("Grava alterações.", "git commit -m 'mensagem'"),
        "push": ("Envia para remoto.", "git push origin main"),
        "pull": ("Recebe do remoto.", "git pull origin main"),
        "fetch": ("Obtém atualizações.", "git fetch --all"),
        "merge": ("Funde ramos.", "git merge feature"),
        "rebase": ("Reaplica commits.", "git rebase main"),
        "checkout": ("Muda de ramo.", "git checkout feature"),
        "switch": ("Muda de ramo (moderno).", "git switch main"),
        "branch": ("Lista/cria ramos.", "git branch -a"),
        "tag": ("Etiquetas.", "git tag v1.0.0"),
        "log": ("Histórico.", "git log --oneline --graph"),
        "diff": ("Diferenças.", "git diff HEAD~1"),
        "reset": ("Repõe estado.", "git reset --hard HEAD"),
        "revert": ("Reverte commit.", "git revert HEAD"),
        "stash": ("Guarda alterações.", "git stash push -m 'wip'"),
        "clean": ("Remove untracked.", "git clean -fd"),
        "remote": ("Gere remotos.", "git remote -v"),
        "config": ("Configuração.", "git config --global user.name 'Joao'"),
        "show": ("Mostra objeto.", "git show HEAD"),
        "blame": ("Mostra autoria por linha.", "git blame ficheiro.txt"),
        "bisect": ("Procura commit com bug.", "git bisect start"),
        "worktree": ("Gere worktrees.", "git worktree add ../outro branch"),
        "submodule": ("Gere submódulos.", "git submodule update --init --recursive"),
        "cherry-pick": ("Aplica commit específico.", "git cherry-pick abc123"),
        "reflog": ("Histórico de referências.", "git reflog"),
        "-C": ("Diretório.", "git -C /caminho status"),
        "--git-dir": ("Diretório .git.", "git --git-dir=/repo/.git log"),
        "--work-tree": ("Árvore de trabalho.", "git --work-tree=/repo status"),
        "--version": ("Versão.", "git --version"),
    })

    return d
