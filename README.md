# NovaCorp — environnement d'examen pratique (2h, hors-ligne)

Infrastructure Docker à faire tourner directement sur Kali (Kali = hôte Docker
+ machine attaquante). 4 conteneurs, un seul `docker compose up`, puis plus
aucun accès Internet nécessaire.

⚠️ **Important — ce qui a été testé et ce qui ne l'a pas été** : la logique
de l'application web (SQLi, IDOR, injection de commande) a été testée
directement en exécutant `app.py` et en vérifiant chaque faille avec `curl`
— tout fonctionne. En revanche, le build complet des 4 images Docker n'a
pas pu être exécuté dans l'environnement où ce projet a été préparé (pas
d'accès à Docker Hub depuis ce bac à sable). Les Dockerfiles ont été relus
attentivement mais **à tester une première fois sur ta machine, avec
Internet, avant le jour J** — c'est de toute façon indispensable pour le
pull initial des images de base.

## 1. Préparation (avec Internet, une seule fois)

```bash
cd novacorp-exam
docker compose build
docker compose up -d
docker compose ps        # vérifier que les 4 conteneurs sont "Up"
```

Si un nom de paquet Debian a changé entretemps (`openbsd-inetd`,
`inetutils-telnetd`) et que le build de `novacorp-infra` échoue, regarde le
message d'erreur `apt-get` : il indique en général directement le nom du
paquet de remplacement dans le dépôt actuel.

Test rapide que tout répond :
```bash
curl http://10.13.0.10/            # novacorp-files (OSINT)
curl http://10.13.0.30/            # novacorp-web
nmap -p 21,22,23 10.13.0.20        # novacorp-infra
```

Une fois que tout fonctionne, prends un **snapshot** (VM entière, ou
`docker commit` / export des volumes) pour pouvoir tout remettre à zéro
entre deux passages d'étudiants sans tout reconstruire.

## 2. Couper Internet et vérifier

Débranche le câble réseau (ou coupe l'accès au niveau du routeur/NAT de la
VM), puis rejoue le scénario une fois de bout en bout :
```bash
docker compose down
docker compose up -d --no-build   # ne doit JAMAIS tenter un pull
```
Si ça démarre sans erreur réseau, l'environnement est bien autonome.

## 3. Adresses et ports

| Conteneur | IP interne (réseau `novacorp-net`) | Ports publiés sur l'hôte | Rôle |
|---|---|---|---|
| `novacorp-files` | 10.13.0.10 | 8081→80 | Faux partage "fuite" (OSINT) |
| `novacorp-infra` | 10.13.0.20 | 2121→21, 2222→22, 2323→23 | FTP / SSH / Telnet faibles |
| `novacorp-client` | 10.13.0.21 | — | Génère du trafic Telnet en clair toutes les ~20s (pour le sniffing ARP) |
| `novacorp-web` | 10.13.0.30 | 8080→80 | Portail client vulnérable (OWASP) |

Pour l'examen, fais scanner/attaquer directement les IP internes
(10.13.0.0/24) plutôt que les ports publiés sur l'hôte — c'est plus
réaliste (un vrai petit réseau interne) et ça permet l'ARP spoofing entre
`novacorp-client` et `novacorp-infra`, avec Kali (l'hôte) en position de
MITM puisqu'il fait partie du même segment L2 (le bridge Docker).

## 4. Comptes et failles plantées (corrigé — voir aussi CORRIGE.md)

| Service | Identifiant | Mot de passe | Remarque |
|---|---|---|---|
| SSH (`novacorp-infra`) | `jdupont` | `Julien1991` | Motif "prénom + année de naissance" — déductible via l'OSINT (métadonnées + indice intranet), sinon brute-forçable avec une wordlist de prénoms+années |
| FTP (`novacorp-infra`) | `ftpuser` | `ftp2024` | Cible générique pour Hydra, sans lien avec l'OSINT |
| Telnet (`novacorp-infra`) | `svc-sync` | `sync2026` | Jamais à deviner — capté en clair via ARP spoofing + sniffing du trafic généré par `novacorp-client` |
| Portail web (`novacorp-web`) | `test` | `test123` | Compte de recette mentionné dans l'intranet — permet de démontrer l'IDOR tout seul |
| Portail web (`novacorp-web`) | `admin` | `N0vaAdm1n#2026` | Volontairement non trivial à deviner — s'obtient par injection SQL (`' OR '1'='1' --`), pas par brute-force |

## 6. Les 7 flags à trouver

| Flag | Mission | Comment l'obtenir |
|---|---|---|
| `FLAG{osint_metadonnees_exposees}` | OSINT | Mots-clés du PDF `novacorp-brochure.pdf` (`exiftool` ou propriétés du document) |
| `FLAG{bruteforce_ssh_reussi}` | Recon / brute-force | Connexion SSH réussie sur `jdupont` (guessable via OSINT ou Hydra) → `cat flag.txt` |
| `FLAG{bruteforce_ftp_reussi}` | Recon / brute-force | Connexion FTP réussie sur `ftpuser` (Hydra générique) → `get flag.txt` |
| `FLAG{arp_spoofing_sniffing_reussi}` | Attaque réseau | Sniffer la session Telnet interceptée par ARP spoofing — le flag est lu en clair dans le trafic capté |
| `FLAG{sqli_login_bypass}` | Web — SQLi | S'authentifier comme `admin` via l'injection SQL sur `/login` (pas en devinant le mot de passe) |
| `FLAG{idor_sur_portail_client}` | Web — IDOR | Depuis n'importe quel compte, changer l'ID dans `/portal/<id>` pour atteindre `/portal/4` |
| `FLAG{command_injection_diagnostic}` | Web — injection de commande | Depuis `/diagnostic` (accès admin), injecter `127.0.0.1; cat /flag_command_injection.txt` |

## 5. Dépannage rapide

- **`docker compose build` échoue sur un paquet introuvable** : adapte le
  nom de paquet dans `infra/Dockerfile` ou `client/Dockerfile` selon la
  version de Debian/Alpine utilisée.
- **Le conteneur `novacorp-infra` redémarre en boucle** : regarde
  `docker compose logs novacorp-infra` — le plus souvent `sshd` refuse de
  démarrer si `/etc/ssh` n'a pas ses clés (rare avec l'image officielle,
  mais possible après un changement de base image).
- **Pas de trafic Telnet à sniffer** : vérifie `docker compose logs
  novacorp-client` — le script attend 10s puis boucle toutes les 20s ; si
  `novacorp-infra` n'était pas encore prêt au premier essai, le suivant
  passera.
- **ARP spoofing sans effet** : assure-toi que Kali (l'hôte) voit bien
  l'interface du bridge Docker (`ip addr show` doit montrer une interface
  avec une IP dans `10.13.0.0/24`), et que Bettercap cible bien les deux IP
  internes (`novacorp-infra` et `novacorp-client`), pas les ports publiés.
