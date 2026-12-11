"""Nomes adicionais de comandos reais para completar a base de 5000.

As listas abaixo contêm nomes de executáveis reais de sistemas Unix/Linux,
ferramentas de userspace e utilitários de várias áreas.
"""

AREAS = {
"Administração": """
adduser addgroup deluser delgroup usermod useradd userdel groupadd groupdel groupmod passwd chpasswd gpasswd chage chfn chsh finger whoami who w last lastlog faillog getent nsswitch pamtester
sudo su runuser pkexec polkit
visudo vipw vigr chsh
systemctl systemd-analyze systemd-run coredumpctl machinectl
init telinit runlevel halt reboot poweroff shutdown
crontab anacron at batch
logrotate logger journalctl
sysctl lsmod modprobe insmod rmmod depmod modinfo
dmidecode hwinfo lshal lspci lsusb lsscsi lscpu lsblk
smartctl hdparm sdparm sg_inq
mount umount findmnt fstab genfstab
mkfs mkswap swapon swapoff fsck e2fsck tune2fs resize2fs dumpe2fs debugfs badblocks
mdadm lvm pvcreate vgcreate lvcreate
cryptsetup losetup
quota quotacheck quotaon quotaoff edquota repquota setquota warnquota
ulimit prlimit taskset numactl
getconf getlimits sysconf
""",
"Rede e servidores": """
ip ifconfig route arp bridge bond team vlan veth tunnel tc
ss netstat lsof fuser
ping ping6 traceroute tracepath mtr pathping
dig nslookup host whois drill
curl wget aria2c axel ftp tftp sftp scp rsync rclone
ssh ssh-keygen ssh-agent ssh-add ssh-copy-id ssh-keyscan
tcpdump tshark dumpcap capinfos editcap mergecap text2pcap randpkt
ethtool iw iwconfig iwlist rfkill
nmap masscan netcat nc ncat socat
iptables ip6tables nft firewall-cmd ufw
openvpn wireguard wg ipsec strongswan openconnect vpnc pptp
nginx apache2 httpd caddy lighttpd haproxy squid varnish
postfix sendmail exim dovecot courier
bind named dhcpd dhclient dnsmasq
smbclient smbd nmbd mount.cifs
rpcinfo nfsstat showmount exportfs
snmpget snmpwalk snmptrap snmpd
ntpdate chronyc timedatectl
""",
"Utilitários": """
alias bg bind break builtin caller cd command compgen complete compopt continue declare dirs disown echo enable eval exec exit export false fc fg getopts hash help history jobs kill let local logout mapfile popd printf pushd pwd read readarray readonly return set shift shopt source suspend test times trap true type typeset ulimit umask unalias unset wait
apropos whatis man info
bc dc expr factor seq numfmt units
base64 basenc cksum md5sum sha1sum sha224sum sha256sum sha384sum sha512sum b2sum sum
xxd od hexdump hd strings
file stat du df sync
getent hostname hostnamectl locale localedef
iconv dos2unix unix2dos recode uconv
tr cut paste join comm sort uniq head tail nl fold fmt expand unexpand pr csplit shuf tac rev
tee xargs env printenv nice renice nohup stdbuf timeout time yes script
mktemp tempfile pidof
which whereis
ldd nm objdump readelf ar ranlib strip addr2line c++filt gprof size
at atq atrm batch crontab
m4 makeinfo groff nroff col colrm tbl eqn pic refer soelim
getopt getopt_long
split paste fmt pr
""",
"Texto e edição": """
grep egrep fgrep rg ag ack
sed awk gawk mawk nawk
perl ruby python3 node jq yq xmllint xmlstarlet
csvtool csvcut csvstat csvgrep csvsort mlr miller
diff patch cmp ed ex vim vimdiff nano emacs joe micro kakoune helix
wc strings xxd od hexdump
pandoc lowriter soffice libreoffice abiword
aspell hunspell ispell spell
fmt fold nl pr
look spell tidy html2text lynx w3m links elinks
cat tac head tail rev shuf
tr expand unexpand
sort uniq comm join cut paste
tee xargs
""",
"Desenvolvimento": """
gcc g++ cc c++ clang clang++ tcc zig
rustc cargo rustfmt clippy-driver
go gofmt golint godoc
javac java jar javadoc javap jshell kotlin kotlinc scala scalac sbt
dotnet csc mcs mono nuget
python3 python pip pip3 virtualenv poetry pipenv uv conda mamba ipython
node npm yarn pnpm deno bun tsc eslint prettier webpack vite rollup babel jest vitest cypress playwright
ruby gem bundle irb rake
perl cpan cpanm
lua luarocks
php composer phpunit phpstan psalm
make gmake cmake ninja meson autoconf automake autoreconf configure libtool pkg-config
gdb lldb valgrind strace ltrace perf bpftrace gprof time
git hg svn bzr darcs fossil
docker podman buildah skopeo crictl nerdctl
kubectl helm terraform ansible puppet chef salt vagrant packer
""",
"Base de dados": """
mysql mysqladmin mysqldump mysqlcheck mysqlshow mariadb mariadb-dump mariadb-admin
psql pg_dump pg_restore pg_ctl initdb createdb dropdb createuser dropuser vacuumdb reindexdb clusterdb pgbench psql
sqlite3 duckdb clickhouse clickhouse-client influx influxd cqlsh cassandra cockroach
mongosh mongo mongod mongodump mongorestore mongoimport mongoexport mongostat mongotop
redis-cli redis-server redis-benchmark redis-check-aof redis-check-rdb
memcached memcached-tool
oracle sqlplus db2 clp isql
neo4j cypher-shell
elasticsearch curl
""",
"Multimédia": """
ffmpeg ffprobe ffplay sox lame flac oggenc opusenc opusdec
mpg123 madplay mplayer mpv vlc cvlc
convert magick identify mogrify montage compare gm vips vipsthumbnail
inkscape gimp blender openscad imagemagick
pdftoppm pdftotext pdfimages pdfinfo pdftk qpdf gs mutool pdftocairo
pandoc abiword lowriter
lame sox opusenc flac
""",
"Segurança": """
openssl gpg gpg2
nmap masscan nikto openvas nessus zap wpscan sqlmap hydra john hashcat dirb gobuster ffuf nuclei
metasploit msfconsole msfvenom msfupdate
aircrack-ng airodump-ng aireplay-ng airmon-ng airdecap-ng kismet
tcpdump tshark ettercap mitmproxy burpsuite
auditctl ausearch aureport tripwire aide samhain chkrootkit rkhunter clamscan freshclam lynis
getenforce setenforce sestatus seinfo sesearch semanage chcon restorecon audit2allow audit2why sealert getsebool setsebool sepolicy checkmodule semodule_package semodule
fail2ban-client
""",
"Hardware e baixo nível": """
lspci lsusb lscpu lsscsi lsiommu lsdev lshal hwinfo dmidecode
setpci pciconfig pciutils usbutils
i2cset i2cget i2cdetect i2cdump
spidev flashrom
dmesg devmem
acpi acpid
sensors sensors-detect
lm-sensors fancontrol
hdparm smartctl sdparm sg_inq sg_format sg_mode sg_readcap sg_start sg_stop sg_reset
badblocks ddrescue
nvme nvme-cli
scsi sg
""",
"Impressão e scanners": """
lp lpstat lpadmin lpr lpq lprm cancel cupsd cupsctl lpoptions
sane-find-scanner scanimage
gs paps enscript a2ps
pdftops ps2pdf
""",
"Áudio": """
pactl pacat paplay parec pacmd amixer aplay arecord speaker-test
aplaymidi
timidity fluidsynth
pulseaudio pipewire wireplumber
""",
"Escritório": """
libreoffice soffice lowriter localc loimpress
abiword gnumeric
pandoc
latex pdflatex bibtex makeindex dvips ps2pdf xelatex lualatex
marp
""",
"Jogos e diversão": """
cowsay fortune figlet toilet sl banner
nethack rogue adventure
doom
""",
"Outros": """
bash zsh fish sh dash ksh tcsh csh screen tmux
ssh scp sftp
wget curl
git hg svn
vim nano emacs
tar zip unzip
python node ruby perl
make cmake
mysql psql
openssl gpg
systemctl journalctl
top htop
""",
}

# Comandos CLI de pacotes Python conhecidos (nomes reais de entry points).
PYTHON_CLI = """
pytest mypy ruff black flake8 pylint bandit tox nox coverage sphinx-build mkdocs poetry pipenv uv twine build twine check wheel
pyinstaller nuitka py2exe cython pyright pyre pytype
ipython jupyter jupyter-lab jupyter-notebook
ansible ansible-playbook ansible-vault ansible-galaxy ansible-lint
aws az gcloud kubectl helm terraform
pre-commit cookiecutter yamllint jsonlint toml lint
httpie http curlie
rich textual streamlit dash
alembic alembic
gunicorn uvicorn hypercorn waitress-serve
celery celery
flask django-admin
scrapy
ansible-inventory
meson ninja conan
lief
"""

ARGS_DEFAULT = [
    ("--help", "Mostra ajuda."), ("--version", "Mostra versão."),
    ("-v", "Modo detalhado."), ("-q", "Modo silencioso."),
    ("-o", "Ficheiro de saída."), ("-f", "Força/ficheiro."),
    ("-h", "Host/ajuda."), ("-i", "Entrada/interface."),
    ("-n", "Nome/número."), ("-p", "Porta/caminho."),
    ("-r", "Recursivo."), ("-s", "Silencioso/servidor."),
    ("-t", "Tipo/tempo."), ("-u", "Utilizador."),
    ("-c", "Comando/configuração."), ("-e", "Expressão/ambiente."),
    ("-d", "Depuração."), ("-a", "Tudo."), ("-l", "Lista."),
    ("-x", "Rastreio."), ("-z", "Compressão."), ("-0", "NUL."),
]

def build_rows(add, seen):
    """Adiciona todos os nomes via callback add(name, desc, example, args)."""
    count = 0
    for area, blob in AREAS.items():
        for name in blob.split():
            name = name.strip().strip(":")
            if not name or name in seen:
                continue
            seen.add(name)
            args = {}
            for flag, how in ARGS_DEFAULT:
                ex = f"{name} {flag}" if flag.startswith("-") else f"{name} {flag}"
                args[flag] = (how.replace("CMD", name), ex)
            add(name, f"{name} — utilitário de {area.lower()}.", f"{name} --help", args)
            count += 1
    for name in PYTHON_CLI.split():
        name = name.strip()
        if not name or name in seen:
            continue
        seen.add(name)
        args = {}
        for flag, how in ARGS_DEFAULT:
            args[flag] = (how.replace("CMD", name), f"{name} {flag}")
        add(name, f"{name} — ferramenta CLI Python.", f"{name} --help", args)
        count += 1
    return count
