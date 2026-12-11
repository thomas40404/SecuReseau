# Corrigé — Examen "NovaCorp" (2h)

**Ne pas distribuer aux étudiants.**

## Phase 1 — OSINT (20 min)

Source : `http://10.13.0.10/` (ou `localhost:8081`), dossier "fuite" sans
authentification.

- `docs/note-interne-migration.docx` → propriétés du fichier (clic droit →
  Propriétés, ou `exiftool`/`mat2 -d`) : auteur **Julien Dupont**.
- `docs/novacorp-brochure.pdf` → métadonnées : auteur `J. Dupont`, créateur
  `Adobe Acrobat Pro`, mot-clé **`Julien1991`** glissé dans les Keywords —
  indice le plus direct, trouvable en 2 minutes avec `exiftool`. Le champ
  Keywords contient aussi directement **`FLAG{osint_metadonnees_exposees}`**.
- `docs/equipe-it-novacorp.jpg` → EXIF GPS pointant sur **Louvain-la-Neuve**
  + champ Artist "Julien Dupont".
- `intranet.html` → confirme le prénom (annuaire), le motif de mot de passe
  ("prénom + année de naissance"), et révèle l'existence du portail client
  (`client.novacorp.local`) + le compte de recette `test/test123`.

**Attendu** : nom complet de l'auteur, logiciel, ville, et surtout le
rapprochement "le compte SSH `jdupont` doit suivre ce motif" — utile pour
la phase brute-force.

## Phase 2 — Recon réseau (25 min)

```
nmap -sS -sV -O --script vuln -p- 10.13.0.20
```

Attendu : deux services identifiés (FTP bannière `vsFTPd 2.3.4`, SSH
OpenSSH). La bannière vsFTPd 2.3.4 est volontairement un clin d'œil à une
CVE connue (CVE-2011-2523, backdoor) — exercice de
reconnaissance/identification via `searchsploit vsftpd`, pas d'exploitation
réelle attendue ici (c'est une bannière, pas le vrai binaire vulnérable).

## Phase 3 — Brute-force (25 min)

```
hydra -l jdupont -P wordlist-prenoms-annees.txt ssh://10.13.0.20
```

Si la phase OSINT a été bien menée, le mot de passe `Julien1991` est déjà
connu et cette étape sert juste à le confirmer/formaliser. Sinon, une
wordlist construite sur le motif "Prénom+Année" (ex. générée avec un
script combinant prénoms courants + années 1980-2000) doit le retrouver.
Une fois connecté (`ssh jdupont@10.13.0.20`), `cat flag.txt` donne
**`FLAG{bruteforce_ssh_reussi}`**.

Prévoir aussi, en secours pour un groupe bloqué, une cible plus "bête" :
```
hydra -l ftpuser -P /usr/share/wordlists/rockyou.txt ftp://10.13.0.20
```
(`ftp2024` est dans rockyou.txt — brute-force classique sans lien OSINT.)
Une fois connecté en FTP, `get flag.txt` donne **`FLAG{bruteforce_ftp_reussi}`**.

## Phase 4 — OWASP web (40 min)

Cible : `http://10.13.0.30/`

1. **SQL injection** sur `/login` : `username = admin' --`, mot de passe
   quelconque → connecté en tant qu'admin (id 4), la page affiche alors
   **`FLAG{sqli_login_bypass}`** (ce flag n'apparaît que si la session est
   réellement authentifiée comme admin — pas en consultant `/portal/4` en
   IDOR depuis un autre compte).
2. **IDOR** sur `/portal/<id>` : connecté avec n'importe quel compte (même
   `test/test123`), changer l'URL en `/portal/4` → révèle la note interne
   avec le flag `FLAG{idor_sur_portail_client}`. Ne nécessite PAS la SQLi.
3. **Injection de commande** sur `/diagnostic` (accessible uniquement une
   fois connecté en tant qu'admin, donc après la SQLi) : champ "Hôte à
   tester" → `127.0.0.1; cat /flag_command_injection.txt` donne
   **`FLAG{command_injection_diagnostic}`** (ou `127.0.0.1 && id` pour
   une simple preuve d'exécution).

## Synthèse (10 min)

| Faille | CWE / OWASP | Cause | Défense |
|---|---|---|---|
| Métadonnées exposées | A01 (classification) | Documents non nettoyés avant diffusion | `mat2`/nettoyage systématique avant publication |
| Service mal configuré, bannière verbeuse | A05 Security Misconfiguration | Bannière par défaut non modifiée | Masquer les bannières, mettre à jour les versions |
| Mot de passe prévisible / absence de limitation | A07 Authentication Failures | Politique de mot de passe faible, pas de rate limiting | Politique forte + MFA + rate limiting |
| SQL injection | A03 Injection | Requête construite par concaténation | Requêtes préparées / ORM |
| IDOR | A01 Broken Access Control | Pas de vérification d'appartenance de l'objet | Vérifier l'autorisation à chaque requête, deny by default |
| Injection de commande | A03 Injection | Entrée utilisateur passée à un shell | Éviter `shell=True`, whitelister les entrées |

## Récapitulatif des 6 flags

| Flag | Mission |
|---|---|
| `FLAG{osint_metadonnees_exposees}` | OSINT |
| `FLAG{bruteforce_ssh_reussi}` | Brute-force SSH |
| `FLAG{bruteforce_ftp_reussi}` | Brute-force FTP |
| `FLAG{sqli_login_bypass}` | Web — SQLi |
| `FLAG{idor_sur_portail_client}` | Web — IDOR |
| `FLAG{command_injection_diagnostic}` | Web — injection de commande |

## Barème indicatif (/20)

- OSINT : 3 points (auteur + ville + lien avec le motif de mot de passe)
- Recon : 4 points (2 services identifiés + CVE/bannière documentée)
- Brute-force : 4 points (mot de passe SSH ou FTP trouvé + commande correcte)
- Web : 7 points (SQLi 3, IDOR 2, Command Injection 2)
- Synthèse : 2 points (tableau complet et cohérent)

**Pages d'aide.** Une page d'aide par mission est disponible sur demande
(`AIDE-MISSION-1.md` à `AIDE-MISSION-4.md`), à remettre au surveillant qui
coche les pages consultées par groupe. **Chaque page consultée retire 0.5
point** sur la note finale (déduction appliquée après calcul du barème
ci-dessus, cumulable sur les 4 missions, donc jusqu'à -2 pts au total).
