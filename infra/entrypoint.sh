#!/bin/sh
set -e

# FTP
/usr/sbin/vsftpd /etc/vsftpd.conf &

# SSH au premier plan (process principal du conteneur)
exec /usr/sbin/sshd -D
