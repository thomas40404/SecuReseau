# Examen pratique — Test d'intrusion ACME-BE (2h, hors-ligne)

**Contexte.** ACME-BE, une entreprise fictive, vous a mandaté pour un test d'intrusion complet de son infrastructure. Vous disposez d'un poste Kali avec les cibles nécessaires déjà démarrées (voir feuille jointe pour les adresses). Aucun accès Internet n'est nécessaire ni autorisé pendant l'épreuve.

Rendez vos réponses dans un rapport court (captures + commandes utilisées), dans l'ordre des missions ci-dessous.

## Mission 1 — OSINT (15 min)

Le site public d'ACME-BE est accessible sur le port 8080. Identifiez au moins deux informations sensibles qui n'auraient pas dû être exposées (métadonnées de fichiers, page non référencée, etc.).

## Mission 2 — Reconnaissance active (20 min)

Scannez les réseaux `acme_dmz` et `acme_lan`. Listez les services identifiés, leurs versions, et une vulnérabilité connue associée à l'un d'eux.

## Mission 3 — Attaque réseau (20 min)

Sur le labo fourni, interceptez une session Telnet entre deux hôtes via empoisonnement ARP. Produisez une preuve (capture) des identifiants en clair.

## Mission 4 — Sécurité web (25 min)

Sur l'application fournie, contournez l'authentification par injection SQL, puis démontrez un accès non autorisé aux données d'un autre compte (IDOR).

## Mission 5 — Exploitation (25 min)

Identifiez le service exposé, sa CVE, et obtenez une session avec les privilèges du service via Metasploit.

*(Bonus : pivotez vers le réseau interne et élevez vos privilèges sur le serveur atteint.)*

## Synthèse (10 min)

Pour chaque mission réalisée, indiquez : la cause, la catégorie OWASP/CWE correspondante, et la défense à mettre en œuvre.

## QCM théorique (optionnel)

5 questions à choix multiple sur les notions vues en TP (ARP, IDOR vs mass assignment, SYN cookies, SUID, routes Metasploit).

## Question ouverte de synthèse (optionnel)

Reprenez chacune des missions réalisées et indiquez, pour chacune, la mesure de défense qui aurait empêché ou détecté l'attaque, en la classant dans l'une des 7 tactiques D3FEND (Model, Harden, Detect, Isolate, Deceive, Evict, Restore). Terminez par une courte conclusion : si ACME-BE ne pouvait mettre en place qu'une seule de ces mesures avant les autres, laquelle choisiriez-vous, et pourquoi ?
