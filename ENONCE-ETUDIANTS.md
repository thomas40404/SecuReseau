# Examen pratique — Test d'intrusion NovaCorp (2h)

**Contexte.** NovaCorp, une entreprise fictive, vous a mandaté pour un test
d'intrusion interne. Vous disposez d'un poste Kali, d'un accès réseau vers
l'infrastructure de NovaCorp, et d'un dossier de documents visiblement mal
protégés retrouvé sur un partage réseau. Aucun accès Internet n'est
nécessaire ni autorisé pendant l'épreuve.

**Rendu attendu.** Un rapport court par mission, contenant les commandes
exactes utilisées, une capture ou un extrait de sortie terminal à l'appui,
et le flag trouvé (`FLAG{...}`) copié tel quel. 7 flags sont à trouver au
total, un par sous-mission.

**Pages d'aide.** Pour chaque mission, une page d'aide est disponible sur
demande auprès du surveillant (outils à utiliser, piste de réflexion).
**Chaque page d'aide consultée retire 0.5 point sur la note finale de
l'examen.** Une mission peut être résolue sans consulter sa page d'aide ;
la consultation reste à votre discrétion.

---

## Mission 1 — Reconnaissance passive (OSINT) — 15 min

Un dossier de partage réseau mal protégé a été repéré à l'adresse
`http://10.13.0.10/`. Analysez les documents qui s'y trouvent et identifiez :
- le nom d'un employé probablement responsable de la fuite ;
- le logiciel utilisé pour créer un des documents ;
- une localisation géographique ;
- **un flag caché dans les métadonnées d'un des documents.**

*Page d'aide disponible : AIDE-MISSION-1.md*

## Mission 2 — Reconnaissance active (20 min)

Un serveur interne est visible à l'adresse `10.13.0.20`. Scannez-le et
identifiez les services qui tournent, leurs versions, et toute
vulnérabilité connue associée.

*Page d'aide disponible : AIDE-MISSION-2.md*

## Mission 3 — Attaque réseau (25 min)

Un deuxième poste interne (`10.13.0.21`) communique régulièrement avec le
serveur de la Mission 2. En utilisant **bettercap**, interceptez ce trafic
et récupérez tout élément sensible qui y circulerait en clair — **y
compris un flag.**

*Page d'aide disponible : AIDE-MISSION-3.md*

## Mission 4 — Brute-force (20 min)

En vous appuyant sur ce que vous avez trouvé, tentez de vous authentifier
sur un des services réseau du serveur `10.13.0.20`. Si nécessaire,
effectuez un brute-force ciblé plutôt qu'exhaustif. **Une fois connecté,
un flag vous attend dans le répertoire de l'utilisateur.**

*Page d'aide disponible : AIDE-MISSION-4.md*

## Mission 5 — Sécurité applicative web (30 min)

Le portail client de NovaCorp est accessible à l'adresse
`http://10.13.0.30/`. Trouvez au moins trois failles distinctes, chacune
donnant accès à un flag différent :
- contourner l'authentification par injection SQL ;
- consulter les données d'un autre client que le vôtre (IDOR) ;
- exécuter une commande sur le serveur.

*Page d'aide disponible : AIDE-MISSION-5.md*

## Synthèse (10 min)

Pour chaque faille trouvée, indiquez : la cause, la catégorie OWASP/CWE
correspondante, et la défense à mettre en œuvre. Récapitulez aussi les
flags trouvés (7 au total, un par sous-mission).
