FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
        openssh-server vsftpd openbsd-inetd inetutils-telnetd \
    && rm -rf /var/lib/apt/lists/*

# --- Compte SSH : lié à l'indice OSINT (prénom + année de naissance) -------
RUN useradd -m -s /bin/bash jdupont && echo 'jdupont:Julien1991' | chpasswd

# --- Compte FTP : identifiant faible générique, cible Hydra ---------------
RUN useradd -m -s /usr/sbin/nologin ftpuser && echo 'ftpuser:ftp2024' | chpasswd

# --- Compte Telnet : compte de "synchro", capté en clair via ARP+sniffing --
RUN useradd -m -s /bin/bash svc-sync && echo 'svc-sync:sync2026' | chpasswd

# --- SSH : auth par mot de passe autorisée, pas de restriction -------------
RUN mkdir -p /var/run/sshd && \
    sed -i 's/#\?PermitRootLogin.*/PermitRootLogin no/' /etc/ssh/sshd_config && \
    sed -i 's/#\?PasswordAuthentication.*/PasswordAuthentication yes/' /etc/ssh/sshd_config

# --- vsftpd : bannière piégée pour la reconnaissance (version "historique") -
RUN sed -i 's/^#\?anonymous_enable=.*/anonymous_enable=NO/' /etc/vsftpd.conf && \
    sed -i 's/^#\?local_enable=.*/local_enable=YES/' /etc/vsftpd.conf && \
    sed -i 's/^#\?write_enable=.*/write_enable=YES/' /etc/vsftpd.conf && \
    echo 'ftpd_banner=(vsFTPd 2.3.4)' >> /etc/vsftpd.conf

# --- Telnet : activé via inetd (protocole en clair, pour le sniffing ARP) --
RUN echo 'telnet stream tcp nowait root /usr/sbin/in.telnetd in.telnetd' >> /etc/inetd.conf

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 21 22 23
ENTRYPOINT ["/entrypoint.sh"]
