"""Messages de journaux par type d'incident. {ip} {n} {svc} {dev} {chemin} {u} {dom} {if} sont remplacés au hasard."""
M = {
'intrusion': """Failed password for root from {ip} port {n} ssh2
Failed password for invalid user {u} from {ip} port {n} ssh2
Invalid user {u} from {ip}
Invalid user {u} from {ip} port {n}
pam_unix(sshd:auth): authentication failure; logname= uid=0 euid=0 tty=ssh ruser= rhost={ip} user=root
PAM {n} more authentication failures; logname= uid=0 euid=0 tty=ssh ruser= rhost={ip}
error: maximum authentication attempts exceeded for root from {ip} port {n} ssh2 [preauth]
Disconnecting authenticating user root {ip} port {n}: Too many authentication failures [preauth]
Connection closed by authenticating user root {ip} port {n} [preauth]
message repeated {n} times: [ Failed password for root from {ip} port {n} ssh2]
Received disconnect from {ip}: 11: Bye Bye [preauth]
reverse mapping checking getaddrinfo for host.example [{ip}] failed - POSSIBLE BREAK-IN ATTEMPT!
fail2ban.filter [{n}]: INFO [sshd] Found {ip}
fail2ban.actions [{n}]: NOTICE [sshd] Ban {ip}
authentication failure; logname= uid=0 euid=0 tty=NODEVssh ruser= rhost={ip} user=root
check pass; user unknown
user {u}: authentication failure for "/admin": Password Mismatch
imap-login: Disconnected (auth failed, {n} attempts): user=<{u}>, method=PLAIN, rip={ip}
FAILED LOGIN {n} FROM {ip} FOR {u}, Authentication failure
Unable to negotiate with {ip} port {n}: no matching key exchange method found [preauth]""",
'droits': """open() "{chemin}" failed (13: Permission denied)
{svc}: cannot open {chemin}: Permission denied
Permission denied: '{chemin}'
(13)Permission denied: AH00035: access to / denied (filesystem path '{chemin}') because search permissions are missing on a component of the path
apparmor="DENIED" operation="open" profile="{svc}" name="{chemin}" requested_mask="r" denied_mask="r"
SELinux is preventing {svc} from read access on the file {chemin}
avc: denied { read } for pid={n} comm="{svc}" name="{chemin}"
{u} : user NOT in sudoers ; TTY=pts/0 ; PWD={chemin} ; USER=root ; COMMAND=/bin/bash
EACCES: permission denied, open '{chemin}'
Access denied for user '{u}'@'localhost' (using password: YES)
Directory index forbidden by Options directive: {chemin}
Directory index forbidden by rule: {chemin}
client denied by server configuration: {chemin}
bash: {chemin}: Permission denied
failed to create directory {chemin}: operation not permitted""",
'disque_plein': """No space left on device
write error: No space left on device
{svc}: write to {chemin} failed: No space left on device
write() to "{chemin}" failed (28: No space left on device)
EXT4-fs warning (device {dev}): ext4_da_write_begin: disk full
ERROR 1114 (HY000): The table is full
Disk is full writing '{chemin}' (Errcode: 28 "No space left on device")
could not write to file "{chemin}": No space left on device
rsyslogd: action suspended, file {chemin}: No space left on device
OSError: [Errno 28] No space left on device: '{chemin}'
filesystem {chemin} is {n}% full
WARNING: disk usage on {chemin} is above {n}%
low disk space on {chemin}: {n} MB remaining
ENOSPC: no space left on device, write
journal: Failed to write entry, no space left on device, ignoring
Disk quota exceeded for {u} on {chemin}
cp: error writing '{chemin}': No space left on device
not enough free disk space on {chemin}, needed {n} blocks""",
'disque_panne': """blk_update_request: I/O error, dev {dev}, sector {n}
Buffer I/O error on dev {dev}, logical block {n}, async page read
EXT4-fs error (device {dev}): ext4_find_entry: reading directory lblock {n}
EXT4-fs (device {dev}): Remounting filesystem read-only
ata{n}.00: failed command: READ FPDMA QUEUED
ata{n}.00: exception Emask 0x0 SAct 0x0 SErr 0x0 action 0x6 frozen
ata{n}: hard resetting link
smartd: Device: {dev}, {n} Currently unreadable (pending) sectors
smartd: Device: {dev}, FAILED SMART self-check. BACK UP DATA NOW!
smartd: Device: {dev}, {n} Offline uncorrectable sectors
sd 0:0:0:0: [sda] Unrecovered read error - auto reallocate failed
md/raid1:md0: Disk failure on {dev}, disabling device
end_request: critical medium error, dev {dev}, sector {n}
XFS ({dev}): metadata I/O error in "xfs_trans_read_buf"
Read-only file system: '{chemin}'
nvme0: I/O timeout, aborting controller is down will reset""",
'memoire': """Out of memory: Killed process {n} ({svc}) total-vm:{n}kB, anon-rss:{n}kB
Out of memory: Kill process {n} ({svc}) score {n} or sacrifice child
{svc} invoked oom-killer: gfp_mask=0x100cca, order=0, oom_score_adj=0
oom-kill:constraint=CONSTRAINT_NONE,nodemask=(null),task={svc},pid={n}
oom_reaper: reaped process {n} ({svc}), now anon-rss:0kB
Memory cgroup out of memory: Killed process {n} ({svc})
java.lang.OutOfMemoryError: Java heap space
PHP Fatal error: Allowed memory size of {n} bytes exhausted (tried to allocate {n} bytes)
Cannot allocate memory
fork: Cannot allocate memory
{svc}: page allocation failure: order:{n}
MemoryError: Unable to allocate {n} MiB for an array
FATAL ERROR: Reached heap limit Allocation failed - JavaScript heap out of memory
Free swap = 0kB
A process of this unit has been killed by the OOM killer.
low memory: only {n} MB available, swap usage {n}%""",
'service': """{svc}.service: Main process exited, code=exited, status={n}/FAILURE
{svc}.service: Failed with result 'exit-code'.
Failed to start {svc} daemon.
{svc}.service: Start request repeated too quickly.
{svc}.service: Unit entered failed state.
{svc}.service: Main process exited, code=dumped, status=11/SEGV
{svc}[{n}]: segfault at 0 ip 00007f sp 00007ff error {n} in libc.so
systemd: Unit {svc}.service entered failed state.
ALERT exited abnormally with [1]
{svc}: configuration file {chemin} test failed
supervisord: exited: {svc} (exit status {n}; not expected)
container {svc} exited with code {n}
Back-off restarting failed container {svc}
{svc} dead but pid file exists
{svc}.service: Failed with result 'timeout'.
{svc}.service: State 'stop-sigterm' timed out. Killing.
kernel panic - not syncing: Fatal exception
mod_jk child workerEnv in error state {n}
process {svc} terminated unexpectedly, restarting in {n} seconds""",
'web': """connect() failed (111: Connection refused) while connecting to upstream, client: {ip}, server: {dom}, request: "GET / HTTP/1.1"
upstream timed out (110: Connection timed out) while reading response header from upstream, client: {ip}, server: {dom}
no live upstreams while connecting to upstream, client: {ip}
upstream prematurely closed connection while reading response header from upstream
{ip} - - "GET /index.php HTTP/1.1" 502 {n} "-" "Mozilla/5.0"
{ip} - - "GET /api/users HTTP/1.1" 500 {n} "-" "curl/8.0"
{ip} - - "POST /login HTTP/1.1" 503 {n} "-" "Mozilla/5.0"
{ip} - - "GET /shop HTTP/2.0" 504 {n} "-" "Mozilla/5.0"
AH01114: HTTP: failed to make connection to backend: {ip}
AH00957: HTTP: attempt to connect to {ip}:{n} failed
proxy: error reading status line from remote server {ip}
Server reached MaxRequestWorkers setting, consider raising the MaxRequestWorkers setting
backend {svc} has no server available!
Server {svc}/web1 is DOWN, reason: Layer4 connection problem
PHP Fatal error: Uncaught Error: Call to undefined function in {chemin}
[pool www] server reached pm.max_children setting ({n}), consider raising it""",
'base': """FATAL: sorry, too many clients already
FATAL: remaining connection slots are reserved for non-replication superuser connections
ERROR 1040 (HY000): Too many connections
Too many connections
InnoDB: Operating system error number {n} in a file operation.
InnoDB: Database page corruption on disk or a failed file read of page
Can't connect to local MySQL server through socket '{chemin}' (2)
SQLSTATE[HY000] [2002] Connection refused
could not connect to server: Connection refused. Is the server running on host "{ip}" and accepting TCP/IP connections on port 5432?
Deadlock found when trying to get lock; try restarting transaction
ERROR: deadlock detected
PANIC: could not locate a valid checkpoint record
mysqld: Table '{chemin}' is marked as crashed and should be repaired
database system was interrupted; last known up at yesterday
Aborted connection {n} to db: 'shop' user: '{u}' (Got timeout reading communication packets)
redis: MISCONF Redis is configured to save RDB snapshots, but it is currently not able to persist on disk
canceling statement due to lock timeout""",
'dns': """Temporary failure in name resolution
Could not resolve host: {dom}
getaddrinfo: Name or service not known {dom}
{svc}: unknown host {dom}
systemd-resolved: Server returned error NXDOMAIN, mitigating potential DNS violation
systemd-resolved: Using degraded feature set UDP instead of UDP+EDNS0 for DNS server {ip}.
error (network unreachable) resolving '{dom}/A/IN': {ip}#53
connection timed out; no servers could be reached
named: client {ip}#{n}: query (cache) '{dom}/A/IN' denied
dnsmasq: failed to send packet: no upstream servers configured
getaddrinfo EAI_AGAIN {dom}
host not found in upstream "{dom}"
named: zone {dom}/IN: loading from master file failed: file not found
SERVFAIL unexpected RCODE resolving '{dom}/A/IN': {ip}#53
Failed to resolve hostname {dom}: Try again
DNS lookup failed for {dom}""",
'reseau': """{if}: Link is Down
e1000e: {if} NIC Link is Down
{if}: carrier lost
{if}: link not ready
connect to {ip} port {n}: Network is unreachable
connect: No route to host
dhclient: No DHCPOFFERS received.
dhclient: send_packet: Network is unreachable
NetworkManager: device ({if}): state change: activated -> unavailable (reason 'carrier-changed')
NetworkManager: dhcp4 ({if}): request timed out
nf_conntrack: table full, dropping packet
arpwatch: duplicate IP address {ip} sent from ethernet source
{if}: transmit queue 0 timed out
%LINK-3-UPDOWN: Interface GigabitEthernet0/{n}, changed state to down
%LINEPROTO-5-UPDOWN: Line protocol on Interface {if}, changed state to down
%SPANTREE-2-BLOCK_BPDUGUARD: Received BPDU on port {if} with BPDU Guard enabled. Disabling port.
ping: sendmsg: Network is unreachable
bond0: link status definitely down for interface {if}, disabling it""",
'certificat': """SSL_do_handshake() failed (SSL: error:0A000415:SSL routines::sslv3 alert certificate expired)
certificate verify failed: certificate has expired
x509: certificate has expired or is not yet valid: current time is after
certbot: Failed to renew certificate {dom} with error: Some challenges have failed.
AH01909: {dom}:443:0 server certificate does NOT include an ID which matches the server name
SSL certificate problem: unable to get local issuer certificate
The certificate for {dom} will expire in {n} days
AH02565: Certificate and private key {dom}:443:0 from {chemin} do not match
SSL_CTX_use_PrivateKey failed (SSL: error:0B080074:x509 certificate routines: key values mismatch)
curl: (60) SSL certificate problem: certificate has expired
TLS handshake error from {ip}:{n}: remote error: tls: bad certificate
self signed certificate in certificate chain
ERR_CERT_DATE_INVALID {dom}
tls: failed to verify certificate: x509: certificate signed by unknown authority""",
'normal': """Accepted publickey for {u} from {ip} port {n} ssh2: RSA SHA256:abc
Accepted password for {u} from {ip} port {n} ssh2
session opened for user {u} by (uid=0)
session closed for user {u}
Started {svc}.service - {svc} daemon.
Stopped {svc}.service - {svc} daemon.
Starting Daily apt download activities...
Finished Rotate log files.
{svc}.service: Deactivated successfully.
Reloading {svc} configuration.
(root) CMD (command -v debian-sa1 > /dev/null && debian-sa1 1 1)
({u}) CMD ({chemin})
{ip} - - "GET / HTTP/1.1" 200 {n} "-" "Mozilla/5.0"
{ip} - - "GET /style.css HTTP/2.0" 304 0 "-" "Mozilla/5.0"
{ip} - - "POST /login HTTP/1.1" 302 {n} "-" "Mozilla/5.0"
{ip} - - "GET /favicon.ico HTTP/1.1" 404 {n} "-" "Mozilla/5.0"
New session {n} of user {u}.
Removed session {n}.
{if}: Link is Up - 1Gbps/Full - flow control rx/tx
DHCPACK of {ip} from {ip}
dhclient: bound to {ip} -- renewal in {n} seconds.
Synchronized to time server {ip}:123 (ntp.ubuntu.com).
database system is ready to accept connections
checkpoint complete: wrote {n} buffers
mysqld: ready for connections. Version: '8.0' socket: '{chemin}' port: 3306
certbot: Certificate not yet due for renewal
certificate for {dom} renewed successfully
EXT4-fs ({dev}): mounted filesystem with ordered data mode
smartd: Device: {dev}, SMART Usage Attribute: 194 Temperature_Celsius changed from {n} to {n}
backup completed successfully in {n} seconds, {n} files
connection from {ip} () at Fri Jun
notify question section contains no SOA
{u} : TTY=pts/0 ; PWD={chemin} ; USER=root ; COMMAND=/usr/bin/apt update
configuration file {chemin} test is successful
nginx: signal process started
worker process {n} exited with code 0
Server {svc}/web1 is UP, reason: Layer4 check passed
memory usage normal: {n} MB free
disk usage on {chemin} is {n}%, ok
systemd-resolved: Positive Trust Anchors
query: {dom} IN A + ({ip})
Received SIGHUP, reopening log files
listening on {ip}:{n}
Closing connection, client {ip} finished""",
}
# Messages d'essai écrits à part, jamais montrés pendant l'apprentissage.
ESSAI = {
'intrusion': ["Failed keyboard-interactive/pam for invalid user oracle from 203.0.113.9 port 40022 ssh2", "Failed none for invalid user test from 198.51.100.7 port 5544 ssh2", "input_userauth_request: invalid user admin [preauth]", "vsftpd: pam_unix(vsftpd:auth): authentication failure; rhost=203.0.113.4", "postfix/smtpd: warning: unknown[203.0.113.4]: SASL LOGIN authentication failed"],
'droits': ["stat() \"/var/www/site\" failed (13: Permission denied)", "mkdir: cannot create directory '/srv/data': Permission denied", "cron: (alice) AUTH (crontab command not allowed)", "java.io.FileNotFoundException: /etc/app.conf (Permission denied)"],
'disque_plein': ["tar: backup.tar: Wrote only 4096 of 10240 bytes: No space left on device", "PANIC: could not write to file \"pg_wal/xlogtemp.22\": No space left on device", "docker: failed to register layer: no space left on device", "Not enough space on disk /dev/sda1"],
'disque_panne': ["print_req_error: I/O error, dev sdb, sector 1953525160", "JBD2: Detected IO errors while flushing file data on sda1-8", "Device: /dev/sdc [SAT], 8 Currently unreadable (pending) sectors", "ata2.00: status: { DRDY ERR } error: { UNC }"],
'memoire': ["node invoked oom-killer: gfp_mask=0xcc0(GFP_KERNEL), order=0", "mysqld: Out of memory (Needed 128917680 bytes)", "redis: Can't save in background: fork: Cannot allocate memory", "Killed process 4121 (php-fpm) total-vm:921344kB, anon-rss:512000kB"],
'service': ["postgresql.service: Failed with result 'exit-code'.", "nginx.service: Control process exited, code=exited, status=1/FAILURE", "systemd[1]: Failed to start Apache HTTP Server.", "app[221]: segfault at 7ffd ip 0000 error 4 in libssl.so"],
'web': ["recv() failed (104: Connection reset by peer) while reading response header from upstream", "198.51.100.4 - - \"GET /panier HTTP/1.1\" 502 157 \"-\" \"Mozilla/5.0\"", "proxy_fcgi: error dispatching request to backend: failed", "198.51.100.4 - - \"GET /api/commande HTTP/1.1\" 500 88 \"-\" \"okhttp\""],
'base': ["django.db.utils.OperationalError: FATAL: sorry, too many clients already", "InnoDB: Unable to lock ./ibdata1 error: 11", "Host '10.0.0.4' is blocked because of many connection errors; unblock with 'mysqladmin flush-hosts'", "ERROR 2002 (HY000): Can't connect to local MySQL server through socket"],
'dns': ["wget: unable to resolve host address 'deb.debian.org'", "Temporary failure resolving 'archive.ubuntu.com'", "java.net.UnknownHostException: api.exemple.fr: Name or service not known", "ssh: Could not resolve hostname srv2: Name or service not known"],
'reseau': ["eno1: NIC Link is Down", "curl: (7) Failed to connect to 10.0.0.9 port 80: No route to host", "%LINK-5-CHANGED: Interface FastEthernet0/3, changed state to administratively down", "NETDEV WATCHDOG: eth0 (r8169): transmit queue 0 timed out"],
'certificat': ["requests.exceptions.SSLError: certificate verify failed: certificate has expired", "nginx: SSL_CTX_use_certificate failed (SSL: error:0A00018E:SSL routines::ca md too weak)", "certbot.errors: Failed to renew certificate for exemple.fr", "openssl: verify error:num=10:certificate has expired"],
'normal': ["Accepted publickey for deploy from 192.168.1.20 port 51514 ssh2", "Finished Daily apt upgrade and clean activities.", "192.168.1.4 - - \"GET /images/logo.png HTTP/1.1\" 200 5120 \"-\" \"Mozilla/5.0\"", "docker: container web started", "Started Session 42 of User alice.", "automatic vacuum of table \"shop.public.users\": index scans: 0", "chronyd: Selected source 162.159.200.1", "kernel: usb 1-1: new high-speed USB device number 4"],
}
