# Corrigé — Examen "ACME-BE" (2h)

**Ne pas distribuer aux étudiants.**

## Mission 1 — OSINT (15 min)

Métadonnées des fichiers dans `site/files/` (auteur, logiciel, parfois GPS), page `interne-old/index.html` non liée mais accessible, `robots.txt` révélant un chemin "caché".

## Mission 2 — Recon réseau (20 min)

Services `httpd` (Apache 2.4.49 vulnérable à CVE-2021-41773, path traversal), SSH/SMB à identifiants faibles, MySQL, SNMP (communauté publique lisible).

## Mission 3 — Attaque réseau (20 min)

ARP poisoning bidirectionnel (SEED labo ARP_Attack), interception Telnet en clair.

## Mission 4 — Web (25 min)

`' OR '1'='1' --` sur le login Juice Shop ; changement d'identifiant de panier/commande pour accéder aux données d'un autre compte (IDOR, sans lien avec la SQLi).

## Mission 5 — Exploitation (25 min)

`CVE-2023-46604` (ActiveMQ OpenWire), module `exploit/multi/misc/apache_activemq_rce_cve_2023_46604`, session root obtenue.

Bonus (pivot complet) : `route add`, SSH faible (`jump`/`jump3r!`), SUID `find` (GTFOBins), lecture `/etc/shadow` + base MySQL interne.

## Synthèse — tableau défense

| Faille | CWE / OWASP | Cause | Défense |
|---|---|---|---|
| Métadonnées exposées | A01 (classification) | Documents non nettoyés avant diffusion | `mat2` / nettoyage systématique avant publication |
| Apache obsolète (path traversal) | A06 Vulnerable Components | Version non patchée | Patch management à jour |
| Identifiants en clair (Telnet) | A02 Cryptographic Failures | Protocole non chiffré | Remplacer par SSH/TLS |
| SQL injection | A03 Injection | Requête construite par concaténation | Requêtes préparées / ORM |
| IDOR | A01 Broken Access Control | Pas de vérification d'appartenance de l'objet | Vérifier l'autorisation à chaque requête, deny by default |
| RCE ActiveMQ | A06 Vulnerable Components | CVE connue non patchée | Patch management, non-exposition directe du service |
| Pivot / absence de segmentation | — | Aucun filtrage entre zones réseau | Segmentation réseau réelle, bastion dédié |
| Élévation SUID | — | Bit SUID mal posé sur `find` | Principe du moindre privilège, audit régulier des SUID |

## QCM théorique — réponses

1. b) Une réponse ARP gratuite ne peut que mettre à jour une entrée existante, jamais en créer une nouvelle.
2. b) IDOR = accès à un objet via son identifiant ; mass assignment = champs acceptés sans liste blanche à l'écriture.
3. b) Les SYN cookies encodent l'état dans le SYN-ACK lui-même, sans allouer de mémoire pour les connexions en attente.
4. b) Un binaire SUID s'exécute avec les droits de son propriétaire.
5. b) La route Metasploit n'existe que pour les modules Metasploit ; les autres programmes du système l'ignorent.

## Question ouverte de synthèse — corrigé indicatif

| Mission | Attaque menée | Défense principale | Tactique D3FEND |
|---|---|---|---|
| OSINT | Métadonnées de fichiers exposées | Nettoyage systématique des métadonnées avant publication (`mat2`), sensibilisation | **Harden** |
| Recon | Service Apache obsolète, bannières verbeuses, identifiants faibles | Patch management à jour, masquage des bannières, politique de mots de passe forts | **Harden** |
| Attaque réseau | Empoisonnement ARP, interception Telnet en clair | Dynamic ARP Inspection, remplacement de Telnet par SSH | **Harden** + **Detect** |
| Web (SQLi, IDOR) | Requête construite par concaténation, absence de vérification d'autorisation | Requêtes préparées / ORM, contrôle d'autorisation systématique | **Harden** |
| Exploitation | Service exposé non patché, absence de segmentation, SUID mal posé | Patch management, segmentation réseau réelle, audit des SUID | **Harden** + **Isolate** |

**Conclusion attendue** : aucune mesure unique ne couvre tout, mais si une seule devait être priorisée, le patch management / la mise à jour des versions (tactique Harden) aurait cassé le plus grand nombre de ces attaques à la source — sans empêcher à lui seul l'OSINT ou l'IDOR, ce qui illustre la défense en profondeur. Une réponse argumentant différemment (par exemple en faveur de la segmentation réseau) doit être acceptée si bien justifiée.

## Barème indicatif (/20)

- OSINT : 2 points
- Recon : 3 points
- Attaque réseau : 3 points
- Web : 4 points (SQLi 2, IDOR 2)
- Exploitation : 4 points (identification CVE 1, session obtenue 3 ; bonus pivot complet +3 hors barème)
- Synthèse (tableau défense) : 2 points
- QCM (si fait) : 1 point bonus
- Question ouverte (si faite) : 1 point bonus
