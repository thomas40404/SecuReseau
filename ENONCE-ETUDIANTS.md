# Examen pratique — Test d'intrusion NovaCorp (2h)

**Contexte.** NovaCorp, une entreprise fictive, vous a mandaté pour un test
d'intrusion interne. Vous disposez d'un poste Kali, d'un accès réseau vers
l'infrastructure de NovaCorp, et d'un dossier de documents visiblement mal
protégés retrouvé sur un partage réseau. Aucun accès Internet n'est
nécessaire ni autorisé pendant l'épreuve.

Rendez vos réponses dans un rapport court (captures + commandes utilisées),
dans l'ordre des missions ci-dessous. **Chaque mission cache un flag au
format `FLAG{...}`** : notez-le dans votre rapport comme preuve que la
mission est réussie, en plus des captures/commandes.

## Mission 1 — Reconnaissance passive (OSINT) — 15 min

Un dossier de partage réseau mal protégé a été repéré à l'adresse
`http://10.13.0.10/`. Analysez les documents qui s'y trouvent et identifiez :
- le nom d'un employé probablement responsable de la fuite ;
- le logiciel utilisé pour créer un des documents ;
- une localisation géographique ;
- **un flag caché dans les métadonnées d'un des documents.**

## Mission 2 — Reconnaissance active (20 min)

Un serveur interne est visible à l'adresse `10.13.0.20`. Scannez-le et
identifiez les services qui tournent, leurs versions, et toute
vulnérabilité connue associée.

## Mission 3 — Attaque réseau (25 min)

Un deuxième poste interne (`10.13.0.21`) communique régulièrement avec le
serveur de la Mission 2. Interceptez ce trafic et récupérez tout élément
sensible qui y circulerait en clair — **y compris un flag.**

## Mission 4 — Brute-force (20 min)

En vous appuyant sur ce que vous avez trouvé, tentez de vous authentifier
sur un des services réseau du serveur `10.13.0.20`. Si nécessaire,
effectuez un brute-force ciblé plutôt qu'exhaustif. **Une fois connecté,
un flag vous attend dans le répertoire de l'utilisateur.**

## Mission 5 — Sécurité applicative web (30 min)

Le portail client de NovaCorp est accessible à l'adresse
`http://10.13.0.30/`. Trouvez au moins trois failles distinctes, chacune
donnant accès à un flag différent :
- contourner l'authentification par injection SQL ;
- consulter les données d'un autre client que le vôtre (IDOR) ;
- exécuter une commande sur le serveur.

## Synthèse (10 min)

Pour chaque faille trouvée, indiquez : la cause, la catégorie OWASP/CWE
correspondante, et la défense à mettre en œuvre. Récapitulez aussi les
flags trouvés (7 au total, un par sous-mission).
