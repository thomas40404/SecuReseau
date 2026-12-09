# Aide — Mission 2 : Reconnaissance active

*Consulter cette page retire 0.5 point sur la note finale.*

Contrairement à la mission 1 (passive, aucun paquet envoyé à la cible),
ici vous sondez activement la machine `10.13.0.20` pour cartographier sa
surface d'attaque : quels ports sont ouverts, quels services y répondent,
quelles versions tournent.

**Outil à considérer :** `nmap`, avec une détection de version (`-sV`)
pour pouvoir ensuite rechercher si une version de service correspond à
une vulnérabilité connue.

**Piste :** cette mission ne cache pas de flag dédié — c'est une étape de
renseignement qui prépare les missions 3 et 4. Notez bien tous les
services et versions trouvés.
