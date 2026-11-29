#!/bin/sh
set -e

# Telnet via inetd (en arrière-plan)
/usr/sbin/inetd &

# FTP
/usr/sbin/vsftpd /etc/vsftpd.conf &

# SSH au premier plan (process principal du conteneur)
exec /usr/sbin/sshd -D
