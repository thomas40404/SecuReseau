FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
        openssh-server vsftpd \
    && rm -rf /var/lib/apt/lists/*

# --- Compte SSH : lié à l'indice OSINT (prénom + année de naissance) -------
RUN useradd -m -s /bin/bash jdupont && echo 'jdupont:Julien1991' | chpasswd
RUN echo 'FLAG{bruteforce_ssh_reussi}' > /home/jdupont/flag.txt && chown jdupont:jdupont /home/jdupont/flag.txt

# --- Compte FTP : identifiant faible générique, cible Hydra ---------------
# vsftpd authentifie via PAM (pam_shells.so), qui refuse tout utilisateur
# dont le shell n'est pas listé dans /etc/shells : sans la ligne ci-dessous,
# ftpuser se voit refuser la connexion ("530 Login incorrect") même avec le
# bon mot de passe, car /usr/sbin/nologin n'y figure pas par défaut.
RUN echo '/usr/sbin/nologin' >> /etc/shells
RUN useradd -m -s /usr/sbin/nologin ftpuser && echo 'ftpuser:ftp2024' | chpasswd
RUN mkdir -p /home/ftpuser/ftp && echo 'FLAG{bruteforce_ftp_reussi}' > /home/ftpuser/ftp/flag.txt && chown -R ftpuser:ftpuser /home/ftpuser

# --- SSH : auth par mot de passe autorisée, pas de restriction -------------
RUN mkdir -p /var/run/sshd && \
    sed -i 's/#\?PermitRootLogin.*/PermitRootLogin no/' /etc/ssh/sshd_config && \
    sed -i 's/#\?PasswordAuthentication.*/PasswordAuthentication yes/' /etc/ssh/sshd_config

# --- vsftpd : bannière piégée pour la reconnaissance (version "historique") -
# secure_chroot_dir n'est pas créé automatiquement dans cette image minimale :
# sans lui, vsftpd plante au premier contact et nmap ne voit qu'un message
# d'erreur à la place de la bannière de version.
RUN mkdir -p /var/run/vsftpd/empty
RUN sed -i 's/^#\?anonymous_enable=.*/anonymous_enable=NO/' /etc/vsftpd.conf && \
    sed -i 's/^#\?local_enable=.*/local_enable=YES/' /etc/vsftpd.conf && \
    sed -i 's/^#\?write_enable=.*/write_enable=YES/' /etc/vsftpd.conf && \
    echo 'ftpd_banner=(vsFTPd 2.3.4)' >> /etc/vsftpd.conf

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 21 22
ENTRYPOINT ["/entrypoint.sh"]
