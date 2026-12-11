"""Comandos Windows (cmd + PowerShell) com argumentos reais."""


def build(entry):
    d = {}
    add = lambda n, desc, ex, args: d.update({n: entry(n, desc, ex, args)})

    add("dir", "Lista ficheiros e pastas (cmd).", "dir /b", {
        "/b": ("Formato simples.", "dir /b"),
        "/s": ("Inclui subpastas.", "dir /s"),
        "/a": ("Mostra ocultos e sistemas.", "dir /a"),
        "/a-d": ("Apenas ficheiros.", "dir /a-d"),
        "/ad": ("Apenas diretórios.", "dir /ad"),
        "/o:n": ("Ordena por nome.", "dir /o:n"),
        "/o:-n": ("Ordem inversa.", "dir /o:-n"),
        "/o:d": ("Ordena por data.", "dir /o:d"),
        "/o:s": ("Ordena por tamanho.", "dir /o:s"),
        "/p": ("Página a página.", "dir /p"),
        "/w": ("Formato largo.", "dir /w"),
        "/q": ("Mostra nomes curtos e longos.", "dir /q"),
        "/x": ("Mostra nomes curtos 8.3.", "dir /x"),
        "/-c": ("Desativa cores.", "dir /-c"),
    })
    add("cd", "Muda diretório (cmd).", "cd C:\\Users", {
        "/d": ("Muda também de unidade.", "cd /d D:\\projetos"),
        "..": ("Sobe um nível.", "cd .."),
        "\\": ("Vai para a raiz da unidade.", "cd \\"),
    })
    add("chdir", "Alias de cd.", "chdir C:\\Windows", {
        "/d": ("Muda de unidade.", "chdir /d D:\\"),
    })
    add("md", "Cria diretório (cmd).", "md nova_pasta", {
        "": ("Cria diretório.", "md pasta"),
    })
    add("mkdir", "Cria diretório (cmd/PowerShell).", "mkdir pasta", {
        "-Force": ("Cria mesmo que exista.", "New-Item -ItemType Directory -Force -Path pasta"),
        "-Path": ("Especifica o caminho.", "mkdir -Path C:\\temp\\nova"),
    })
    add("rd", "Remove diretório (cmd).", "rd pasta", {
        "/s": ("Remove com conteúdo.", "rd /s pasta"),
        "/q": ("Sem confirmação.", "rd /s /q pasta"),
    })
    add("rmdir", "Remove diretório.", "rmdir pasta", {
        "/s": ("Remove com conteúdo.", "rmdir /s pasta"),
        "/q": ("Sem confirmação.", "rmdir /s /q pasta"),
        "-Force": ("Força remoção (PowerShell).", "Remove-Item -Recurse -Force pasta"),
        "-Recurse": ("Recursivo (PowerShell).", "Remove-Item -Recurse pasta"),
    })
    add("copy", "Copia ficheiros (cmd).", "copy origem.txt destino\\", {
        "/y": ("Subrescreve sem perguntar.", "copy /y a.txt b\\"),
        "/-y": ("Pergunta antes de sobrescrever.", "copy /-y a.txt b\\"),
        "/v": ("Verifica após copiar.", "copy /v a.txt b\\"),
        "/b": ("Modo binário.", "copy /b a.bin b.bin"),
        "/z": ("Copy em rede reiniciável.", "copy /z \\\\srv\\share\\a.txt ."),
        "/d": ("Copia apenas dados.", "copy /d a.txt b.txt"),
    })
    add("xcopy", "Copia ficheiros e diretórios (legado).", "xcopy origem destino /E", {
        "/E": ("Copia diretórios e subdiretórios, inclusive vazios.", "xcopy origem destino /E"),
        "/S": ("Copia diretórios não vazios.", "xcopy origem destino /S"),
        "/I": ("Assume destino como diretório.", "xcopy origem destino /I"),
        "/Y": ("Sem confirmação.", "xcopy origem destino /Y"),
        "/-Y": ("Com confirmação.", "xcopy origem destino /-Y"),
        "/H": ("Copia ocultos e sistemas.", "xcopy origem destino /H"),
        "/R": ("Sobrescreve só leitura.", "xcopy origem destino /R"),
        "/K": ("Preserva atributos.", "xcopy origem destino /K"),
        "/D": ("Copia só alterados.", "xcopy origem destino /D"),
        "/EXCLUDE": ("Exclui ficheiros.", "xcopy origem destino /EXCLUDE:lista.txt"),
        "/Q": ("Silencioso.", "xcopy origem destino /Q"),
        "/F": ("Mostra nomes completos.", "xcopy origem destino /F"),
        "/L": ("Mostra o que faria.", "xcopy origem destino /L"),
        "/W": ("Pede tecla antes de começar.", "xcopy origem destino /W"),
    })
    add("robocopy", "Cópia robusta de ficheiros e diretórios.", "robocopy origem destino /E", {
        "/E": ("Inclui subdiretórios, mesmo vazios.", "robocopy C:\\orig D:\\dest /E"),
        "/S": ("Exclui diretórios vazios.", "robocopy C:\\orig D:\\dest /S"),
        "/MIR": ("Espelha (apaga no destino).", "robocopy C:\\orig D:\\dest /MIR"),
        "/MOV": ("Move em vez de copiar.", "robocopy C:\\orig D:\\dest /MOV"),
        "/MOVE": ("Move e apaga origem.", "robocopy C:\\orig D:\\dest /MOVE"),
        "/COPYALL": ("Copia todas as propriedades.", "robocopy C:\\orig D:\\dest /COPYALL"),
        "/DCOPY:DAT": ("Copia dados, atributos e timestamps.", "robocopy C:\\orig D:\\dest /DCOPY:DAT"),
        "/R": ("Número de tentativas.", "robocopy C:\\orig D:\\dest /R:2"),
        "/W": ("Espera entre tentativas.", "robocopy C:\\orig D:\\dest /W:5"),
        "/NFL": ("Não lista ficheiros.", "robocopy C:\\orig D:\\dest /NFL"),
        "/NDL": ("Não lista diretórios.", "robocopy C:\\orig D:\\dest /NDL"),
        "/NP": ("Sem progresso.", "robocopy C:\\orig D:\\dest /NP"),
        "/LOG": ("Ficheiro de log.", "robocopy C:\\orig D:\\dest /LOG:copy.log"),
        "/XF": ("Exclui ficheiros.", "robocopy C:\\orig D:\\dest /XF *.tmp"),
        "/XD": ("Exclui diretórios.", "robocopy C:\\orig D:\\dest /XD temp"),
        "/MINAGE": ("Idade mínima.", "robocopy C:\\orig D:\\dest /MINAGE:7"),
        "/MAXAGE": ("Idade máxima.", "robocopy C:\\orig D:\\dest /MAXAGE:30"),
        "/L": ("Lista sem copiar.", "robocopy C:\\orig D:\\dest /L"),
        "/MT": ("Multithread.", "robocopy C:\\orig D:\\dest /MT:16"),
        "/IPG": ("Intervalo por gigabyte.", "robocopy C:\\orig D:\\dest /IPG:100"),
        "/BYTES": ("Tamanhos em bytes.", "robocopy C:\\orig D:\\dest /BYTES"),
        "/TEE": ("Log também na consola.", "robocopy C:\\orig D:\\dest /LOG:copy.log /TEE"),
    })
    add("move", "Move ficheiros e diretórios.", "move a.txt b\\", {
        "/y": ("Sem confirmação.", "move /y a.txt b\\"),
        "/-y": ("Com confirmação.", "move /-y a.txt b\\"),
    })
    add("ren", "Renomeia ficheiros (cmd).", "ren antigo.txt novo.txt", {})
    add("rename", "Renomeia ficheiros.", "rename antigo.txt novo.txt", {})
    add("del", "Apaga ficheiros (cmd).", "del ficheiro.txt", {
        "/f": ("Força ficheiros só leitura.", "del /f ficheiro.txt"),
        "/q": ("Sem confirmação.", "del /q ficheiro.txt"),
        "/s": ("Apaga em subpastas.", "del /s *.tmp"),
        "/a": ("Por atributo.", "del /a:h ficheiro"),
        "/a-d": ("Apenas ficheiros.", "del /a-d *"),
        "/p": ("Confirma cada ficheiro.", "del /p ficheiro"),
        "/l": ("Para nomes de volume.", "del /l"),
    })
    add("erase", "Alias de del.", "erase ficheiro.txt", {
        "/q": ("Sem confirmação.", "erase /q ficheiro.txt"),
        "/f": ("Força.", "erase /f ficheiro.txt"),
        "/s": ("Recursivo.", "erase /s *.tmp"),
    })
    add("type", "Mostra conteúdo de ficheiro (cmd).", "type ficheiro.txt", {
        "": ("Mostra conteúdo.", "type ficheiro.txt"),
    })
    add("more", "Mostra ficheiro página a página.", "more ficheiro.txt", {
        "+n": ("Começa na linha N.", "more +10 ficheiro.txt"),
        "/c": ("Limpa ecrã entre páginas.", "more /c ficheiro.txt"),
        "/p": ("Expande page breaks.", "more /p ficheiro.txt"),
        "/s": ("Comprime linhas vazias.", "more /s ficheiro.txt"),
        "/e": ("Avança ao fim.", "more /e ficheiro.txt"),
    })
    add("find", "Procura texto em ficheiros (cmd).", "find \"texto\" ficheiro.txt", {
        "/i": ("Ignora maiúsculas.", "find /i \"texto\" ficheiro.txt"),
        "/n": ("Mostra número da linha.", "find /n \"texto\" ficheiro.txt"),
        "/v": ("Linhas que NÃO correspondem.", "find /v \"texto\" ficheiro.txt"),
        "/c": ("Conta correspondências.", "find /c \"texto\" ficheiro.txt"),
        "/s": ("Procura em subpastas.", "find /s \"texto\" *.txt"),
        "/f": ("Lê nomes de ficheiros da stdin.", "dir /b | find /f \"texto\""),
    })
    add("findstr", "Procura texto com expressões regulares (cmd).", "findstr /r \"padrao\" *.txt", {
        "/r": ("Expressão regular.", "findstr /r \"^[0-9]\" ficheiro.txt"),
        "/i": ("Ignora maiúsculas.", "findstr /i \"erro\" *.log"),
        "/s": ("Procura em subpastas.", "findstr /s \"erro\" *.log"),
        "/n": ("Número da linha.", "findstr /n \"erro\" ficheiro.txt"),
        "/c": ("String literal.", "findstr /c:\"erro fatal\" ficheiro.txt"),
        "/l": ("Literal.", "findstr /l \"a.b\" ficheiro.txt"),
        "/v": ("Inverte.", "findstr /v \"erro\" ficheiro.txt"),
        "/w": ("Palavra inteira.", "findstr /w \"erro\" ficheiro.txt"),
        "/x": ("Linha exata.", "findstr /x \"erro\" ficheiro.txt"),
        "/b": ("Início da linha.", "findstr /b \"erro\" ficheiro.txt"),
        "/e": ("Fim da linha.", "findstr /e \"erro\" ficheiro.txt"),
        "/g": ("Ficheiro com padrões.", "findstr /g:padroes.txt ficheiro.txt"),
        "/f": ("Ficheiros da stdin.", "dir /b | findstr /f:\"*.txt\" \"erro\""),
        "/m": ("Mostra só nomes.", "findstr /m \"erro\" *.log"),
        "/d": ("Lista de diretórios.", "findstr /d:dirs.txt \"erro\" *.txt"),
        "/a": ("Atributos de ficheiro.", "findstr /a:0e \"erro\" *.txt"),
        "/p": ("Ignora ficheiros com page breaks.", "findstr /p \"erro\" *.txt"),
        "/off": ("Desliga o /s.", "findstr /off \"erro\" *.txt"),
    })
    add("where", "Localiza executáveis no PATH.", "where python", {
        "/r": ("Procura recursivamente.", "where /r C:\\ *.dll"),
        "/q": ("Sem saída.", "where /q python"),
        "/t": ("Mostra tipo de ficheiro.", "where /t python*"),
        "/f": ("Lista ficheiros.", "where /f *.txt"),
    })
    add("tasklist", "Lista processos em execução.", "tasklist", {
        "/s": ("Computador remoto.", "tasklist /s servidor"),
        "/u": ("Utilizador.", "tasklist /s servidor /u dominio\\user"),
        "/p": ("Senha.", "tasklist /s servidor /u user /p senha"),
        "/fi": ("Filtro.", "tasklist /fi \"IMAGENAME eq nginx.exe\""),
        "/fo": ("Formato (TABLE, CSV, LIST).", "tasklist /fo CSV"),
        "/nh": ("Sem cabeçalho.", "tasklist /nh"),
        "/v": ("Modo detalhado.", "tasklist /v"),
        "/svc": ("Mostra serviços.", "tasklist /svc"),
        "/m": ("Mostra DLLs carregadas.", "tasklist /m kernel32.dll"),
        "/app": ("Mostra app packages.", "tasklist /app"),
    })
    add("taskkill", "Termina processos.", "taskkill /IM notepad.exe", {
        "/im": ("Nome da imagem.", "taskkill /im notepad.exe"),
        "/pid": ("PID.", "taskkill /pid 1234"),
        "/f": ("Força.", "taskkill /f /im notepad.exe"),
        "/t": ("Termina processos filhos.", "taskkill /t /im notepad.exe"),
        "/s": ("Computador remoto.", "taskkill /s servidor /im notepad.exe"),
        "/u": ("Utilizador.", "taskkill /s servidor /u user /p senha /im app.exe"),
        "/p": ("Senha.", "taskkill /s servidor /u user /p senha /im app.exe"),
        "/fi": ("Filtro.", "taskkill /fi \"PID gt 1000\""),
    })
    add("attrib", "Mostra ou altera atributos de ficheiros.", "attrib ficheiro.txt", {
        "+h": ("Adiciona oculto.", "attrib +h ficheiro"),
        "-h": ("Remove oculto.", "attrib -h ficheiro"),
        "+r": ("Adiciona só leitura.", "attrib +r ficheiro"),
        "-r": ("Remove só leitura.", "attrib -r ficheiro"),
        "+s": ("Adiciona sistema.", "attrib +s ficheiro"),
        "-s": ("Remove sistema.", "attrib -s ficheiro"),
        "+a": ("Adiciona arquivo.", "attrib +a ficheiro"),
        "-a": ("Remove arquivo.", "attrib -a ficheiro"),
        "/s": ("Aplica em subpastas.", "attrib +h /s *.txt"),
        "/d": ("Inclui diretórios.", "attrib +h /s /d *"),
        "/l": ("Atributos de ligação simbólica.", "attrib /l link"),
    })
    add("cipher", "Mostra ou altera encriptação de ficheiros (EFS).", "cipher ficheiro.txt", {
        "/e": ("Encripta.", "cipher /e ficheiro"),
        "/d": ("Desencripta.", "cipher /d ficheiro"),
        "/s": ("Em subpastas.", "cipher /e /s:pasta"),
        "/a": ("Mostra nomes de ficheiros.", "cipher /a"),
        "/c": ("Mostra thông tin do certificado.", "cipher /c"),
        "/r": ("Gera recovery agent.", "cipher /r:chave"),
        "/u": ("Atualiza chaves.", "cipher /u"),
        "/w": ("Apaga dados de forma segura.", "cipher /w:pasta"),
        "/k": ("Gera nova chave de recuperção.", "cipher /k"),
        "/x": ("Exporta certificado e chave.", "cipher /x cert.pfx"),
        "/y": ("Exporta certificado EFS.", "cipher /y cert.cer"),
        "/n": ("Não procura usuários de recuperação.", "cipher /n"),
        "/f": ("Força operação.", "cipher /f"),
        "/q": ("Resumo.", "cipher /q"),
    })
    add("icacls", "Mostra ou modifica ACLs de ficheiros.", "icacls ficheiro", {
        "/grant": ("Concede permissão.", "icacls ficheiro /grant user:F"),
        "/deny": ("Nega permissão.", "icacls ficheiro /deny user:(D)"),
        "/remove": ("Remove utilizador.", "icacls ficheiro /remove user"),
        "/setintegritylevel": ("Define nível de integridade.", "icacls ficheiro /setintegritylevel High"),
        "/inheritance:e": ("Habilita herança.", "icacls pasta /inheritance:e"),
        "/inheritance:d": ("Desabilita herança e copia ACEs.", "icacls pasta /inheritance:d"),
        "/inheritance:r": ("Remove ACEs herdados.", "icacls pasta /inheritance:r"),
        "/T": ("Recursivo.", "icacls pasta /grant user:F /T"),
        "/C": ("Continua após erros.", "icacls pasta /grant user:F /T /C"),
        "/L": ("Symlinks.", "icacls link /grant user:F /L"),
        "/Q": ("Silencioso.", "icacls ficheiro /grant user:F /Q"),
        "/verify": ("Verifica ACL.", "icacls ficheiro /verify"),
        "/restore": ("Restaura ACL de ficheiro.", "icacls pasta /restore acl.txt"),
        "/save": ("Guarda ACL.", "icacls pasta /save acl.txt /T"),
        "/reset": ("Repõe herança padrão.", "icacls pasta /reset /T"),
    })
    add("takeown", "Toma posse de ficheiros.", "takeown /f ficheiro", {
        "/f": ("Ficheiro ou pasta.", "takeown /f C:\\pasta"),
        "/r": ("Recursivo.", "takeown /f C:\\pasta /r"),
        "/d": ("Resposta padrão para confirmação.", "takeown /f C:\\pasta /r /d Y"),
        "/a": ("Dá posse ao grupo Administrators.", "takeown /f ficheiro /a"),
        "/u": ("Utilizador.", "takeown /f ficheiro /u dominio\\user"),
        "/p": ("Senha.", "takeown /f ficheiro /u user /p senha"),
        "/s": ("Computador remoto.", "takeown /f ficheiro /s servidor"),
    })
    add("subst", "Associa uma unidade a um caminho.", "subst Z: C:\\pasta", {
        "/p": ("Lista associações.", "subst /p"),
        "/d": ("Remove associação.", "subst /d Z:"),
    })
    add("mklink", "Cria links simbólicos e hardlinks.", "mklink link alvo", {
        "/d": ("Link simbólico de diretório.", "mklink /d link C:\\pasta"),
        "/h": ("Hardlink.", "mklink /h link ficheiro.txt"),
        "/j": ("Junction.", "mklink /j link C:\\pasta"),
    })
    add("schtasks", "Agenda tarefas.", "schtasks /query", {
        "/query": ("Consulta tarefas.", "schtasks /query /fo LIST /v"),
        "/create": ("Cria tarefa.", "schtasks /create /tn Minha /tr notepad.exe /sc daily /st 10:00"),
        "/delete": ("Elimina tarefa.", "schtasks /delete /tn Minha /f"),
        "/run": ("Executa tarefa.", "schtasks /run /tn Minha"),
        "/end": ("Termina tarefa.", "schtasks /end /tn Minha"),
        "/change": ("Altera tarefa.", "schtasks /change /tn Minha /st 12:00"),
        "/tn": ("Nome da tarefa.", "schtasks /query /tn Minha"),
        "/tr": ("Comando.", "schtasks /create /tn T /tr app.exe /sc once /st 10:00"),
        "/sc": ("Agenda.", "schtasks /create /tn T /tr app.exe /sc weekly"),
        "/st": ("Hora de início.", "schtasks /create /tn T /tr app.exe /sc daily /st 08:00"),
        "/sd": ("Data de início.", "schtasks /create /tn T /tr app.exe /sc daily /sd 01/01/2026"),
        "/ed": ("Data de fim.", "schtasks /create /tn T /tr app.exe /sc daily /ed 31/12/2026"),
        "/f": ("Força.", "schtasks /delete /tn Minha /f"),
        "/s": ("Computador remoto.", "schtasks /query /s servidor"),
        "/u": ("Utilizador.", "schtasks /query /s servidor /u user"),
        "/p": ("Senha.", "schtasks /query /s servidor /u user /p senha"),
        "/fo": ("Formato.", "schtasks /query /fo CSV"),
        "/nh": ("Sem cabeçalho.", "schtasks /query /fo CSV /nh"),
        "/v": ("Detalhado.", "schtasks /query /v"),
        "/xml": ("Saída XML.", "schtasks /query /xml /tn Minha"),
        "/rl": ("Nível de privilégio.", "schtasks /create /tn T /tr app.exe /sc daily /rl HIGHEST"),
    })
    add("reg", "Consulta e modifica o registo do Windows.", "reg query HKCU\\Software", {
        "query": ("Consulta chave.", "reg query HKLM\\Software"),
        "add": ("Adiciona valor.", "reg add HKCU\\Software\\Meu /v Nome /t REG_SZ /d Valor"),
        "delete": ("Elimina chave/valor.", "reg delete HKCU\\Software\\Meu /v Nome /f"),
        "copy": ("Copia chave.", "reg copy HKCU\\Software\\A HKCU\\Software\\B /s /f"),
        "save": ("Exporta chave.", "reg save HKLM\\SAM sam.hiv"),
        "restore": ("Restaura chave.", "reg restore HKLM\\SAM sam.hiv"),
        "load": ("Carrega hive.", "reg load HKLM\\Temp C:\\users\\user\\ntuser.dat"),
        "unload": ("Descarrega hive.", "reg unload HKLM\\Temp"),
        "export": ("Exporta .reg.", "reg export HKCU\\Software\\Meu meu.reg"),
        "import": ("Importa .reg.", "reg import meu.reg"),
        "/s": ("Recursivo.", "reg query HKLM\\Software /s"),
        "/f": ("Força.", "reg delete HKCU\\Software\\Meu /f"),
        "/v": ("Valor específico.", "reg query HKCU\\Software\\Meu /v Nome"),
        "/t": ("Tipo.", "reg add HKCU\\Software\\Meu /v N /t REG_DWORD /d 1"),
        "/d": ("Dados.", "reg add HKCU\\Software\\Meu /v N /d Valor"),
        "/k": ("Chave.", "reg query HKLM /k /f Meu /s"),
        "/reg:32": ("Vista 32-bit.", "reg query HKLM\\Software /reg:32"),
        "/reg:64": ("Vista 64-bit.", "reg query HKLM\\Software /reg:64"),
    })
    add("sc", "Gere serviços do Windows.", "sc query", {
        "query": ("Consulta estado.", "sc query nginx"),
        "queryex": ("Consulta estendida.", "sc queryex nginx"),
        "start": ("Inicia serviço.", "sc start nginx"),
        "stop": ("Para serviço.", "sc stop nginx"),
        "pause": ("Pausa serviço.", "sc pause nginx"),
        "continue": ("Continua serviço.", "sc continue nginx"),
        "config": ("Consulta configuração.", "sc qc nginx"),
        "qc": ("Consulta configuração.", "sc qc nginx"),
        "create": ("Cria serviço.", "sc create Meu binPath= C:\\app.exe"),
        "delete": ("Elimina serviço.", "sc delete Meu"),
        "set": ("Altera configuração.", "sc config nginx start= AUTO"),
        "failure": ("Define ações em falha.", "sc failure nginx reset= 30 actions= restart/5000"),
        "sdshow": ("Mostra descritor de segurança.", "sc sdshow nginx"),
        "sdset": ("Define descritor.", "sc sdset nginx D:(A;;CCLCSWRPWPDTLOCRSDRCWDWO;;;SY)"),
        "depends": ("Mostra dependências.", "sc enumdepend nginx"),
        "enum": ("Enumera serviços.", "sc query type= service state= all"),
    })
    add("net", "Comandos de rede e utilizadores (cmd).", "net user", {
        "user": ("Gere utilizadores.", "net user joao"),
        "users": ("Lista utilizadores.", "net user"),
        "localgroup": ("Gere grupos locais.", "net localgroup administradores"),
        "group": ("Gere grupos de domínio.", "net group Domain Admins"),
        "share": ("Gere partilhas.", "net share"),
        "use": ("Liga a partilha.", "net use Z: \\\\servidor\\partilha"),
        "view": ("Lista partilhas de um computador.", "net view \\\\servidor"),
        "start": ("Inicia serviço.", "net start nginx"),
        "stop": ("Para serviço.", "net stop nginx"),
        "pause": ("Pausa serviço.", "net pause nginx"),
        "continue": ("Continua serviço.", "net continue nginx"),
        "statistics": ("Estatísticas de rede.", "net statistics workstation"),
        "config": ("Configuração do servidor.", "net config workstation"),
        "accounts": ("Política de contas.", "net accounts"),
        "time": ("Mostra hora de servidor.", "net time \\\\servidor"),
        "session": ("Gere sessões.", "net session"),
        "file": ("Mostra ficheiros abertos.", "net file"),
        "print": ("Gere impressão.", "net print \\\\servidor\\impressora"),
        "send": ("Envia mensagem.", "net send joao 'Olá'"),
        "help": ("Ajuda.", "net help user"),
    })
    add("netstat", "Mostra conexões e estatísticas de rede.", "netstat -ano", {
        "-a": ("Todas as conexões e portas.", "netstat -a"),
        "-b": ("Executável envolvido.", "netstat -b"),
        "-e": ("Estatísticas de ethernet.", "netstat -e"),
        "-n": ("Endereços numéricos.", "netstat -n"),
        "-o": ("PID.", "netstat -o"),
        "-p": ("Protocolo.", "netstat -p TCP"),
        "-r": ("Tabela de rotas.", "netstat -r"),
        "-s": ("Estatísticas por protocolo.", "netstat -s"),
        "-t": ("Offline/incomplete.", "netstat -t"),
        "-x": ("Socket endpoints.", "netstat -x"),
        "-y": ("Extended TCP info.", "netstat -y"),
        "/?" : ("Ajuda.", "netstat /?"),
        "interval": ("Atualiza a cada N segundos.", "netstat 5"),
    })
    add("ipconfig", "Mostra configuração de rede.", "ipconfig /all", {
        "/all": ("Informação completa.", "ipconfig /all"),
        "/release": ("Liberta IP DHCP.", "ipconfig /release"),
        "/renew": ("Renova IP DHCP.", "ipconfig /renew"),
        "/flushdns": ("Limpa cache DNS.", "ipconfig /flushdns"),
        "/displaydns": ("Mostra cache DNS.", "ipconfig /displaydns"),
        "/registerdns": ("Regista DNS.", "ipconfig /registerdns"),
        "/showclassid": ("Mostra class ID.", "ipconfig /showclassid"),
        "/setclassid": ("Define class ID.", "ipconfig /setclassid * MeuID"),
        "/?" : ("Ajuda.", "ipconfig /?"),
    })
    add("ping", "Testa conectividade.", "ping -n 4 8.8.8.8", {
        "-n": ("Número de pacotes.", "ping -n 4 google.com"),
        "-l": ("Tamanho do buffer.", "ping -l 1000 8.8.8.8"),
        "-w": ("Timeout em ms.", "ping -w 2000 8.8.8.8"),
        "-i": ("TTL.", "ping -i 64 8.8.8.8"),
        "-f": ("Sem fragmentação.", "ping -f -l 1472 8.8.8.8"),
        "-4": ("Força IPv4.", "ping -4 google.com"),
        "-6": ("Força IPv6.", "ping -6 google.com"),
        "-a": ("Resolve nomes.", "ping -a 8.8.8.8"),
        "-j": ("Lista de hosts (loose source route).", "ping -j host1 host2 destino"),
        "-k": ("Lista de hosts (strict source route).", "ping -k host1 destino"),
        "-r": ("Grava rota.", "ping -r 9 8.8.8.8"),
        "-s": ("Timestamp.", "ping -s 4 8.8.8.8"),
        "-t": ("Ping contínuo.", "ping -t 8.8.8.8"),
        "-v": ("TOS.", "ping -v 7 8.8.8.8"),
    })
    add("tracert", "Mostra percurso de pacotes.", "tracert google.com", {
        "-d": ("Não resolve nomes.", "tracert -d google.com"),
        "-h": ("Máximo de saltos.", "tracert -h 15 google.com"),
        "-j": ("Host list (loose source route).", "tracert -j host1 google.com"),
        "-w": ("Timeout.", "tracert -w 2000 google.com"),
        "-4": ("IPv4.", "tracert -4 google.com"),
        "-6": ("IPv6.", "tracert -6 google.com"),
        "-R": ("RTA.", "tracert -R google.com"),
    })
    add("pathping", "Combina ping e tracert com estatísticas.", "pathping google.com", {
        "-n": ("Não resolve.", "pathping -n google.com"),
        "-h": ("Saltos.", "pathping -h 20 google.com"),
        "-w": ("Timeout.", "pathping -w 2000 google.com"),
        "-p": ("Período.", "pathping -p 100 google.com"),
        "-q": ("Consultas.", "pathping -q 10 google.com"),
        "-g": ("Host list.", "pathping -g host1 google.com"),
        "-4": ("IPv4.", "pathping -4 google.com"),
        "-6": ("IPv6.", "pathping -6 google.com"),
    })
    add("nslookup", "Consulta DNS.", "nslookup google.com", {
        "-type": ("Tipo de registo.", "nslookup -type=MX google.com"),
        "-server": ("Servidor DNS.", "nslookup -server=8.8.8.8 google.com"),
        "-debug": ("Debug.", "nslookup -debug google.com"),
        "-timeout": ("Timeout.", "nslookup -timeout=5 google.com"),
        "-retry": ("Tentativas.", "nslookup -retry=2 google.com"),
        "-vc": ("Usa TCP.", "nslookup -vc google.com"),
        "-norecurse": ("Sem recursão.", "nslookup -norecurse google.com"),
    })
    add("systeminfo", "Mostra informação detalhada do sistema.", "systeminfo", {
        "/s": ("Computador remoto.", "systeminfo /s servidor"),
        "/u": ("Utilizador.", "systeminfo /s servidor /u user"),
        "/p": ("Senha.", "systeminfo /s servidor /u user /p senha"),
        "/fo": ("Formato (TABLE, CSV, LIST).", "systeminfo /fo CSV"),
        "/nh": ("Sem cabeçalho.", "systeminfo /fo CSV /nh"),
    })
    add("driverquery", "Lista drivers instalados.", "driverquery", {
        "/v": ("Detalhado.", "driverquery /v"),
        "/fo": ("Formato.", "driverquery /fo CSV"),
        "/nh": ("Sem cabeçalho.", "driverquery /fo CSV /nh"),
        "/s": ("Computador remoto.", "driverquery /s servidor"),
        "/u": ("Utilizador.", "driverquery /s servidor /u user /p senha"),
        "/si": ("Assinatura.", "driverquery /si"),
        "/?": ("Ajuda.", "driverquery /?"),
    })
    add("ver", "Mostra versão do Windows.", "ver", {})
    add("whoami", "Mostra utilizador atual.", "whoami", {
        "/all": ("Informação completa.", "whoami /all"),
        "/user": ("Nome do utilizador.", "whoami /user"),
        "/groups": ("Grupos.", "whoami /groups"),
        "/priv": ("Privilégios.", "whoami /priv"),
        "/f": ("Formato.", "whoami /f"),
        "/upn": ("UPN.", "whoami /upn"),
        "/logonid": ("Logon ID.", "whoami /logonid"),
        "/s": ("Computador remoto.", "whoami /s servidor"),
    })
    add("hostname", "Mostra nome do computador.", "hostname", {})
    add("date", "Mostra/define data (cmd).", "date", {
        "/t": ("Mostra data sem pedir.", "date /t"),
        "data": ("Define data.", "date 01-01-2026"),
    })
    add("time", "Mostra/define hora (cmd).", "time", {
        "/t": ("Mostra hora sem pedir.", "time /t"),
        "hora": ("Define hora.", "time 10:00"),
    })
    add("tree", "Mostra árvore de diretórios.", "tree C:\\", {
        "/f": ("Mostra ficheiros.", "tree /f"),
        "/a": ("Caracteres ASCII.", "tree /a"),
    })
    add("fc", "Compara dois ficheiros.", "fc a.txt b.txt", {
        "/b": ("Binário.", "fc /b a.bin b.bin"),
        "/c": ("Ignora maiúsculas.", "fc /c a.txt b.txt"),
        "/n": ("Número de linha.", "fc /n a.txt b.txt"),
        "/w": ("Comprime espaços.", "fc /w a.txt b.txt"),
        "/l": ("Comparação ASCII.", "fc /l a.txt b.txt"),
        "/u": ("Unicode.", "fc /u a.txt b.txt"),
        "/off": ("Mostra apenas diferenças.", "fc /off a.txt b.txt"),
        "/lb": ("Linhas de buffer.", "fc /lb100 a.txt b.txt"),
    })
    add("comp", "Compara conteúdo de ficheiros.", "comp a.txt b.txt", {
        "/d": ("Hexadecimal.", "comp /d a.bin b.bin"),
        "/l": ("Número de linha.", "comp /l a.txt b.txt"),
        "/n": ("Número de caracteres.", "comp /n=10 a.txt b.txt"),
        "/c": ("Ignora maiúsculas.", "comp /c a.txt b.txt"),
        "/m": ("Número de diferenças.", "comp /m=5 a.txt b.txt"),
        "/s": ("Silencioso.", "comp /s a.txt b.txt"),
    })
    add("sort", "Ordena texto.", "sort ficheiro.txt", {
        "/r": ("Inverso.", "sort /r ficheiro.txt"),
        "/+n": ("Começa no campo N.", "sort /+2 ficheiro.txt"),
        "/m": ("Memória.", "sort /m 4096 ficheiro.txt"),
        "/o": ("Ficheiro de saída.", "sort /o saida.txt ficheiro.txt"),
        "/t": ("Diretório temporário.", "sort /t C:\\temp ficheiro.txt"),
        "/c": ("Code page.", "sort /c 850 ficheiro.txt"),
    })
    add("cmd", "Abre outro interpretador de comandos.", "cmd /c dir", {
        "/c": ("Executa e sai.", "cmd /c dir"),
        "/k": ("Executa e mantém.", "cmd /k dir"),
        "/q": ("Sem eco.", "cmd /q /c dir"),
        "/s": ("Sem eco para strings especiais.", "cmd /s /c \"echo ola\""),
        "/a": ("Desativa extensões.", "cmd /a /c dir"),
        "/e:on": ("Ativa extensões.", "cmd /e:on /c dir"),
        "/e:off": ("Desativa extensões.", "cmd /e:off /c dir"),
        "/f:on": ("Ativa autocompletação.", "cmd /f:on"),
        "/f:off": ("Desativa autocompletação.", "cmd /f:off"),
        "/v:on": ("Expansão variável retardada.", "cmd /v:on /c echo !VAR!"),
        "/v:off": ("Sem expansão retardada.", "cmd /v:off"),
        "/d": ("Desativa AutoRun.", "cmd /d /c dir"),
    })
    add("start", "Inicia aplicação ou abre documento.", "start notepad", {
        "": ("Inicia aplicação.", "start notepad"),
        "/min": ("Inicia minimizado.", "start /min notepad"),
        "/max": ("Inicia maximizado.", "start /max notepad"),
        "/wait": ("Espera terminar.", "start /wait notepad"),
        "/separate": ("Memória separada (16-bit).", "start /separate app.exe"),
        "/shared": ("Memória compartilhada.", "start /shared app.exe"),
        "/low": ("Prioridade baixa.", "start /low app.exe"),
        "/normal": ("Prioridade normal.", "start /normal app.exe"),
        "/high": ("Prioridade alta.", "start /high app.exe"),
        "/realtime": ("Prioridade tempo real.", "start /realtime app.exe"),
        "/affinity": ("Afinidade.", "start /affinity 1 app.exe"),
        "/node": ("Nó NUMA.", "start /node 0 app.exe"),
        "/b": ("Sem nova janela.", "start /b app.exe"),
        "/d": ("Diretório de trabalho.", "start /d C:\\app app.exe"),
        "/machine": ("Computador remoto.", "start /machine:amd64 app.exe"),
    })
    add("set", "Mostra ou define variáveis de ambiente (cmd).", "set VAR=valor", {
        "": ("Lista variáveis.", "set"),
        "/a": ("Avalia expressão.", "set /a x=1+2"),
        "/p": ("Pede entrada ao utilizador.", "set /p nome=Nome: "),
        "VAR=" : ("Define variável.", "set VAR=valor"),
        "VAR": ("Mostra variável.", "set VAR"),
    })
    add("setlocal", "Inicia localização de variáveis.", "setlocal", {
        "EnableDelayedExpansion": ("Ativa expansão retardada.", "setlocal EnableDelayedExpansion"),
        "DisableDelayedExpansion": ("Desativa expansão retardada.", "setlocal DisableDelayedExpansion"),
        "EnableExtensions": ("Ativa extensões.", "setlocal EnableExtensions"),
        "DisableExtensions": ("Desativa extensões.", "setlocal DisableExtensions"),
    })
    add("endlocal", "Termina localização de variáveis.", "endlocal", {})
    add("pause", "Pausa até tecla.", "pause", {})
    add("exit", "Sai da shell ou script.", "exit /b 0", {
        "/b": ("Sai do script atual.", "exit /b 0"),
        "codigo": ("Código de saída.", "exit 1"),
    })
    add("goto", "Vai para etiqueta em batch.", "goto :fim", {
        ":label": ("Etiqueta.", "goto :label"),
        "eof": ("Fim do ficheiro.", "goto :eof"),
    })
    add("call", "Chama outro script ou etiqueta.", "call outro.bat", {
        ":label": ("Chama etiqueta.", "call :label"),
        "/?": ("Ajuda.", "call /?"),
    })
    add("for", "Loop em batch.", "for %f in (*.txt) do echo %f", {
        "%f": ("Variável de loop.", "for %f in (*.txt) do echo %f"),
        "/d": ("Diretórios.", "for /d %d in (*) do echo %d"),
        "/r": ("Recursivo.", "for /r %f in (*.txt) do echo %f"),
        "/l": ("Intervalo numérico.", "for /l %i in (1,1,10) do echo %i"),
        "/f": ("Analisa ficheiro.", "for /f %i in (ficheiro.txt) do echo %i"),
    })
    add("if", "Condicional em batch.", "if exist ficheiro.txt echo sim", {
        "exist": ("Verifica existência.", "if exist ficheiro.txt echo sim"),
        "defined": ("Verifica variável.", "if defined VAR echo sim"),
        "errorlevel": ("Código de erro.", "if errorlevel 1 echo erro"),
        "==": ("Comparação.", "if \"%1\"==\"a\" echo sim"),
        "equ": ("Comparação numérica.", "if 1 equ 1 echo sim"),
        "not": ("Negação.", "if not exist ficheiro echo nao"),
    })
    add("shift", "Desloca argumentos de batch.", "shift", {
        "/n": ("Começa no argumento N.", "shift /2"),
    })
    add("errorlevel", "Verifica código de erro do último comando.", "if errorlevel 1 echo erro", {})
    add("echo", "Mostra texto ou controla eco.", "echo Olá", {
        "off": ("Desliga eco.", "echo off"),
        "on": ("Liga eco.", "echo on"),
        ".": ("Linha vazia.", "echo."),
    })
    add("rem", "Comentário em batch.", "rem comentário", {})
    add("cls", "Limpa o ecrã.", "cls", {})
    add("title", "Define título da janela.", "title Meu Console", {})
    add("color", "Define cores do console.", "color 0a", {})
    add("mode", "Configura console e portas.", "mode con cols=100 lines=30", {
        "con": ("Configura console.", "mode con cols=100 lines=30"),
        "con cp select=": ("Code page.", "mode con cp select=850"),
        "con rate=": ("Taxa de repetição.", "mode con rate=30 delay=1"),
        "com": ("Porta serial.", "mode com1 baud=9600 parity=n data=8 stop=1"),
        "lpt": ("Porta paralela.", "mode lpt1"),
    })
    add("doskey", "Cria macros e edita linha de comando.", "doskey ll=dir /b", {
        "/macros": ("Lista macros.", "doskey /macros"),
        "/history": ("Histórico.", "doskey /history"),
        "/insert": ("Insere texto.", "doskey /insert"),
        "/overstrike": ("Modo substituição.", "doskey /overstrike"),
        "/reinstall": ("Reinstala doskey.", "doskey /reinstall"),
        "/listsize": ("Tamanho do buffer.", "doskey /listsize=100"),
        "/exename": ("Executable.", "doskey /exename=cmd.exe"),
        "/macrofile": ("Ficheiro de macros.", "doskey /macrofile=macros.txt"),
    })
    add("prompt", "Personaliza o prompt de comando.", "prompt $P$G", {})
    add("verify", "Verifica escrita em disco.", "verify on", {
        "on": ("Ativa.", "verify on"),
        "off": ("Desativa.", "verify off"),
    })
    add("volume", "Mostra ou define etiqueta de volume.", "volume C:", {
        "C:": ("Etiqueta.", "volume C:"),
        "C: nome": ("Define etiqueta.", "volume C: DADOS"),
    })
    add("label", "Cria/altera etiqueta de volume.", "label C: DADOS", {})
    add("diskcomp", "Compara dois disquetes.", "diskcomp A: B:", {})
    add("diskcopy", "Copia disquete.", "diskcopy A: B:", {})
    add("format", "Formata disco.", "format E: /FS:NTFS", {
        "/fs": ("Sistema de ficheiros.", "format E: /FS:NTFS"),
        "/q": ("Formato rápido.", "format E: /Q"),
        "/v": ("Etiqueta.", "format E: /V:DADOS"),
        "/x": ("Sem verificação.", "format E: /X"),
        "/a": ("Tamanho de unidade de alocação.", "format E: /A:4096"),
        "/c": ("Compressão.", "format E: /C"),
        "/y": ("Sem confirmação.", "format E: /Y"),
    })
    add("chkdsk", "Verifica e repara disco.", "chkdsk C: /f", {
        "/f": ("Corrige erros.", "chkdsk C: /f"),
        "/r": ("Localiza setores inválidos.", "chkdsk C: /r"),
        "/x": ("Desmonta volume.", "chkdsk C: /x"),
        "/i": ("Verificação leve do índice.", "chkdsk C: /i"),
        "/c": ("Não verifica ciclos.", "chkdsk C: /c"),
        "/l": ("Mostra lista de ficheiros.", "chkdsk C: /l"),
        "/b": ("Reavalia clusters inválidos.", "chkdsk C: /b"),
        "/scanonly": ("Apenas verifica.", "chkdsk C: /scan"),
        "/spotfix": ("Correção pontual.", "chkdsk C: /spotfix"),
        "/perfmon": ("Modo performance.", "chkdsk C: /perfmon"),
        "/force": ("Força desmontagem.", "chkdsk C: /force"),
    })
    add("sfc", "Verifica ficheiros de sistema.", "sfc /scannow", {
        "/scannow": ("Verifica e repara.", "sfc /scannow"),
        "/scanonce": ("Verifica uma vez.", "sfc /scanonce"),
        "/scanboot": ("Verifica no arranque.", "sfc /scanboot"),
        "/revert": ("Reverte última alteração.", "sfc /revert"),
        "/purgecache": ("Limpa cache.", "sfc /purgecache"),
        "/cachesize": ("Tamanho do cache.", "sfc /cachesize=100"),
        "/quiet": ("Sem interface.", "sfc /scannow /quiet"),
        "/nobootwait": ("Não espera reboot.", "sfc /scannow /nobootwait"),
        "/verifyonly": ("Apenas verifica.", "sfc /verifyonly"),
        "/offbootdir": ("Diretório offline.", "sfc /offbootdir=C:\\ /offwindir=C:\\Windows"),
        "/offwindir": ("Windows offline.", "sfc /offwindir=C:\\Windows /offbootdir=C:\\"),
        "/logfile": ("Ficheiro de log.", "sfc /scannow /logfile=C:\\sfc.log"),
    })
    add("dism", "Serviço e gestão de imagens de deployment.", "dism /online /cleanup-image /restorehealth", {
        "/online": ("Imagem em execução.", "dism /online /get-features"),
        "/image": ("Imagem offline.", "dism /image:C:\\mount /get-features"),
        "/get-features": ("Lista funcionalidades.", "dism /online /get-features"),
        "/enable-feature": ("Ativa funcionalidade.", "dism /online /enable-feature /featurename:IIS-WebServer"),
        "/disable-feature": ("Desativa.", "dism /online /disable-feature /featurename:IIS-WebServer"),
        "/get-packages": ("Lista pacotes.", "dism /online /get-packages"),
        "/add-package": ("Adiciona pacote.", "dism /online /add-package /packagepath:pkg.cab"),
        "/remove-package": ("Remove pacote.", "dism /online /remove-package /packagename:name"),
        "/cleanup-image": ("Limpeza.", "dism /online /cleanup-image /analyzecomponentstore"),
        "/restorehealth": ("Repara imagem.", "dism /online /cleanup-image /restorehealth"),
        "/scanhealth": ("Verifica saúde.", "dism /online /cleanup-image /scanhealth"),
        "/startcomponentcleanup": ("Limpa componentes.", "dism /online /cleanup-image /startcomponentcleanup"),
        "/resetbase": ("Reduz component store.", "dism /online /cleanup-image /startcomponentcleanup /resetbase"),
        "/all": ("Todas as funcionalidades.", "dism /online /enable-feature /all /featurename:NetFx3"),
        "/source": ("Fonte.", "dism /online /enable-feature /featurename:NetFx3 /source:D:\\sources\\sxs"),
        "/norestart": ("Sem reinício.", "dism /online /enable-feature /featurename:IIS /norestart"),
        "/quiet": ("Silencioso.", "dism /online /enable-feature /featurename:IIS /quiet"),
        "/logpath": ("Caminho do log.", "dism /online /get-features /logpath:C:\\dism.log"),
        "/format:table": ("Formato tabela.", "dism /online /get-features /format:table"),
        "/english": ("Saída em inglês.", "dism /english /online /get-features"),
    })
    add("bcdedit", "Gere dados de configuração de arranque.", "bcdedit", {
        "/enum": ("Enumera entradas.", "bcdedit /enum all"),
        "/set": ("Define opção.", "bcdedit /set {current} description 'Windows'"),
        "/delete": ("Elimina entrada.", "bcdedit /delete {guid}"),
        "/create": ("Cria entrada.", "bcdedit /create /d 'Windows' /application osloader"),
        "/copy": ("Copia entrada.", "bcdedit /copy {current} /d 'Copia'"),
        "/export": ("Exporta BCD.", "bcdedit /export C:\\bcd.bak"),
        "/import": ("Importa BCD.", "bcdedit /import C:\\bcd.bak"),
        "/deletevalue": ("Elimina opção.", "bcdedit /deletevalue {current} custom"),
        "/displayorder": ("Ordem de apresentação.", "bcdedit /displayorder {guid} /addlast"),
        "/timeout": ("Timeout do menu.", "bcdedit /timeout 10"),
        "/default": ("Entrada padrão.", "bcdedit /default {current}"),
        "/bootsequence": ("Sequência de arranque.", "bcdedit /bootsequence {guid}"),
        "/bootems": ("EMS.", "bcdedit /bootems {default} on"),
        "/bootdebug": ("Debug de arranque.", "bcdedit /bootdebug {default} on"),
        "/dbgsettings": ("Definições de debug.", "bcdedit /dbgsettings serial baudrate:115200 debugport:1"),
        "/increasesequencenumber": ("Aumenta número de sequência.", "bcdedit /increasesequencenumber"),
        "/store": ("Arquivo BCD alternativo.", "bcdedit /store C:\\bcd /enum"),
        "/v": ("Verboso.", "bcdedit /v"),
    })
    add("gpupdate", "Atualiza política de grupo.", "gpupdate /force", {
        "/force": ("Força atualização.", "gpupdate /force"),
        "/target": ("Alvo (computer/user).", "gpupdate /target:computer"),
        "/wait": ("Tempo de espera.", "gpupdate /wait:0"),
        "/logoff": ("Força logoff.", "gpupdate /logoff"),
        "/boot": ("Força reboot.", "gpupdate /boot"),
        "/sync": ("Processamento síncrono.", "gpupdate /sync"),
    })
    add("gpresult", "Mostra política de grupo aplicada.", "gpresult /r", {
        "/r": ("Resumo.", "gpresult /r"),
        "/h": ("Relatório HTML.", "gpresult /h relatorio.html"),
        "/x": ("Relatório XML.", "gpresult /x relatorio.xml"),
        "/s": ("Computador remoto.", "gpresult /s servidor /r"),
        "/u": ("Utilizador.", "gpresult /u user /r"),
        "/p": ("Senha.", "gpresult /s servidor /u user /p senha /r"),
        "/scope": ("Escopo (computer/user).", "gpresult /scope computer /r"),
        "/v": ("Verboso.", "gpresult /v"),
        "/z": ("Versão.", "gpresult /z"),
        "/f": ("Força.", "gpresult /f"),
    })
    add("takeown", "Assume posse de ficheiros.", "takeown /f ficheiro", {
        "/f": ("Ficheiro.", "takeown /f ficheiro"),
        "/r": ("Recursivo.", "takeown /f pasta /r"),
        "/d": ("Resposta padrão.", "takeown /f pasta /r /d Y"),
        "/a": ("Grupo Administrators.", "takeown /f ficheiro /a"),
        "/u": ("Utilizador.", "takeown /f ficheiro /u dominio\\user"),
        "/p": ("Senha.", "takeown /f ficheiro /u user /p senha"),
        "/s": ("Servidor.", "takeown /f ficheiro /s servidor"),
    })

    # PowerShell
    add("Get-ChildItem", "Lista ficheiros e diretórios (PowerShell).", "Get-ChildItem -Force", {
        "-Force": ("Inclui ocultos.", "Get-ChildItem -Force"),
        "-Recurse": ("Recursivo.", "Get-ChildItem -Recurse"),
        "-File": ("Apenas ficheiros.", "Get-ChildItem -File"),
        "-Directory": ("Apenas diretórios.", "Get-ChildItem -Directory"),
        "-Filter": ("Filtra.", "Get-ChildItem -Filter *.txt"),
        "-Include": ("Inclui padrões.", "Get-ChildItem -Include *.txt,*.log"),
        "-Exclude": ("Exclui padrões.", "Get-ChildItem -Exclude *.tmp"),
        "-Path": ("Caminho.", "Get-ChildItem -Path C:\\Windows"),
        "-Name": ("Apenas nomes.", "Get-ChildItem -Name"),
        "-Depth": ("Profundidade.", "Get-ChildItem -Recurse -Depth 2"),
        "-ErrorAction": ("Ação em erro.", "Get-ChildItem -ErrorAction SilentlyContinue"),
        "-Attributes": ("Por atributo.", "Get-ChildItem -Attributes Hidden"),
        "-Hidden": ("Apenas ocultos.", "Get-ChildItem -Hidden"),
        "-Force": ("Força.", "Get-ChildItem -Force"),
        "-LiteralPath": ("Caminho literal (sem curingas).", "Get-ChildItem -LiteralPath 'a[b].txt'"),
        "-Credential": ("Credencial.", "Get-ChildItem -Credential user"),
    })
    add("Get-Content", "Lê conteúdo de ficheiro (PowerShell).", "Get-Content ficheiro.txt", {
        "-Path": ("Caminho.", "Get-Content -Path ficheiro.txt"),
        "-Tail": ("Últimas N linhas.", "Get-Content ficheiro.txt -Tail 10"),
        "-Head": ("Primeiras N linhas.", "Get-Content ficheiro.txt -Head 10"),
        "-Wait": ("Segue alterações.", "Get-Content ficheiro.txt -Wait"),
        "-Encoding": ("Codificação.", "Get-Content ficheiro.txt -Encoding UTF8"),
        "-Raw": ("Lê tudo como string única.", "Get-Content ficheiro.txt -Raw"),
        "-TotalCount": ("Número total de linhas.", "Get-Content ficheiro.txt -TotalCount 5"),
        "-ReadCount": ("Linhas por vez.", "Get-Content ficheiro.txt -ReadCount 100"),
        "-LiteralPath": ("Caminho literal.", "Get-Content -LiteralPath 'a[b].txt'"),
        "-ErrorAction": ("Ação em erro.", "Get-Content ficheiro.txt -ErrorAction SilentlyContinue"),
    })
    add("Set-Content", "Escreve conteúdo em ficheiro.", "Set-Content ficheiro.txt 'texto'", {
        "-Path": ("Caminho.", "Set-Content -Path ficheiro.txt -Value 'texto'"),
        "-Value": ("Conteúdo.", "Set-Content ficheiro.txt -Value 'texto'"),
        "-Encoding": ("Codificação.", "Set-Content ficheiro.txt -Value 'texto' -Encoding UTF8"),
        "-Force": ("Sobrescreve.", "Set-Content ficheiro.txt -Value 'x' -Force"),
        "-NoNewline": ("Sem nova linha.", "Set-Content ficheiro.txt -Value 'x' -NoNewline"),
        "-LiteralPath": ("Caminho literal.", "Set-Content -LiteralPath 'a[b].txt' -Value 'x'"),
        "-PassThru": ("Devolve objeto.", "Set-Content ficheiro.txt -Value 'x' -PassThru"),
    })
    add("Add-Content", "Acrescenta conteúdo a ficheiro.", "Add-Content ficheiro.txt 'texto'", {
        "-Path": ("Caminho.", "Add-Content -Path ficheiro.txt -Value 'texto'"),
        "-Value": ("Conteúdo.", "Add-Content ficheiro.txt -Value 'texto'"),
        "-Encoding": ("Codificação.", "Add-Content ficheiro.txt -Value 'x' -Encoding UTF8"),
        "-Force": ("Força.", "Add-Content ficheiro.txt -Value 'x' -Force"),
        "-NoNewline": ("Sem nova linha.", "Add-Content ficheiro.txt -Value 'x' -NoNewline"),
        "-LiteralPath": ("Caminho literal.", "Add-Content -LiteralPath 'a[b].txt' -Value 'x'"),
    })
    add("New-Item", "Cria ficheiro ou diretório.", "New-Item -ItemType Directory -Path pasta", {
        "-ItemType": ("Tipo (Directory/File).", "New-Item -ItemType File -Path ficheiro.txt"),
        "-Path": ("Caminho.", "New-Item -Path C:\\temp\\nova -ItemType Directory"),
        "-Force": ("Sobrescreve/cria intermediários.", "New-Item -Path a\\b\\c -ItemType Directory -Force"),
        "-Value": ("Conteúdo inicial.", "New-Item -ItemType File -Path f.txt -Value 'conteudo'"),
        "-Name": ("Nome.", "New-Item -ItemType Directory -Name nova"),
    })
    add("Remove-Item", "Remove ficheiro ou diretório.", "Remove-Item ficheiro.txt", {
        "-Path": ("Caminho.", "Remove-Item -Path ficheiro.txt"),
        "-Force": ("Força.", "Remove-Item ficheiro.txt -Force"),
        "-Recurse": ("Recursivo.", "Remove-Item pasta -Recurse -Force"),
        "-LiteralPath": ("Caminho literal.", "Remove-Item -LiteralPath 'a[b].txt'"),
        "-ErrorAction": ("Ação em erro.", "Remove-Item ficheiro.txt -ErrorAction SilentlyContinue"),
        "-WhatIf": ("Simulação.", "Remove-Item pasta -Recurse -WhatIf"),
        "-Confirm": ("Confirmação.", "Remove-Item ficheiro.txt -Confirm"),
        "-Include": ("Inclui padrões.", "Remove-Item * -Include *.tmp"),
        "-Exclude": ("Exclui padrões.", "Remove-Item * -Exclude *.txt"),
    })
    add("Copy-Item", "Copia ficheiro ou diretório.", "Copy-Item a.txt b.txt", {
        "-Path": ("Origem.", "Copy-Item -Path a.txt -Destination b.txt"),
        "-Destination": ("Destino.", "Copy-Item a.txt -Destination C:\\temp"),
        "-Recurse": ("Recursivo.", "Copy-Item pasta -Destination dest -Recurse"),
        "-Force": ("Sobrescreve.", "Copy-Item a.txt b.txt -Force"),
        "-Container": ("Preserva estrutura de diretórios.", "Copy-Item pasta dest -Recurse -Container"),
        "-LiteralPath": ("Caminho literal.", "Copy-Item -LiteralPath 'a[b].txt' -Destination b.txt"),
        "-PassThru": ("Devolve objeto.", "Copy-Item a.txt b.txt -PassThru"),
        "-WhatIf": ("Simulação.", "Copy-Item a.txt b.txt -WhatIf"),
    })
    add("Move-Item", "Move ficheiro ou diretório.", "Move-Item a.txt b.txt", {
        "-Path": ("Origem.", "Move-Item -Path a.txt -Destination b.txt"),
        "-Destination": ("Destino.", "Move-Item a.txt -Destination C:\\temp"),
        "-Force": ("Sobrescreve.", "Move-Item a.txt b.txt -Force"),
        "-LiteralPath": ("Caminho literal.", "Move-Item -LiteralPath 'a[b].txt' b.txt"),
        "-PassThru": ("Devolve objeto.", "Move-Item a.txt b.txt -PassThru"),
        "-WhatIf": ("Simulação.", "Move-Item a.txt b.txt -WhatIf"),
    })
    add("Rename-Item", "Renomeia ficheiro ou diretório.", "Rename-Item antigo.txt novo.txt", {
        "-Path": ("Caminho.", "Rename-Item -Path antigo.txt -NewName novo.txt"),
        "-NewName": ("Novo nome.", "Rename-Item antigo.txt -NewName novo.txt"),
        "-Force": ("Força.", "Rename-Item antigo.txt -NewName novo.txt -Force"),
        "-LiteralPath": ("Caminho literal.", "Rename-Item -LiteralPath 'a[b].txt' -NewName 'c[d].txt'"),
        "-PassThru": ("Devolve objeto.", "Rename-Item a.txt -NewName b.txt -PassThru"),
    })
    add("Get-Process", "Lista processos (PowerShell).", "Get-Process", {
        "-Name": ("Por nome.", "Get-Process -Name notepad"),
        "-Id": ("Por PID.", "Get-Process -Id 1234"),
        "-IncludeUserName": ("Inclui utilizador.", "Get-Process -IncludeUserName"),
        "-Module": ("Módulos carregados.", "Get-Process -Name notepad -Module"),
        "-FileVersionInfo": ("Info de versão.", "Get-Process -Name notepad -FileVersionInfo"),
        "-ComputerName": ("Computador remoto.", "Get-Process -ComputerName servidor"),
        "-ErrorAction": ("Ação em erro.", "Get-Process -Name x -ErrorAction SilentlyContinue"),
    })
    add("Stop-Process", "Termina processos.", "Stop-Process -Name notepad", {
        "-Name": ("Por nome.", "Stop-Process -Name notepad"),
        "-Id": ("Por PID.", "Stop-Process -Id 1234"),
        "-Force": ("Força.", "Stop-Process -Name notepad -Force"),
        "-PassThru": ("Devolve objeto.", "Stop-Process -Id 1234 -PassThru"),
        "-WhatIf": ("Simulação.", "Stop-Process -Id 1234 -WhatIf"),
        "-Confirm": ("Confirmação.", "Stop-Process -Id 1234 -Confirm"),
    })
    add("Start-Process", "Inicia processo.", "Start-Process notepad", {
        "-FilePath": ("Executável.", "Start-Process -FilePath notepad"),
        "-ArgumentList": ("Argumentos.", "Start-Process notepad -ArgumentList 'ficheiro.txt'"),
        "-WorkingDirectory": ("Diretório de trabalho.", "Start-Process notepad -WorkingDirectory C:\\temp"),
        "-Wait": ("Espera terminar.", "Start-Process notepad -Wait"),
        "-PassThru": ("Devolve objeto.", "Start-Process notepad -PassThru"),
        "-NoNewWindow": ("Sem nova janela.", "Start-Process cmd -NoNewWindow"),
        "-RedirectStandardOutput": ("Redireciona stdout.", "Start-Process app -RedirectStandardOutput out.txt"),
        "-RedirectStandardError": ("Redireciona stderr.", "Start-Process app -RedirectStandardError err.txt"),
        "-Verb": ("Ação (RunAs).", "Start-Process app -Verb RunAs"),
        "-Credential": ("Credencial.", "Start-Process app -Credential user"),
        "-WindowStyle": ("Estilo da janela.", "Start-Process app -WindowStyle Hidden"),
    })
    add("Get-Service", "Consulta serviços (PowerShell).", "Get-Service", {
        "-Name": ("Por nome.", "Get-Service -Name wuauserv"),
        "-DisplayName": ("Por nome apresentado.", "Get-Service -DisplayName 'Windows Update'"),
        "-ComputerName": ("Computador remoto.", "Get-Service -ComputerName servidor"),
        "-DependentServices": ("Serviços dependentes.", "Get-Service -Name lanmanworkstation -DependentServices"),
        "-RequiredServices": ("Serviços necessários.", "Get-Service -Name lanmanworkstation -RequiredServices"),
    })
    add("Start-Service", "Inicia serviço.", "Start-Service -Name wuauserv", {
        "-Name": ("Nome.", "Start-Service -Name wuauserv"),
        "-DisplayName": ("Nome apresentado.", "Start-Service -DisplayName 'Windows Update'"),
        "-PassThru": ("Devolve objeto.", "Start-Service wuauserv -PassThru"),
        "-WhatIf": ("Simulação.", "Start-Service wuauserv -WhatIf"),
    })
    add("Stop-Service", "Para serviço.", "Stop-Service -Name wuauserv", {
        "-Name": ("Nome.", "Stop-Service -Name wuauserv"),
        "-Force": ("Força.", "Stop-Service wuauserv -Force"),
        "-PassThru": ("Devolve objeto.", "Stop-Service wuauserv -PassThru"),
        "-NoWait": ("Não espera.", "Stop-Service wuauserv -NoWait"),
        "-WhatIf": ("Simulação.", "Stop-Service wuauserv -WhatIf"),
    })
    add("Restart-Service", "Reinicia serviço.", "Restart-Service -Name wuauserv", {
        "-Name": ("Nome.", "Restart-Service -Name wuauserv"),
        "-Force": ("Força.", "Restart-Service wuauserv -Force"),
        "-PassThru": ("Devolve objeto.", "Restart-Service wuauserv -PassThru"),
        "-WhatIf": ("Simulação.", "Restart-Service wuauserv -WhatIf"),
    })
    add("Set-Service", "Altera configuração de serviço.", "Set-Service wuauserv -StartupType Automatic", {
        "-Name": ("Nome.", "Set-Service -Name wuauserv -StartupType Automatic"),
        "-StartupType": ("Tipo de arranque.", "Set-Service wuauserv -StartupType Disabled"),
        "-DisplayName": ("Nome apresentado.", "Set-Service wuauserv -DisplayName 'Update'"),
        "-Description": ("Descrição.", "Set-Service wuauserv -Description 'Atualizações'"),
        "-Status": ("Estado.", "Set-Service wuauserv -Status Running"),
        "-PassThru": ("Devolve objeto.", "Set-Service wuauserv -StartupType Manual -PassThru"),
    })
    add("Get-ChildItem", "Lista conteúdo de diretório.", "Get-ChildItem", {
        "-Recurse": ("Recursivo.", "Get-ChildItem -Recurse"),
        "-Force": ("Inclui ocultos.", "Get-ChildItem -Force"),
        "-Filter": ("Filtro.", "Get-ChildItem -Filter *.log"),
    })
    add("Select-String", "Procura texto em ficheiros (PowerShell).", "Select-String -Pattern erro *.log", {
        "-Pattern": ("Padrão.", "Select-String -Pattern 'erro' *.log"),
        "-SimpleMatch": ("Literal.", "Select-String -SimpleMatch 'a.b' ficheiro.txt"),
        "-CaseSensitive": ("Sensível a maiúsculas.", "Select-String -CaseSensitive -Pattern 'Erro' *.log"),
        "-Path": ("Caminho.", "Select-String -Path *.log -Pattern 'erro'"),
        "-Context": ("Linhas de contexto.", "Select-String -Pattern erro ficheiro.txt -Context 2,2"),
        "-AllMatches": ("Todas as correspondências na linha.", "Select-String -Pattern a ficheiro.txt -AllMatches"),
        "-NotMatch": ("Inverte.", "Select-String -Pattern erro ficheiro.txt -NotMatch"),
        "-Encoding": ("Codificação.", "Select-String -Pattern erro ficheiro.txt -Encoding UTF8"),
        "-Quiet": ("Booleano.", "Select-String -Pattern erro ficheiro.txt -Quiet"),
        "-List": ("Primeira correspondência por ficheiro.", "Select-String -Pattern erro *.log -List"),
    })
    add("Where-Object", "Filtra objetos no pipeline.", "Get-Process | Where-Object CPU -gt 10", {
        "-Property": ("Propriedade.", "Get-Process | Where-Object -Property CPU -gt 10"),
        "-EQ": ("Igual.", "Get-Process | Where-Object {$_.Name -eq 'notepad'}"),
        "-GT": ("Maior que.", "Get-Process | Where-Object {$_.CPU -gt 10}"),
        "-LT": ("Menor que.", "Get-Process | Where-Object {$_.CPU -lt 10}"),
        "-Like": ("Curinga.", "Get-Process | Where-Object {$_.Name -like 'note*'}"),
        "-Match": ("Regex.", "Get-Process | Where-Object {$_.Name -match 'not|chrome'}"),
        "-In": ("Em lista.", "Get-Process | Where-Object {$_.Name -in @('notepad','chrome')}"),
        "-Contains": ("Contém.", "Get-Process | Where-Object {@('a','b') -contains $_.Name}"),
    })
    add("ForEach-Object", "Executa ação para cada objeto do pipeline.", "Get-Process | ForEach-Object { $_.Name }", {
        "-Process": ("Bloco de script.", "1..5 | ForEach-Object { $_ * 2 }"),
        "-Begin": ("Bloco inicial.", "1..5 | ForEach-Object -Begin {$x=0} -Process {$x+=$_} -End {$x}"),
        "-End": ("Bloco final.", "1..5 | ForEach-Object -Process {} -End {'fim'}"),
        "-MemberName": ("Nome de membro.", "Get-Process | ForEach-Object -MemberName Name"),
        "-InputObject": ("Objeto de entrada.", "ForEach-Object -InputObject 1,2,3 { $_ * 2 }"),
        "-Parallel": ("Paralelo (PS7).", "1..5 | ForEach-Object -Parallel { $_ * 2 }"),
    })
    add("Sort-Object", "Ordena objetos.", "Get-Process | Sort-Object CPU", {
        "-Property": ("Propriedade.", "Get-Process | Sort-Object -Property CPU"),
        "-Descending": ("Decrescente.", "Get-Process | Sort-Object CPU -Descending"),
        "-Unique": ("Remove duplicados.", "Get-ChildItem | Sort-Object Extension -Unique"),
        "-CaseSensitive": ("Sensível a maiúsculas.", "Get-ChildItem | Sort-Object Name -CaseSensitive"),
        "-Culture": ("Cultura.", "Get-ChildItem | Sort-Object Name -Culture pt-PT"),
        "-Top": ("Primeiros N (PS7).", "Get-Process | Sort-Object CPU -Top 5"),
        "-Bottom": ("Últimos N (PS7).", "Get-Process | Sort-Object CPU -Bottom 5"),
    })
    add("Group-Object", "Agrupa objetos.", "Get-ChildItem | Group-Object Extension", {
        "-Property": ("Propriedade.", "Get-Process | Group-Object -Property ProcessName"),
        "-NoElement": ("Sem elementos.", "Get-Process | Group-Object ProcessName -NoElement"),
        "-AsHashtable": ("Hashtable (PS7).", "Get-Process | Group-Object Name -AsHashtable"),
    })
    add("Measure-Object", "Calcula estatísticas de objetos.", "Get-ChildItem | Measure-Object Length -Sum", {
        "-Property": ("Propriedade.", "Get-ChildItem | Measure-Object -Property Length -Sum"),
        "-Sum": ("Soma.", "Get-ChildItem | Measure-Object Length -Sum"),
        "-Average": ("Média.", "Get-ChildItem | Measure-Object Length -Average"),
        "-Minimum": ("Mínimo.", "Get-ChildItem | Measure-Object Length -Minimum"),
        "-Maximum": ("Máximo.", "Get-ChildItem | Measure-Object Length -Maximum"),
        "-Count": ("Contagem.", "Get-ChildItem | Measure-Object"),
        "-Line": ("Linhas de texto.", "Get-Content ficheiro.txt | Measure-Object -Line"),
        "-Word": ("Palavras.", "Get-Content ficheiro.txt | Measure-Object -Word"),
        "-Character": ("Caracteres.", "Get-Content ficheiro.txt | Measure-Object -Character"),
    })
    add("Get-Command", "Lista comandos disponíveis.", "Get-Command", {
        "-Name": ("Por nome.", "Get-Command -Name Get-Process"),
        "-CommandType": ("Tipo.", "Get-Command -CommandType Cmdlet"),
        "-Module": ("Módulo.", "Get-Command -Module Microsoft.PowerShell.Management"),
        "-Syntax": ("Sintaxe.", "Get-Command Get-Process -Syntax"),
        "-ArgumentList": ("Argumentos.", "Get-Command Get-ChildItem -ArgumentList -Force"),
        "-All": ("Todas as versões.", "Get-Command Get-ChildItem -All"),
        "-ShowCommandInfo": ("Info detalhada.", "Get-Command Get-Process -ShowCommandInfo"),
    })
    add("Get-Help", "Mostra ajuda de comandos PowerShell.", "Get-Help Get-Process", {
        "-Detailed": ("Ajuda detalhada.", "Get-Help Get-Process -Detailed"),
        "-Full": ("Ajuda completa.", "Get-Help Get-Process -Full"),
        "-Examples": ("Exemplos.", "Get-Help Get-Process -Examples"),
        "-Parameter": ("Parâmetro.", "Get-Help Get-Process -Parameter Name"),
        "-Online": ("Ajuda online.", "Get-Help Get-Process -Online"),
        "-ShowWindow": ("Janela.", "Get-Help Get-Process -ShowWindow"),
        "-Category": ("Categoria.", "Get-Help -Category Cmdlet"),
        "-Role": ("Papel.", "Get-Help -Role Administrator"),
    })
    add("Get-Member", "Mostra propriedades e métodos de objetos.", "Get-Process | Get-Member", {
        "-MemberType": ("Tipo de membro.", "Get-Process | Get-Member -MemberType Method"),
        "-Name": ("Nome.", "Get-Process | Get-Member -Name CPU"),
        "-Force": ("Inclui membros privados.", "Get-Process | Get-Member -Force"),
        "-Static": ("Membros estáticos.", "[math] | Get-Member -Static"),
        "-InputObject": ("Objeto.", "Get-Member -InputObject (Get-Process)"),
    })
    add("Format-Table", "Formata saída como tabela.", "Get-Process | Format-Table Name,CPU", {
        "-Property": ("Propriedades.", "Get-Process | Format-Table -Property Name,CPU"),
        "-AutoSize": ("Ajusta largura.", "Get-Process | Format-Table Name,CPU -AutoSize"),
        "-Wrap": ("Quebra linhas.", "Get-Process | Format-Table -Wrap"),
        "-GroupBy": ("Agrupa.", "Get-Process | Format-Table -GroupBy ProcessName"),
        "-View": ("Vista.", "Get-Process | Format-Table -View Process"),
        "-HideTableHeaders": ("Sem cabeçalho.", "Get-Process | Format-Table -HideTableHeaders"),
    })
    add("Format-List", "Formata saída como lista.", "Get-Process | Format-List", {
        "-Property": ("Propriedades.", "Get-Process | Format-List -Property Name,CPU"),
        "-Force": ("Todas as propriedades.", "Get-Process | Format-List -Force"),
        "-GroupBy": ("Agrupa.", "Get-Process | Format-List -GroupBy ProcessName"),
        "-View": ("Vista.", "Get-Process | Format-List -View Process"),
    })
    add("ConvertTo-Json", "Converte objetos em JSON.", "Get-Process | ConvertTo-Json", {
        "-Depth": ("Profundidade.", "Get-Process | ConvertTo-Json -Depth 3"),
        "-Compress": ("Compacto.", "Get-Process | ConvertTo-Json -Compress"),
        "-EscapeHandling": ("Escape.", "Get-Process | ConvertTo-Json -EscapeHandling EscapeNonAscii"),
    })
    add("ConvertFrom-Json", "Converte JSON em objetos.", "Get-Content data.json | ConvertFrom-Json", {
        "-AsHashtable": ("Hashtable (PS7).", "Get-Content data.json | ConvertFrom-Json -AsHashtable"),
        "-Depth": ("Profundidade.", "Get-Content data.json | ConvertFrom-Json -Depth 10"),
        "-InputObject": ("String.", "ConvertFrom-Json -InputObject '{\"a\":1}'"),
        "-NoEnumerate": ("Sem enumerar.", "ConvertFrom-Json '[1,2]' -NoEnumerate"),
    })
    add("ConvertTo-Csv", "Converte objetos em CSV.", "Get-Process | ConvertTo-Csv", {
        "-NoTypeInformation": ("Sem tipo.", "Get-Process | ConvertTo-Csv -NoTypeInformation"),
        "-Delimiter": ("Delimitador.", "Get-Process | ConvertTo-Csv -Delimiter ';'"),
        "-QuoteFields": ("Aspas (PS7).", "Get-Process | ConvertTo-Csv -QuoteFields Always"),
        "-UseCulture": ("Delimitador cultural.", "Get-Process | ConvertTo-Csv -UseCulture"),
    })
    add("ConvertFrom-Csv", "Converte CSV em objetos.", "Import-Csv ficheiro.csv", {
        "-Delimiter": ("Delimitador.", "Import-Csv ficheiro.csv -Delimiter ';'"),
        "-Header": ("Cabeçalho.", "Import-Csv ficheiro.csv -Header A,B,C"),
        "-UseCulture": ("Delimitador cultural.", "Import-Csv ficheiro.csv -UseCulture"),
        "-Path": ("Caminho.", "Import-Csv -Path ficheiro.csv"),
    })
    add("Export-Csv", "Exporta objetos para CSV.", "Get-Process | Export-Csv processos.csv", {
        "-Path": ("Caminho.", "Get-Process | Export-Csv -Path processos.csv"),
        "-NoTypeInformation": ("Sem tipo.", "Get-Process | Export-Csv processos.csv -NoTypeInformation"),
        "-Append": ("Acrescenta.", "Get-Process | Export-Csv processos.csv -Append"),
        "-Delimiter": ("Delimitador.", "Get-Process | Export-Csv processos.csv -Delimiter ';'"),
        "-Force": ("Força.", "Get-Process | Export-Csv processos.csv -Force"),
        "-Encoding": ("Codificação.", "Get-Process | Export-Csv processos.csv -Encoding UTF8"),
        "-UseCulture": ("Delimitador cultural.", "Get-Process | Export-Csv processos.csv -UseCulture"),
    })
    add("Import-Csv", "Importa CSV.", "Import-Csv ficheiro.csv", {
        "-Path": ("Caminho.", "Import-Csv -Path ficheiro.csv"),
        "-Delimiter": ("Delimitador.", "Import-Csv ficheiro.csv -Delimiter ';'"),
        "-Header": ("Cabeçalho.", "Import-Csv ficheiro.csv -Header A,B,C"),
        "-Encoding": ("Codificação.", "Import-Csv ficheiro.csv -Encoding UTF8"),
        "-UseCulture": ("Cultural.", "Import-Csv ficheiro.csv -UseCulture"),
    })
    add("Write-Host", "Escreve texto colorido no console.", "Write-Host 'Olá' -ForegroundColor Green", {
        "-ForegroundColor": ("Cor de frente.", "Write-Host 'texto' -ForegroundColor Red"),
        "-BackgroundColor": ("Cor de fundo.", "Write-Host 'texto' -BackgroundColor White"),
        "-NoNewline": ("Sem nova linha.", "Write-Host 'texto' -NoNewline"),
        "-Separator": ("Separador.", "Write-Host a,b,c -Separator '-'"),
        "-Object": ("Objeto.", "Write-Host -Object 'texto'"),
    })
    add("Write-Output", "Escreve objeto no pipeline.", "Write-Output 'texto'", {
        "-InputObject": ("Objeto.", "Write-Output -InputObject 'texto'"),
        "-NoEnumerate": ("Sem enumerar.", "Write-Output -InputObject @(1,2) -NoEnumerate"),
    })
    add("Write-Error", "Escreve erro.", "Write-Error 'falhou'", {
        "-Message": ("Mensagem.", "Write-Error -Message 'falhou'"),
        "-Exception": ("Exceção.", "Write-Error -Exception ([System.Exception]::new('x'))"),
        "-ErrorId": ("ID.", "Write-Error 'falhou' -ErrorId ERRO1"),
        "-Category": ("Categoria.", "Write-Error 'falhou' -Category InvalidArgument"),
        "-TargetObject": ("Objeto alvo.", "Write-Error 'falhou' -TargetObject x"),
        "-ErrorAction": ("Ação.", "Write-Error 'falhou' -ErrorAction Stop"),
    })
    add("Write-Warning", "Escreve aviso.", "Write-Warning 'atenção'", {
        "-Message": ("Mensagem.", "Write-Warning -Message 'atenção'"),
        "-WarningAction": ("Ação.", "Write-Warning 'atenção' -WarningAction SilentlyContinue"),
    })
    add("Write-Verbose", "Escreve mensagem detalhada.", "Write-Verbose 'info'", {
        "-Message": ("Mensagem.", "Write-Verbose -Message 'info'"),
        "-Verbose": ("Força saída.", "Write-Verbose 'info' -Verbose"),
    })
    add("Read-Host", "Lê entrada do utilizador.", "Read-Host 'Nome'", {
        "-Prompt": ("Prompt.", "Read-Host -Prompt 'Nome'"),
        "-AsSecureString": ("Seguro.", "$s = Read-Host 'Senha' -AsSecureString"),
        "-MaskInput": ("Mascara (PS7).", "Read-Host 'Senha' -MaskInput"),
    })
    add("Test-Path", "Verifica se caminho existe.", "Test-Path ficheiro.txt", {
        "-Path": ("Caminho.", "Test-Path -Path ficheiro.txt"),
        "-PathType": ("Tipo.", "Test-Path pasta -PathType Container"),
        "-LiteralPath": ("Literal.", "Test-Path -LiteralPath 'a[b].txt'"),
        "-IsValid": ("Válido (PS7).", "Test-Path 'C:\\<>' -IsValid"),
        "-NewerThan": ("Mais recente.", "Test-Path ficheiro.txt -NewerThan '2026-01-01'"),
        "-OlderThan": ("Mais antigo.", "Test-Path ficheiro.txt -OlderThan (Get-Date)"),
    })
    add("Get-Item", "Obtém item (ficheiro/diretório).", "Get-Item ficheiro.txt", {
        "-Path": ("Caminho.", "Get-Item -Path ficheiro.txt"),
        "-LiteralPath": ("Literal.", "Get-Item -LiteralPath 'a[b].txt'"),
        "-Force": ("Ocultos.", "Get-Itemficheiro -Force"),
    })
    add("Get-ItemProperty", "Lê propriedades de item (registo).", "Get-ItemProperty HKCU:\\Software\\Meu", {
        "-Path": ("Caminho.", "Get-ItemProperty -Path HKCU:\\Software\\Meu"),
        "-Name": ("Nome.", "Get-ItemProperty HKCU:\\Software\\Meu -Name Valor"),
    })
    add("Set-ItemProperty", "Define propriedade de item (registo).", "Set-ItemProperty HKCU:\\Software\\Meu -Name Valor -Value x", {
        "-Path": ("Caminho.", "Set-ItemProperty -Path HKCU:\\Software\\Meu -Name N -Value V"),
        "-Name": ("Nome.", "Set-ItemProperty HKCU:\\Software\\Meu -Name N -Value V"),
        "-Value": ("Valor.", "Set-ItemProperty HKCU:\\Software\\Meu -Name N -Value V"),
        "-Type": ("Tipo.", "Set-ItemProperty HKCU:\\Software\\Meu -Name N -Value 1 -Type DWord"),
        "-Force": ("Força.", "Set-ItemProperty HKCU:\\Software\\Meu -Name N -Value V -Force"),
    })
    add("New-ItemProperty", "Cria propriedade (registo).", "New-ItemProperty HKCU:\\Software\\Meu -Name N -Value V", {
        "-Path": ("Caminho.", "New-ItemProperty -Path HKCU:\\Software\\Meu -Name N -Value V"),
        "-Name": ("Nome.", "New-ItemProperty HKCU:\\Software\\Meu -Name N -Value V"),
        "-Value": ("Valor.", "New-ItemProperty HKCU:\\Software\\Meu -Name N -Value V"),
        "-PropertyType": ("Tipo.", "New-ItemProperty HKCU:\\Software\\Meu -Name N -Value 1 -PropertyType DWord"),
        "-Force": ("Força.", "New-ItemProperty HKCU:\\Software\\Meu -Name N -Value V -Force"),
    })
    add("Remove-ItemProperty", "Remove propriedade (registo).", "Remove-ItemProperty HKCU:\\Software\\Meu -Name N", {
        "-Path": ("Caminho.", "Remove-ItemProperty -Path HKCU:\\Software\\Meu -Name N"),
        "-Name": ("Nome.", "Remove-ItemProperty HKCU:\\Software\\Meu -Name N"),
        "-Force": ("Força.", "Remove-ItemProperty HKCU:\\Software\\Meu -Name N -Force"),
    })
    add("Get-Date", "Obtém data e hora.", "Get-Date", {
        "-Format": ("Formato.", "Get-Date -Format 'yyyy-MM-dd'"),
        "-Date": ("Data.", "Get-Date -Date '2026-01-01'"),
        "-Year": ("Ano.", "Get-Date -Year 2026"),
        "-Month": ("Mês.", "Get-Date -Month 12"),
        "-Day": ("Dia.", "Get-Date -Day 25"),
        "-Hour": ("Hora.", "Get-Date -Hour 10"),
        "-Minute": ("Minuto.", "Get-Date -Minute 30"),
        "-Second": ("Segundo.", "Get-Date -Second 0"),
        "-UFormat": ("Formato Unix.", "Get-Date -UFormat '%Y-%m-%d'"),
        "-AsUTC": ("UTC (PS7).", "Get-Date -AsUTC"),
    })
    add("Start-Sleep", "Aguarda tempo.", "Start-Sleep 5", {
        "-Seconds": ("Segundos.", "Start-Sleep -Seconds 5"),
        "-Milliseconds": ("Milissegundos.", "Start-Sleep -Milliseconds 500"),
        "-Minutes": ("Minutos.", "Start-Sleep -Minutes 1"),
        "-Hours": ("Horas.", "Start-Sleep -Hours 1"),
        "-Duration": ("TimeSpan.", "Start-Sleep -Duration ([timespan]::FromSeconds(5))"),
    })
    add("Get-Random", "Gera número aleatório.", "Get-Random -Maximum 100", {
        "-Minimum": ("Mínimo.", "Get-Random -Minimum 1 -Maximum 100"),
        "-Maximum": ("Máximo.", "Get-Random -Maximum 100"),
        "-Count": ("Quantidade.", "Get-Random -Count 5 -InputObject 1..100"),
        "-Shuffle": ("Embaralha.", "Get-Random -Shuffle -InputObject 1..10"),
        "-SetSeed": ("Semente.", "Get-Random -SetSeed 42"),
        "-InputObject": ("Entrada.", "Get-Random -InputObject @('a','b','c')"),
    })
    add("Measure-Command", "Mede tempo de execução de bloco.", "Measure-Command { Get-Process }", {
        "-Expression": ("Expressão.", "Measure-Command -Expression { Get-Process }"),
        "-InputObject": ("Entrada.", "Measure-Command -InputObject { Get-Process }"),
    })
    add("Invoke-WebRequest", "Faz pedido HTTP.", "Invoke-WebRequest https://example.com", {
        "-Uri": ("URI.", "Invoke-WebRequest -Uri https://example.com"),
        "-Method": ("Método.", "Invoke-WebRequest -Uri https://api -Method POST"),
        "-Body": ("Corpo.", "Invoke-WebRequest -Uri https://api -Body 'a=1' -Method POST"),
        "-Headers": ("Cabeçalhos.", "Invoke-WebRequest -Uri https://api -Headers @{Authorization='Bearer x'}"),
        "-OutFile": ("Ficheiro de saída.", "Invoke-WebRequest -Uri https://example.com/f.zip -OutFile f.zip"),
        "-Credential": ("Credencial.", "Invoke-WebRequest -Uri https://api -Credential user"),
        "-TimeoutSec": ("Timeout.", "Invoke-WebRequest -Uri https://example.com -TimeoutSec 30"),
        "-UseBasicParsing": ("Sem IE parsing.", "Invoke-WebRequest -Uri https://example.com -UseBasicParsing"),
        "-ContentType": ("Tipo de conteúdo.", "Invoke-WebRequest -Uri https://api -ContentType 'application/json' -Body '{}'"),
        "-Proxy": ("Proxy.", "Invoke-WebRequest -Uri https://example.com -Proxy http://proxy:8080"),
        "-SkipCertificateCheck": ("Ignora certificado (PS7).", "Invoke-WebRequest -Uri https://self -SkipCertificateCheck"),
        "-NoProxy": ("Sem proxy (PS7).", "Invoke-WebRequest -Uri https://example.com -NoProxy"),
    })
    add("Invoke-RestMethod", "Faz pedido REST e converte resposta.", "Invoke-RestMethod https://api/exemplo", {
        "-Uri": ("URI.", "Invoke-RestMethod -Uri https://api/exemplo"),
        "-Method": ("Método.", "Invoke-RestMethod -Uri https://api -Method POST"),
        "-Body": ("Corpo.", "Invoke-RestMethod -Uri https://api -Body (@{a=1} | ConvertTo-Json) -Method POST"),
        "-ContentType": ("Tipo.", "Invoke-RestMethod -Uri https://api -ContentType 'application/json'"),
        "-Headers": ("Cabeçalhos.", "Invoke-RestMethod -Uri https://api -Headers @{X-Token='abc'}"),
        "-Credential": ("Credencial.", "Invoke-RestMethod -Uri https://api -Credential user"),
        "-TimeoutSec": ("Timeout.", "Invoke-RestMethod -Uri https://api -TimeoutSec 30"),
        "-SkipCertificateCheck": ("Sem verificação.", "Invoke-RestMethod -Uri https://self -SkipCertificateCheck"),
        "-FollowRelLink": ("Segue links de paginação.", "Invoke-RestMethod -Uri https://api/items -FollowRelLink"),
        "-ResponseHeadersVariable": ("Cabeçalhos (PS7).", "Invoke-RestMethod -Uri https://api -ResponseHeadersVariable h"),
        "-StatusCodeVariable": ("Status (PS7).", "Invoke-RestMethod -Uri https://api -StatusCodeVariable s"),
        "-OutFile": ("Ficheiro.", "Invoke-RestMethod -Uri https://api -OutFile dados.json"),
    })
    add("Test-NetConnection", "Testa ligação de rede (PowerShell).", "Test-NetConnection google.com -Port 80", {
        "-ComputerName": ("Computador.", "Test-NetConnection -ComputerName google.com"),
        "-Port": ("Porta.", "Test-NetConnection -ComputerName google.com -Port 443"),
        "-Ping": ("Apenas ping.", "Test-NetConnection -ComputerName google.com -InformationLevel Quiet"),
        "-TraceRoute": ("Traceroute.", "Test-NetConnection -ComputerName google.com -TraceRoute"),
        "-CommonTCPPort": ("Porta comum.", "Test-NetConnection -ComputerName google.com -CommonTCPPort HTTP"),
        "-InformationLevel": ("Nível.", "Test-NetConnection google.com -InformationLevel Detailed"),
        "-Hops": ("Saltos.", "Test-NetConnection google.com -TraceRoute -Hops 10"),
    })
    add("Get-NetIPAddress", "Mostra endereços IP (PowerShell).", "Get-NetIPAddress", {
        "-AddressFamily": ("Família (IPv4/IPv6).", "Get-NetIPAddress -AddressFamily IPv4"),
        "-InterfaceIndex": ("Índice.", "Get-NetIPAddress -InterfaceIndex 12"),
        "-IPAddress": ("Endereço.", "Get-NetIPAddress -IPAddress 192.168.1.10"),
        "-PrefixLength": ("Prefixo.", "Get-NetIPAddress -PrefixLength 24"),
        "-AddressState": ("Estado.", "Get-NetIPAddress -AddressState Preferred"),
        "-SkipDuplicateAddresses": ("Sem duplicados (PS7).", "Get-NetIPAddress -SkipDuplicateAddresses"),
    })
    add("Get-NetRoute", "Mostra tabela de rotas (PowerShell).", "Get-NetRoute", {
        "-DestinationPrefix": ("Prefixo.", "Get-NetRoute -DestinationPrefix '0.0.0.0/0'"),
        "-InterfaceIndex": ("Índice.", "Get-NetRoute -InterfaceIndex 12"),
        "-NextHop": ("Próximo salto.", "Get-NetRoute -NextHop 192.168.1.1"),
        "-AddressFamily": ("Família.", "Get-NetRoute -AddressFamily IPv4"),
        "-RouteMetric": ("Métrica.", "Get-NetRoute -RouteMetric 10"),
    })
    add("Get-DnsClientCache", "Mostra cache DNS (PowerShell).", "Get-DnsClientCache", {
        "-Entry": ("Entrada.", "Get-DnsClientCache -Entry google.com"),
        "-Type": ("Tipo.", "Get-DnsClientCache -Type A"),
        "-Status": ("Estado.", "Get-DnsClientCache -Status Success"),
    })
    add("Clear-DnsClientCache", "Limpa cache DNS.", "Clear-DnsClientCache", {
        "-CimSession": ("Sessão CIM.", "Clear-DnsClientCache -CimSession servidor"),
        "-ThrottleLimit": ("Limite.", "Clear-DnsClientCache -ThrottleLimit 32"),
        "-AsJob": ("Como job.", "Clear-DnsClientCache -AsJob"),
    })
    add("Resolve-DnsName", "Resolve nomes DNS (PowerShell).", "Resolve-DnsName google.com", {
        "-Name": ("Nome.", "Resolve-DnsName -Name google.com"),
        "-Type": ("Tipo.", "Resolve-DnsName -Name google.com -Type MX"),
        "-Server": ("Servidor.", "Resolve-DnsName -Name google.com -Server 8.8.8.8"),
        "-DnsOnly": ("Apenas DNS.", "Resolve-DnsName -Name google.com -DnsOnly"),
        "-LlmnrOnly": ("Apenas LLMNR.", "Resolve-DnsName -Name host -LlmnrOnly"),
        "-NoHostsFile": ("Sem hosts.", "Resolve-DnsName -Name google.com -NoHostsFile"),
        "-QuickTimeout": ("Timeout curto.", "Resolve-DnsName -Name google.com -QuickTimeout"),
        "-CacheOnly": ("Apenas cache.", "Resolve-DnsName -Name google.com -CacheOnly"),
        "-Detail": ("Detalhado.", "Resolve-DnsName -Name google.com -Detail"),
    })
    add("Get-LocalUser", "Gere utilizadores locais (PowerShell).", "Get-LocalUser", {
        "-Name": ("Por nome.", "Get-LocalUser -Name joao"),
        "-SID": ("Por SID.", "Get-LocalUser -SID S-1-5-21-..."),
        "-Enabled": ("Ativos.", "Get-LocalUser | Where-Object Enabled"),
    })
    add("New-LocalUser", "Cria utilizador local.", "New-LocalUser -Name joao -Password (Read-Host -AsSecureString)", {
        "-Name": ("Nome.", "New-LocalUser -Name joao -NoPassword"),
        "-Password": ("Senha.", "New-LocalUser -Name joao -Password $senha"),
        "-FullName": ("Nome completo.", "New-LocalUser -Name joao -NoPassword -FullName 'Joao Silva'"),
        "-Description": ("Descrição.", "New-LocalUser -Name joao -NoPassword -Description 'Utilizador'"),
        "-AccountExpires": ("Expiração.", "New-LocalUser -Name joao -NoPassword -AccountExpires '2026-12-31'"),
        "-PasswordNeverExpires": ("Senha nunca expira.", "New-LocalUser -Name joao -NoPassword -PasswordNeverExpires"),
        "-UserMayNotChangePassword": ("Não pode mudar senha.", "New-LocalUser -Name joao -NoPassword -UserMayNotChangePassword"),
        "-NoPassword": ("Sem senha.", "New-LocalUser -Name joao -NoPassword"),
        "-Disabled": ("Desativado.", "New-LocalUser -Name joao -NoPassword -Disabled"),
    })
    add("Set-LocalUser", "Altera utilizador local.", "Set-LocalUser -Name joao -Password $senha", {
        "-Name": ("Nome.", "Set-LocalUser -Name joao -Description 'Novo'"),
        "-Password": ("Senha.", "Set-LocalUser -Name joao -Password $senha"),
        "-FullName": ("Nome completo.", "Set-LocalUser -Name joao -FullName 'Joao'"),
        "-Description": ("Descrição.", "Set-LocalUser -Name joao -Description 'Desc'"),
        "-Enabled": ("Ativar.", "Set-LocalUser -Name joao -Enabled $true"),
        "-AccountExpires": ("Expiração.", "Set-LocalUser -Name joao -AccountExpires '2026-12-31'"),
        "-PasswordNeverExpires": ("Senha nunca expira.", "Set-LocalUser -Name joao -PasswordNeverExpires $true"),
        "-UserMayChangePassword": ("Pode mudar senha.", "Set-LocalUser -Name joao -UserMayChangePassword $true"),
    })
    add("Remove-LocalUser", "Remove utilizador local.", "Remove-LocalUser -Name joao", {
        "-Name": ("Nome.", "Remove-LocalUser -Name joao"),
        "-SID": ("SID.", "Remove-LocalUser -SID S-1-5-21-..."),
        "-InputObject": ("Objeto.", "Get-LocalUser joao | Remove-LocalUser"),
        "-Confirm": ("Confirmação.", "Remove-LocalUser joao -Confirm"),
        "-WhatIf": ("Simulação.", "Remove-LocalUser joao -WhatIf"),
    })
    add("Get-LocalGroup", "Lista grupos locais.", "Get-LocalGroup", {
        "-Name": ("Por nome.", "Get-LocalGroup -Name Administradores"),
        "-SID": ("Por SID.", "Get-LocalGroup -SID S-1-5-32-544"),
    })
    add("Add-LocalGroupMember", "Adiciona membro a grupo local.", "Add-LocalGroupMember -Group Administradores -Member joao", {
        "-Group": ("Grupo.", "Add-LocalGroupMember -Group 'Administradores' -Member joao"),
        "-Member": ("Membro.", "Add-LocalGroupMember -Group Users -Member joao"),
        "-SID": ("SID.", "Add-LocalGroupMember -Group Users -Member S-1-5-21-..."),
    })
    add("Remove-LocalGroupMember", "Remove membro de grupo local.", "Remove-LocalGroupMember -Group Users -Member joao", {
        "-Group": ("Grupo.", "Remove-LocalGroupMember -Group Users -Member joao"),
        "-Member": ("Membro.", "Remove-LocalGroupMember -Group Users -Member joao"),
    })
    add("Get-LocalGroupMember", "Lista membros de grupo local.", "Get-LocalGroupMember -Group Administradores", {
        "-Group": ("Grupo.", "Get-LocalGroupMember -Group 'Administradores'"),
        "-SID": ("SID.", "Get-LocalGroupMember -SID S-1-5-32-544"),
    })
    add("Get-EventLog", "Lê event logs (PowerShell 5).", "Get-EventLog -LogName System", {
        "-LogName": ("Nome do log.", "Get-EventLog -LogName Application"),
        "-Newest": ("Mais recentes.", "Get-EventLog -LogName System -Newest 10"),
        "-EntryType": ("Tipo.", "Get-EventLog -LogName System -EntryType Error"),
        "-Source": ("Origem.", "Get-EventLog -LogName System -Source Service Control Manager"),
        "-InstanceId": ("ID.", "Get-EventLog -LogName System -InstanceId 7031"),
        "-UserName": ("Utilizador.", "Get-EventLog -LogName Security -UserName joao"),
        "-ComputerName": ("Computador.", "Get-EventLog -LogName System -ComputerName servidor"),
        "-After": ("Depois.", "Get-EventLog -LogName System -After (Get-Date).AddDays(-1)"),
        "-Before": ("Antes.", "Get-EventLog -LogName System -Before (Get-Date)"),
        "-Message": ("Mensagem.", "Get-EventLog -LogName System -Message *erro*"),
        "-List": ("Lista logs.", "Get-EventLog -List"),
    })
    add("Get-WinEvent", "Lê logs do Event Viewer (PowerShell).", "Get-WinEvent -LogName System", {
        "-LogName": ("Nome.", "Get-WinEvent -LogName System"),
        "-FilterHashtable": ("Filtro.", "Get-WinEvent -FilterHashtable @{LogName='System'; Level=2}"),
        "-FilterXPath": ("XPath.", "Get-WinEvent -FilterXPath '*[System[Level=2]]'"),
        "-FilterXml": ("XML.", "Get-WinEvent -FilterXml (Get-Content query.xml -Raw)"),
        "-MaxEvents": ("Máximo.", "Get-WinEvent -LogName System -MaxEvents 20"),
        "-Oldest": ("Mais antigos primeiro.", "Get-WinEvent -LogName System -Oldest"),
        "-ComputerName": ("Computador.", "Get-WinEvent -LogName System -ComputerName servidor"),
        "-Credential": ("Credencial.", "Get-WinEvent -LogName System -ComputerName servidor -Credential user"),
        "-ListLog": ("Lista logs.", "Get-WinEvent -ListLog *"),
        "-ListProvider": ("Lista providers.", "Get-WinEvent -ListProvider *"),
        "-ProviderName": ("Provider.", "Get-WinEvent -ProviderName 'Microsoft-Windows-Sudo'"),
        "-StartTime": ("Início.", "Get-WinEvent -LogName System -StartTime (Get-Date).AddDays(-1)"),
        "-EndTime": ("Fim.", "Get-WinEvent -LogName System -EndTime (Get-Date)"),
        "-ErrorAction": ("Ação em erro.", "Get-WinEvent -LogName System -ErrorAction SilentlyContinue"),
    })
    add("Clear-EventLog", "Limpa event log.", "Clear-EventLog -LogName System", {
        "-LogName": ("Nome.", "Clear-EventLog -LogName System"),
        "-ComputerName": ("Computador.", "Clear-EventLog -LogName System -ComputerName servidor"),
    })
    add("Limit-EventLog", "Configura tamanho do event log.", "Limit-EventLog -LogName System -MaximumSize 20MB", {
        "-LogName": ("Nome.", "Limit-EventLog -LogName System -MaximumSize 20MB"),
        "-MaximumSize": ("Tamanho máximo.", "Limit-EventLog System -MaximumSize 20MB"),
        "-OverflowAction": ("Ação em overflow.", "Limit-EventLog System -OverflowAction OverwriteOlder"),
        "-RetentionDays": ("Dias de retenção.", "Limit-EventLog System -RetentionDays 7"),
        "-ClearToBackup": ("Limpar para backup.", "Limit-EventLog System -ClearToBackup"),
    })
    add("New-EventLog", "Cria event log personalizado.", "New-EventLog -LogName Meu -Source MeuApp", {
        "-LogName": ("Nome.", "New-EventLog -LogName Meu -Source App"),
        "-Source": ("Origem.", "New-EventLog -LogName Meu -Source App"),
        "-MachineName": ("Máquina.", "New-EventLog -LogName Meu -Source App -MachineName ."),
    })
    add("Remove-EventLog", "Remove event log.", "Remove-EventLog -LogName Meu", {
        "-LogName": ("Nome.", "Remove-EventLog -LogName Meu"),
        "-Source": ("Origem.", "Remove-EventLog -Source App"),
    })
    add("Show-EventLog", "Abre Event Viewer.", "Show-EventLog -LogName System", {
        "-ComputerName": ("Computador.", "Show-EventLog -ComputerName servidor"),
        "-LogName": ("Log.", "Show-EventLog -LogName System"),
    })
    add("Write-EventLog", "Escreve entrada em event log.", "Write-EventLog -LogName Meu -Source App -EntryType Information -EventId 1 -Message 'teste'", {
        "-LogName": ("Log.", "Write-EventLog -LogName Meu -Source App -EntryType Information -EventId 1 -Message 'x'"),
        "-Source": ("Origem.", "Write-EventLog -LogName Meu -Source App -EntryType Error -EventId 2 -Message 'x'"),
        "-EntryType": ("Tipo.", "Write-EventLog Meu App Error 1 'x'"),
        "-EventId": ("ID.", "Write-EventLog Meu App Information 1 'x'"),
        "-Message": ("Mensagem.", "Write-EventLog Meu App Information 1 'x'"),
        "-Category": ("Categoria.", "Write-EventLog Meu App Information 1 'x' -Category 1"),
    })
    add("Get-ComputerInfo", "Mostra informação do computador.", "Get-ComputerInfo", {
        "-Property": ("Propriedades.", "Get-ComputerInfo -Property OsName,OsVersion"),
        "-ComputerName": ("Computador.", "Get-ComputerInfo -ComputerName servidor"),
        "-Credential": ("Credencial.", "Get-ComputerInfo -ComputerName servidor -Credential user"),
    })
    add("Get-CimInstance", "Consulta WMI/CIM.", "Get-CimInstance Win32_OperatingSystem", {
        "-ClassName": ("Classe.", "Get-CimInstance -ClassName Win32_ComputerSystem"),
        "-ComputerName": ("Computador.", "Get-CimInstance Win32_BIOS -ComputerName servidor"),
        "-Filter": ("Filtro WQL.", "Get-CimInstance Win32_Service -Filter \"State='Running'\""),
        "-Query": ("Consulta WQL.", "Get-CimInstance -Query 'SELECT * FROM Win32_Process'"),
        "-Namespace": ("Namespace.", "Get-CimInstance Win32_OperatingSystem -Namespace root/cimv2"),
        "-Credential": ("Credencial.", "Get-CimInstance Win32_BIOS -ComputerName servidor -Credential user"),
        "-Property": ("Propriedades.", "Get-CimInstance Win32_OperatingSystem -Property Caption,Version"),
        "-ResourceUri": ("URI.", "Get-CimInstance -ResourceUri 'http://schemas.microsoft.com/wbem/wsman/1/wmi/root/cimv2/Win32_BIOS'"),
    })
    add("Invoke-CimMethod", "Executa método CIM/WMI.", "Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{CommandLine='notepad.exe'}", {
        "-ClassName": ("Classe.", "Invoke-CimMethod -ClassName Win32_Process -MethodName Create"),
        "-MethodName": ("Método.", "Invoke-CimMethod -ClassName Win32_OperatingSystem -MethodName Reboot"),
        "-Arguments": ("Argumentos.", "Invoke-CimMethod Win32_Process Create -Arguments @{CommandLine='calc.exe'}"),
        "-InputObject": ("Objeto.", "Get-CimInstance Win32_Service -Filter \"Name='wuauserv'\" | Invoke-CimMethod -MethodName StartService"),
        "-ComputerName": ("Computador.", "Invoke-CimMethod Win32_OperatingSystem Reboot -ComputerName servidor"),
        "-Credential": ("Credencial.", "Invoke-CimMethod Win32_BIOS Get -ComputerName servidor -Credential user"),
    })
    add("Get-BitLockerVolume", "Consulta estado BitLocker.", "Get-BitLockerVolume", {
        "-MountPoint": ("Ponto de montagem.", "Get-BitLockerVolume -MountPoint C:"),
        "-ComputerName": ("Computador.", "Get-BitLockerVolume -ComputerName servidor"),
    })
    add("Enable-BitLocker", "Ativa BitLocker.", "Enable-BitLocker -MountPoint C: -PasswordProtector", {
        "-MountPoint": ("Ponto.", "Enable-BitLocker -MountPoint C: -PasswordProtector"),
        "-PasswordProtector": ("Senha.", "Enable-BitLocker C: -PasswordProtector"),
        "-TpmProtector": ("TPM.", "Enable-BitLocker C: -TpmProtector"),
        "-RecoveryKeyProtector": ("Chave de recuperação.", "Enable-BitLocker C: -RecoveryKeyProtector"),
        "-EncryptionMethod": ("Método.", "Enable-BitLocker C: -EncryptionMethod Aes256"),
        "-UsedSpaceOnly": ("Apenas espaço usado.", "Enable-BitLocker C: -UsedSpaceOnly"),
        "-SkipHardwareTest": ("Sem teste de hardware.", "Enable-BitLocker C: -SkipHardwareTest"),
    })
    add("Disable-BitLocker", "Desativa BitLocker.", "Disable-BitLocker -MountPoint C:", {
        "-MountPoint": ("Ponto.", "Disable-BitLocker -MountPoint C:"),
    })
    add("Get-Volume", "Lista volumes.", "Get-Volume", {
        "-DriveLetter": ("Letra.", "Get-Volume -DriveLetter C"),
        "-FileSystem": ("Sistema de ficheiros.", "Get-Volume -FileSystem NTFS"),
        "-HealthStatus": ("Saúde.", "Get-Volume -HealthStatus Healthy"),
        "-ObjectId": ("ID.", "Get-Volume -ObjectId '{...}'"),
        "-UniqueId": ("ID único.", "Get-Volume -UniqueId '...'"),
    })
    add("Get-Partition", "Lista partições.", "Get-Partition -DriveLetter C", {
        "-DriveLetter": ("Letra.", "Get-Partition -DriveLetter C"),
        "-DiskNumber": ("Disco.", "Get-Partition -DiskNumber 0"),
        "-PartitionNumber": ("Partição.", "Get-Partition -DiskNumber 0 -PartitionNumber 1"),
        "-ObjectId": ("ID.", "Get-Partition -ObjectId '{...}'"),
        "-Guid": ("GUID.", "Get-Partition -Guid '{...}'"),
    })
    add("Get-Disk", "Lista discos.", "Get-Disk", {
        "-Number": ("Número.", "Get-Disk -Number 0"),
        "-FriendlyName": ("Nome.", "Get-Disk -FriendlyName '*SSD*'"),
        "-OperationalStatus": ("Estado.", "Get-Disk -OperationalStatus Online"),
        "-ObjectId": ("ID.", "Get-Disk -ObjectId '{...}'"),
        "-UniqueId": ("ID único.", "Get-Disk -UniqueId '...'"),
    })
    add("Initialize-Disk", "Inicializa disco.", "Initialize-Disk -Number 1 -PartitionStyle GPT", {
        "-Number": ("Número.", "Initialize-Disk -Number 1"),
        "-PartitionStyle": ("Estilo.", "Initialize-Disk -Number 1 -PartitionStyle MBR"),
        "-PassThru": ("Devolve objeto.", "Initialize-Disk -Number 1 -PassThru"),
    })
    add("New-Partition", "Cria partição.", "New-Partition -DiskNumber 1 -Size 100GB -DriveLetter E", {
        "-DiskNumber": ("Disco.", "New-Partition -DiskNumber 1 -UseMaximumSize"),
        "-Size": ("Tamanho.", "New-Partition -DiskNumber 1 -Size 50GB"),
        "-UseMaximumSize": ("Todo o espaço.", "New-Partition -DiskNumber 1 -UseMaximumSize"),
        "-DriveLetter": ("Letra.", "New-Partition -DiskNumber 1 -UseMaximumSize -DriveLetter E"),
        "-AssignDriveLetter": ("Atribui letra.", "New-Partition -DiskNumber 1 -UseMaximumSize -AssignDriveLetter"),
        "-MbrType": ("Tipo MBR.", "New-Partition -DiskNumber 1 -UseMaximumSize -MbrType IFS"),
        "-GptType": ("Tipo GPT.", "New-Partition -DiskNumber 1 -UseMaximumSize -GptType '{ebd0a0a2-...}'"),
        "-IsActive": ("Ativa.", "New-Partition -DiskNumber 1 -UseMaximumSize -IsActive"),
    })
    add("Format-Volume", "Formata volume.", "Format-Volume -DriveLetter E -FileSystem NTFS", {
        "-DriveLetter": ("Letra.", "Format-Volume -DriveLetter E"),
        "-FileSystem": ("Sistema.", "Format-Volume -DriveLetter E -FileSystem exFAT"),
        "-NewFileSystemLabel": ("Etiqueta.", "Format-Volume -DriveLetter E -NewFileSystemLabel DADOS"),
        "-AllocationUnitSize": ("Unidade de alocação.", "Format-Volume -DriveLetter E -AllocationUnitSize 4096"),
        "-Confirm": ("Confirmação.", "Format-Volume -DriveLetter E -Confirm:$false"),
        "-Force": ("Força.", "Format-Volume -DriveLetter E -Force"),
        "-Full": ("Formato completo.", "Format-Volume -DriveLetter E -Full"),
    })
    add("Repair-Volume", "Repara volume.", "Repair-Volume -DriveLetter C -Scan", {
        "-DriveLetter": ("Letra.", "Repair-Volume -DriveLetter C -Scan"),
        "-Scan": ("Verifica.", "Repair-Volume C -Scan"),
        "-SpotFix": ("Correção pontual.", "Repair-Volume C -SpotFix"),
        "-OfflineScanAndFix": ("Offline.", "Repair-Volume C -OfflineScanAndFix"),
        "-FullScanAndFix": ("Completo.", "Repair-Volume C -FullScanAndFix"),
    })
    add("Optimize-Volume", "Otimiza volume (desfragmentação).", "Optimize-Volume -DriveLetter C", {
        "-DriveLetter": ("Letra.", "Optimize-Volume -DriveLetter C"),
        "-Analyze": ("Analisa.", "Optimize-Volume C -Analyze"),
        "-Defrag": ("Desfragmenta.", "Optimize-Volume C -Defrag"),
        "-Retrim": ("Retrim.", "Optimize-Volume C -Retrim"),
        "-TierOptimize": ("Otimiza camadas.", "Optimize-Volume C -TierOptimize"),
        "-ReTrim": ("Retrim.", "Optimize-Volume C -ReTrim"),
        "-NormalPriority": ("Prioridade normal.", "Optimize-Volume C -NormalPriority"),
        "-LowPriority": ("Prioridade baixa.", "Optimize-Volume C -LowPriority"),
        "-Verbose": ("Detalhado.", "Optimize-Volume C -Verbose"),
    })
    add("Get-PSDrive", "Lista unidades PowerShell.", "Get-PSDrive", {
        "-PSProvider": ("Provider.", "Get-PSDrive -PSProvider FileSystem"),
        "-Name": ("Nome.", "Get-PSDrive -Name C"),
        "-Scope": ("Escopo.", "Get-PSDrive -Scope Global"),
    })
    add("New-PSDrive", "Cria unidade PowerShell.", "New-PSDrive -Name Z -PSProvider FileSystem -Root C:\\pasta", {
        "-Name": ("Nome.", "New-PSDrive -Name Z -PSProvider FileSystem -Root C:\\pasta"),
        "-PSProvider": ("Provider.", "New-PSDrive -Name Z -PSProvider FileSystem -Root \\\\srv\\share"),
        "-Root": ("Raiz.", "New-PSDrive -Name Z -Root C:\\pasta -PSProvider FileSystem"),
        "-Persist": ("Persistente.", "New-PSDrive -Name Z -PSProvider FileSystem -Root C:\\pasta -Persist"),
        "-Scope": ("Escopo.", "New-PSDrive -Name Z -PSProvider FileSystem -Root C:\\pasta -Scope Global"),
        "-Credential": ("Credencial.", "New-PSDrive -Name Z -PSProvider FileSystem -Root \\\\srv\\share -Credential user"),
    })
    add("Remove-PSDrive", "Remove unidade PowerShell.", "Remove-PSDrive -Name Z", {
        "-Name": ("Nome.", "Remove-PSDrive -Name Z"),
        "-PSProvider": ("Provider.", "Remove-PSDrive -Name Z -PSProvider FileSystem"),
        "-Force": ("Força.", "Remove-PSDrive Z -Force"),
        "-Scope": ("Escopo.", "Remove-PSDrive Z -Scope Global"),
    })

    # Ferramentas no Windows
    add("winget", "Gestor de pacotes do Windows.", "winget install 7zip", {
        "install": ("Instala pacote.", "winget install Google.Chrome"),
        "uninstall": ("Desinstala.", "winget uninstall Google.Chrome"),
        "upgrade": ("Atualiza.", "winget upgrade --all"),
        "list": ("Lista instalados.", "winget list"),
        "search": ("Pesquisa.", "winget search firefox"),
        "show": ("Mostra detalhes.", "winget show Google.Chrome"),
        "source": ("Gere fontes.", "winget source list"),
        "--id": ("ID exato.", "winget install --id Google.Chrome"),
        "--name": ("Nome.", "winget search --name Chrome"),
        "--exact": ("Correspondência exata.", "winget show --exact Google.Chrome"),
        "--version": ("Versão.", "winget install Google.Chrome --version 120.0"),
        "--silent": ("Instalação silenciosa.", "winget install 7zip --silent"),
        "--accept-source-agreements": ("Aceita fontes.", "winget install 7zip --accept-source-agreements"),
        "--accept-package-agreements": ("Aceita pacotes.", "winget install 7zip --accept-package-agreements"),
        "--scope": ("Escopo (user/machine).", "winget install 7zip --scope user"),
        "--disable-interactivity": ("Sem interação.", "winget install 7zip --disable-interactivity"),
        "--override": ("Argumentos personalizados.", "winget install Foo --override '/S'"),
        "--dependency": ("Dependências.", "winget install Foo --dependency source"),
        "--files": ("Mostra ficheiros.", "winget show Google.Chrome --files"),
        "--versions": ("Lista versões.", "winget show Google.Chrome --versions"),
        "--enable-features": ("Funcionalidades.", "winget --enable-features Experimental"),
        "--logs": ("Logs.", "winget install 7zip --logs C:\\logs"),
        "--custom": ("Fonte personalizada.", "winget search --custom minhas-fontes"),
        "--header": ("Cabeçalho HTTP.", "winget search --header 'X-Key:value' foo"),
    })
    add("choco", "Chocolatey - gestor de pacotes.", "choco install 7zip", {
        "install": ("Instala.", "choco install googlechrome -y"),
        "uninstall": ("Desinstala.", "choco uninstall googlechrome -y"),
        "upgrade": ("Atualiza.", "choco upgrade all -y"),
        "list": ("Lista instalados.", "choco list --local-only"),
        "search": ("Pesquisa.", "choco search firefox"),
        "info": ("Info.", "choco info googlechrome"),
        "source": ("Fontes.", "choco source list"),
        "outdated": ("Desatualizados.", "choco outdated"),
        " pin": ("Fixa versão.", "choco pin add -n=googlechrome"),
        "unpin": ("Desafixa.", "choco pin remove -n=googlechrome"),
        "-y": ("Assume sim.", "choco install 7zip -y"),
        "--version": ("Versão.", "choco install 7zip --version=19.0"),
        "--params": ("Parâmetros.", "choco install foo --params '/S'"),
        "--force": ("Força.", "choco install 7zip --force"),
        "--pre": ("Pré-lançamento.", "choco install foo --pre"),
        "--exact": ("Exato.", "choco install 7zip --exact"),
        "--ignore-dependencies": ("Sem dependências.", "choco install foo --ignore-dependencies"),
        "--limit-output": ("Saída limitada.", "choco list --limit-output"),
        "--no-progress": ("Sem progresso.", "choco install 7zip --no-progress"),
        "--debug": ("Debug.", "choco install 7zip --debug"),
        "--verbose": ("Verboso.", "choco install 7zip --verbose"),
        "--cache-location": ("Cache.", "choco install 7zip --cache-location=C:\\cache"),
        "--proxy": ("Proxy.", "choco install 7zip --proxy=http://proxy:8080"),
        "--execution-timeout": ("Timeout.", "choco install 7zip --execution-timeout=3600"),
    })
    add("scoop", "Scoop - gestor de pacotes.", "scoop install 7zip", {
        "install": ("Instala.", "scoop install git"),
        "uninstall": ("Desinstala.", "scoop uninstall git"),
        "update": ("Atualiza.", "scoop update"),
        "list": ("Lista.", "scoop list"),
        "search": ("Pesquisa.", "scoop search firefox"),
        "info": ("Info.", "scoop info git"),
        "bucket": ("Buckets.", "scoop bucket list"),
        "which": ("Localiza.", "scoop which git"),
        "reset": ("Repõe.", "scoop reset git"),
        "hold": ("Fixa versão.", "scoop hold git"),
        "unhold": ("Desafixa.", "scoop unhold git"),
        "--global": ("Global.", "scoop install --global 7zip"),
        "-g": ("Global (curto).", "scoop install -g 7zip"),
        "--arch": ("Arquitetura.", "scoop install --arch 64bit git"),
        "-a": ("Arquitetura.", "scoop install -a 64bit git"),
        "--skip": ("Ignora hash.", "scoop install --skip git"),
        "-k": ("Ignora hash.", "scoop install -k git"),
        "--force": ("Força.", "scoop install --force git"),
        "-f": ("Força.", "scoop install -f git"),
        "--no-cache": ("Sem cache.", "scoop install --no-cache git"),
        "-c": ("Cache.", "scoop install -c git"),
        "--independent": ("Independente.", "scoop install --independent git"),
        "-i": ("Independente.", "scoop install -i git"),
    })
    add("powershell", "Invoca PowerShell a partir de comandos.", "powershell -Command \"Get-Process\"", {
        "-Command": ("Executa comando.", "powershell -Command \"Get-Date\""),
        "-File": ("Executa script.", "powershell -File script.ps1"),
        "-EncodedCommand": ("Comando em base64.", "powershell -EncodedCommand ZWNobyAxaA=="),
        "-ExecutionPolicy": ("Política.", "powershell -ExecutionPolicy Bypass -File script.ps1"),
        "-NoProfile": ("Sem perfil.", "powershell -NoProfile -Command \"Get-Date\""),
        "-NonInteractive": ("Sem interação.", "powershell -NonInteractive -Command \"exit\""),
        "-NoLogo": ("Sem banner.", "powershell -NoLogo -Command \"Get-Date\""),
        "-STA": ("Apartamento único.", "powershell -STA -File script.ps1"),
        "-MTA": ("Multithread.", "powershell -MTA -File script.ps1"),
        "-InputFormat": ("Formato de entrada.", "powershell -InputFormat Text -Command \"$input\""),
        "-OutputFormat": ("Formato de saída.", "powershell -OutputFormat Text -Command \"Get-Date\""),
        "-Version": ("Versão.", "powershell -Version 5.1"),
        "-WindowStyle": ("Janela.", "powershell -WindowStyle Hidden -Command \"Get-Date\""),
        "-WorkingDirectory": ("Diretório.", "powershell -WorkingDirectory C:\\temp -Command \"pwd\""),
        "-CommandWithArgs": ("Argumentos.", "powershell -CommandWithArgs Get-ChildItem -Path C:\\"),
    })
    add("pwsh", "PowerShell 7 (core).", "pwsh -Command \"Get-Process\"", {
        "-Command": ("Comando.", "pwsh -Command \"Get-Date\""),
        "-File": ("Script.", "pwsh -File script.ps1"),
        "-NoProfile": ("Sem perfil.", "pwsh -NoProfile -Command \"Get-Date\""),
        "-NoLogo": ("Sem banner.", "pwsh -NoLogo"),
        "-NonInteractive": ("Sem interação.", "pwsh -NonInteractive -Command \"exit\""),
        "-ExecutionPolicy": ("Política.", "pwsh -ExecutionPolicy Bypass -File script.ps1"),
        "-WorkingDirectory": ("Diretório.", "pwsh -WorkingDirectory C:\\temp"),
        "-CommandWithArgs": ("Argumentos.", "pwsh -CommandWithArgs Get-ChildItem -Path C:\\"),
        "-EncodedCommand": ("Base64.", "pwsh -EncodedCommand ZWNobyAxaA=="),
        "-InputFormat": ("Formato de entrada.", "pwsh -InputFormat Text"),
        "-OutputFormat": ("Formato de saída.", "pwsh -OutputFormat Json -Command \"Get-Date\""),
        "-SettingsFile": ("Ficheiro de configuração.", "pwsh -SettingsFile settings.json"),
        "-ConfigurationName": ("Configuração.", "pwsh -ConfigurationName Microsoft.PowerShell"),
        "-CustomPipeline": ("Pipeline customizado.", "pwsh -CustomPipeline"),
        "-NoExit": ("Não sai.", "pwsh -NoExit"),
        "-STA": ("STA.", "pwsh -STA"),
    })
    add("wsl", "Subsistema Windows para Linux.", "wsl -l -v", {
        "-l": ("Lista distros.", "wsl -l -v"),
        "--list": ("Lista.", "wsl --list --verbose"),
        "-v": ("Verboso.", "wsl -l -v"),
        "--verbose": ("Detalhado.", "wsl --list --verbose"),
        "--all": ("Todas.", "wsl --list --all"),
        "--running": ("Em execução.", "wsl --list --running"),
        "-d": ("Distro.", "wsl -d Ubuntu"),
        "--distribution": ("Distro.", "wsl --distribution Ubuntu"),
        "-u": ("Utilizador.", "wsl -u root"),
        "--user": ("Utilizador.", "wsl --user root"),
        "--exec": ("Executa comando.", "wsl --exec ls -la"),
        "-e": ("Executa.", "wsl -e bash -c 'ls'"),
        "--shutdown": ("Desliga WSL.", "wsl --shutdown"),
        "--terminate": ("Termina distro.", "wsl --terminate Ubuntu"),
        "--set-default": ("Padrão.", "wsl --set-default Ubuntu"),
        "--set-version": ("Versão.", "wsl --set-version Ubuntu 2"),
        "--set-default-version": ("Versão padrão.", "wsl --set-default-version 2"),
        "--export": ("Exporta.", "wsl --export Ubuntu backup.tar"),
        "--import": ("Importa.", "wsl --import Ubuntu C:\\wsl backup.tar"),
        "--unregister": ("Remove distro.", "wsl --unregister Ubuntu"),
        "--update": ("Atualiza kernel.", "wsl --update"),
        "--status": ("Estado.", "wsl --status"),
        "--version": ("Versão.", "wsl --version"),
        "--help": ("Ajuda.", "wsl --help"),
        "--cd": ("Diretório.", "wsl --cd C:\\projeto"),
        "-h": ("Ajuda.", "wsl -h"),
    })
    add("git-bash", "Git Bash no Windows.", "git-bash -c \"ls -la\"", {
        "-c": ("Executa comando.", "git-bash -c \"pwd\""),
        "-l": ("Login shell.", "git-bash -l"),
        "-i": ("Interativo.", "git-bash -i"),
        "--cd": ("Diretório.", "git-bash --cd C:\\projeto"),
        "-c": ("Comando.", "git-bash -c \"git status\""),
    })

    return d
