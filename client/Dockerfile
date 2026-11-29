FROM alpine:3.19

RUN apk add --no-cache expect bash busybox-extras

COPY telnet-session.exp /telnet-session.exp
COPY loop.sh /loop.sh
RUN chmod +x /loop.sh /telnet-session.exp

# Boucle de connexion Telnet "légitime" simulée vers novacorp-infra,
# pour générer du trafic en clair à intercepter pendant la phase ARP.
ENTRYPOINT ["/loop.sh"]
