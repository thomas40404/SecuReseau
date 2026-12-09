# Examen pratique — Sécurité des réseaux (2h, sans accès Internet)

Conçu à partir des ressources réelles déjà utilisées en TP (dépôt `secu_tp`), pas d'un scénario fictif inventé : les images Docker et les missions ci-dessous sont celles déjà vérifiées et testées pendant le cours (TP1 à TP6).

---

## 1. Images Docker / programmes installés dans la VM d'examen

### Images Docker (toutes pré-tirées avant l'examen, jamais pendant)

| Image | Provenance (TP) | Rôle |
|---|---|---|
| `nginx:alpine` | TP1 | Site cible OSINT |
| `httpd:2.4.69` | TP2 / TP6 | Service web exposé (recon) |
| `redis:7.4.11` | TP2 | Service interne (recon) |
| `alpine:3.22` | TP2 / TP6 | Hôte silencieux / utilitaire |
| `mysql:8.0.43` | TP2 / TP6 | Base de données cible |
| `tandrup/snmpsim:v0.4` | TP2 | Simulateur SNMP |
| `tp2-acme-ssh:latest` *(build local)* | TP2 | SSH cible (identifiants faibles) |
| `tp2-acme-smb:20261020` *(build local)* | TP2 | Partage SMB cible |
| `vulhub/httpd:2.4.49` → `tp2-acme-apache-2449:latest` *(build local)* | TP2 | Apache vulnérable (CVE-2021-41773) |
| `handsonsecurity/seed-ubuntu:large` | TP3 | Hôtes des labos SEED (ARP/DNS/TCP) |
| `seed-local-dns-server`, `seed-user`, `seed-attacker-ns` *(builds locaux)* | TP3 | Images spécifiques labo DNS |
| `bkimminich/juice-shop:v20.3.0` | TP4 / TP5 | Application web vulnérable (mode CTF) |
| `vulhub/activemq:5.17.3` | TP6 | Service exposé vulnérable (CVE-2023-46604) |
| `metasploitframework/metasploit-framework:6.5.13` | TP6 | Conteneur d'attaque Metasploit |
| `ubuntu:22.04` | TP6 | Serveur interne (SUID piégé) |

### Programmes installés sur la VM Kali (hors conteneurs)

`docker` + `docker compose`, `nmap`, `hydra`, `ffuf`, `sqlmap`, `john` / `hashcat`, `scapy` (python3-scapy), `exiftool`, `mat2`, `msfconsole` (natif Kali, en plus de l'image Docker du TP6), `burpsuite` (édition community), `curl`, `netcat-traditional`, `searchsploit` **avec base locale synchronisée avant la coupure réseau** (`searchsploit -u` la veille), un visualiseur PDF/navigateur pour la console web ActiveMQ et les éventuelles pages de documentation embarquées.

**Documentation embarquée (hors-ligne)** : une copie locale des pages GTFOBins pertinentes (`find`, `sudo` courants) et des fiches NVD/KEV des CVE utilisées, pour permettre la recherche de technique sans accès Internet — exactement l'esprit déjà présent dans l'énoncé du TP6 (« Sans Internet, `search activemq` dans Metasploit liste le module »).

---

## 2. Sites web autorisés à travers le pare-feu

**Aucun.** La liste blanche est vide : tout le trafic sortant est bloqué par défaut, sans exception.

Justification : l'intégralité des TP de ce cours a déjà démontré que chaque étape (recherche de CVE, wordlists, scripts NSE, GTFOBins) est réalisable avec des ressources strictement locales — c'est explicitement l'esprit du TP6 (« Sans Internet, `search activemq` dans Metasploit liste le module »). Autoriser un site, même pour une raison apparemment anodine, romprait l'évaluation "hors-ligne" que l'examen est censé mesurer, et ouvrirait une voie de recherche externe inéquitable entre étudiants selon leur connaissance préalable de tel ou tel site.

---

## 3. Scénario — fil rouge "ACME-BE" (continuité avec les TP)

On reprend l'entreprise fictive **ACME-BE**, déjà utilisée en TP1/TP2, pour donner un fil narratif cohérent à l'examen : vous êtes mandatés pour un test d'intrusion complet de son infrastructure, du renseignement initial jusqu'à la compromission d'un serveur interne.

L'examen couvre la matière de **5 séances** (TP1 → TP3, TP4+TP5 combinés, TP6), avec des missions réduites par rapport aux TP complets pour tenir en 2h.

## 4. Déroulé minuté (120 min)

| # | Phase | Durée | TP d'origine | Contenu (réduit) |
|---|---|---|---|---|
| 0 | Consignes, démarrage VM | 5 min | — | Vérifier que les conteneurs nécessaires tournent |
| 1 | OSINT | 15 min | TP1 | Site `nginx:alpine` : métadonnées des fichiers (`files/`), `robots.txt`, page interne non listée |
| 2 | Reconnaissance active | 20 min | TP2 | `nmap` sur `acme_dmz`/`acme_lan` : identifier web, SSH, SMB, DB, SNMP ; relever une CVE (Apache 2.4.49) |
| 3 | Attaque réseau | 20 min | TP3 (ARP_Attack uniquement) | Empoisonnement ARP + interception Telnet sur le labo SEED |
| 4 | Sécurité web | 25 min | TP4 + TP5 | Juice Shop (mode CTF) : SQL injection login bypass (TP4) + IDOR panier (TP5) |
| 5 | Exploitation / pivot | 25 min | TP6 (Missions 0-1 uniquement) | Identifier CVE-2023-46604 sur ActiveMQ, obtenir une session Metasploit root — le pivot complet (Missions 2-4) reste un bonus pour qui termine en avance |
| 6 | Synthèse + QCM + question ouverte | 10 min | — | Tableau défense + questions théoriques + exercice de synthèse |

**Note sur TP6** : le labo complet (6 missions, pivot + SUID + exfiltration) prend plus d'1h même avec la méthode en main — ce qui est cohérent avec notre propre test en conditions réelles. Pour un examen de 2h couvrant aussi 4 autres séances, seules les Missions 0 et 1 (identification de la CVE + obtention d'une session) sont exigées ; le reste est un bonus explicite pour les étudiants rapides, pas une attente de base.

---

## ⚠️ Changement par rapport à la version précédente de ce dépôt

Ce dépôt contenait une première ébauche ("NovaCorp") : un environnement Docker inventé de toutes pièces. Les consignes finales du projet autorisent — et encouragent — à réutiliser les ressources réelles déjà vues en TP plutôt que d'inventer un nouveau scénario. Ce README, `ENONCE-ETUDIANTS.md` et `CORRIGE.md` ont donc été remplacés par la version finale basée sur l'infrastructure réelle des TP1-TP6. Les dossiers `client/`, `files/`, `infra/`, `web/` et `docker-compose.yml` correspondent à l'ancienne ébauche NovaCorp et ne sont plus utilisés — à supprimer ou à archiver si besoin.

## Checklist de préparation VM (rappel)

- [ ] Toutes les images listées en section 1 pré-tirées (`docker pull` ou `docker compose pull`), testées **une fois sans réseau** pour confirmer qu'aucune ne retente un accès internet
- [ ] `searchsploit -u` lancé la veille
- [ ] Copie locale des pages GTFOBins/NVD pertinentes déposée sur la VM
- [ ] Wordlists nécessaires déjà présentes et dézippées
- [ ] Pare-feu configuré en deny-by-default, liste blanche vide confirmée
- [ ] Snapshot de la VM pris juste avant distribution, pour reset rapide entre deux passages
