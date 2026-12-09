# Aide — Mission 4 : Brute-force

*Consulter cette page retire 0.5 point sur la note finale.*

En vous appuyant sur ce que vous avez trouvé dans les missions
précédentes (nom d'utilisateur probable en mission 1, services ouverts en
mission 2), tentez de vous authentifier sur un des services réseau du
serveur `10.13.0.20`.

Deux approches à distinguer, selon le service visé :
- un **brute-force ciblé** (vous connaissez déjà l'utilisateur, vous
  testez un dictionnaire de mots de passe restreint ou construit à partir
  d'indices trouvés en mission 1) ;
- un **brute-force générique** (vous ne savez rien a priori, vous testez
  des couples identifiant/mot de passe faibles ou par défaut).

**Outil à considérer :** `hydra`, en adaptant le module au service visé
(SSH, FTP, …).

**Piste :** une fois connecté, un flag se trouve dans le répertoire
personnel de l'utilisateur (ou le répertoire FTP accessible).
