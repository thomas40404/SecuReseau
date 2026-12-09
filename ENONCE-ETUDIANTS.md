# Examen pratique — Test d'intrusion NovaCorp (2h)

**Contexte.** NovaCorp, une entreprise fictive, vous a mandaté pour un test
d'intrusion interne. Vous disposez d'un poste Kali, d'un accès réseau vers
l'infrastructure de NovaCorp, et d'un dossier de documents visiblement mal
protégés retrouvé sur un partage réseau. Aucun accès Internet n'est
nécessaire ni autorisé pendant l'épreuve.

**Comment travailler.** Les 5 missions s'enchaînent logiquement : chaque
mission réussie vous donne une information (identifiant, mot de passe,
service à cibler) qui sert pour la mission suivante. Si vous êtes bloqués
sur une mission, relisez vos notes des missions précédentes avant de
chercher ailleurs — l'indice est presque toujours déjà en votre possession.

**Rendu attendu.** Un rapport court par mission, contenant :
- les commandes exactes utilisées (pas seulement le résultat) ;
- une capture d'écran ou un extrait de sortie terminal à l'appui ;
- le flag trouvé, copié tel quel (`FLAG{...}`).

**Chaque mission cache un flag au format `FLAG{...}`** : il ne remplace pas
les captures/commandes, il s'ajoute comme preuve supplémentaire que la
mission est réussie. 7 flags sont à trouver au total.

---

## Mission 1 — Reconnaissance passive (OSINT) — 15 min

Un dossier de partage réseau mal protégé a été repéré à l'adresse
`http://10.13.0.10/`. Avant toute attaque technique, un bon pentester
commence toujours par regarder ce qui traîne publiquement : ici, des
documents (PDF, DOCX, image) accessibles sans authentification.

Les fichiers eux-mêmes ne contiennent pas forcément d'information utile en
apparence, mais leurs **métadonnées** (auteur, logiciel utilisé, date de
création, mots-clés, position GPS pour une photo) en révèlent souvent
beaucoup plus que ce que l'auteur du document imaginait. C'est une classe
de vulnérabilité réelle et fréquente (fuite d'information, cf. OWASP /
CWE-200).

Outils à considérer : `curl`/navigateur pour récupérer les documents,
`exiftool` ou `mat2` pour en inspecter les métadonnées.

À identifier :
- le nom d'un employé probablement responsable de la fuite ;
- le logiciel utilisé pour créer un des documents ;
- une localisation géographique ;
- **un flag caché dans les métadonnées d'un des documents.**

## Mission 2 — Reconnaissance active (20 min)

Un serveur interne est visible à l'adresse `10.13.0.20`. Contrairement à la
mission 1 (passive, aucun paquet envoyé à la cible), ici vous **sondez
activement** la machine pour cartographier sa surface d'attaque : quels
ports sont ouverts, quels services y répondent, quelles versions tournent.

Outil à considérer : `nmap`, avec une détection de version (`-sV`) pour
pouvoir ensuite rechercher si une version de service correspond à une
vulnérabilité connue.

À identifier :
- les services qui tournent sur `10.13.0.20` et leurs versions ;
- toute vulnérabilité connue associée à l'une de ces versions ;
- de quoi orienter la suite : quel service semble le plus prometteur à
  attaquer en premier (indice : regardez le nom d'utilisateur trouvé en
  mission 1).

Cette mission ne cache pas de flag dédié — c'est une étape de
renseignement qui prépare les missions 3 et 4.

## Mission 3 — Attaque réseau (25 min)

Un deuxième poste interne (`10.13.0.21`) communique régulièrement avec le
serveur de la Mission 2. Sur un réseau local commuté (switché), le trafic
d'une autre machine ne vous arrive normalement pas — sauf si vous
détournez ce trafic vers vous.

Technique attendue : une attaque de type **ARP spoofing** (usurpation de
la table ARP d'une ou des deux machines pour vous placer en position
d'intercepteur — attaque de type *Man-in-the-Middle*), suivie d'une
capture/analyse du trafic intercepté.

Outils à considérer : `bettercap` (ou `arpspoof` + `tcpdump`/`Wireshark`).
Pensez à vérifier *quel protocole* est utilisé pour cette communication :
un protocole non chiffré transmettra tout en clair, identifiants compris.

À identifier :
- le protocole utilisé et pourquoi il est vulnérable à l'interception ;
- les identifiants ou informations sensibles qui transitent en clair ;
- **un flag visible dans le contenu intercepté.**

## Mission 4 — Brute-force (20 min)

En vous appuyant sur ce que vous avez trouvé dans les missions
précédentes (nom d'utilisateur probable en mission 1, services ouverts en
mission 2), tentez de vous authentifier sur un des services réseau du
serveur `10.13.0.20`.

Deux approches à distinguer, choisissez celle adaptée à chaque service :
- un **brute-force ciblé** (vous connaissez déjà l'utilisateur, vous
  testez un dictionnaire de mots de passe restreint ou construit à partir
  d'indices trouvés en mission 1) ;
- un **brute-force générique** (vous ne savez rien a priori, vous testez
  des couples identifiant/mot de passe faibles ou par défaut).

Outil à considérer : `hydra`, en adaptant le module au service visé (SSH,
FTP, …).

À identifier :
- des identifiants valides pour au moins un service ;
- **un flag présent dans le répertoire personnel de l'utilisateur une
  fois connecté**, pour chacun des deux services compromis.

## Mission 5 — Sécurité applicative web (30 min)

Le portail client de NovaCorp est accessible à l'adresse
`http://10.13.0.30/`. C'est une application web classique (page de
connexion, espace client affichant des factures, un outil de diagnostic
réseau pour l'administrateur) — et elle contient plusieurs failles
indépendantes, chacune donnant accès à un flag différent.

Pour chaque faille, demandez-vous : *qu'est-ce que l'application fait
confiance sans le vérifier ?*

- **Injection SQL (contournement d'authentification).** Le formulaire de
  connexion construit-il sa requête en concaténant directement vos
  entrées ? Que se passe-t-il si vous injectez une syntaxe SQL dans le
  champ identifiant ou mot de passe plutôt qu'un simple texte ?
- **IDOR (Insecure Direct Object Reference).** Une fois connecté à votre
  propre compte, l'URL de votre espace client contient un identifiant
  numérique. L'application vérifie-t-elle que cet identifiant correspond
  bien à vous avant d'afficher les données, ou se contente-t-elle de
  retourner ce qu'on lui demande ?
- **Injection de commande.** L'outil de diagnostic réseau (visible côté
  administrateur) exécute une commande système à partir d'une adresse que
  vous fournissez. Le serveur distingue-t-il une adresse légitime d'un
  texte contenant des métacaractères shell (`;`, `&&`, `|`) ?

Pour chacune des trois failles, retrouvez le flag qui lui est associé.

## Synthèse (10 min)

Pour chaque faille trouvée au fil des 5 missions, indiquez dans votre
rapport : la cause technique, la catégorie OWASP/CWE correspondante, et la
défense concrète qui aurait empêché ou détecté l'attaque. Récapitulez
enfin l'ensemble des flags trouvés (7 au total, un par sous-mission).
