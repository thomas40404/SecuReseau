# Aide — Mission 1 : Reconnaissance passive (OSINT)

*Consulter cette page retire 0.5 point sur la note finale.*

Avant toute attaque technique, un bon pentester commence toujours par
regarder ce qui traîne publiquement : ici, des documents (PDF, DOCX,
image) accessibles sans authentification sur `http://10.13.0.10/`.

Les fichiers eux-mêmes ne contiennent pas forcément d'information utile en
apparence, mais leurs **métadonnées** (auteur, logiciel utilisé, date de
création, mots-clés, position GPS pour une photo) en révèlent souvent
beaucoup plus que ce que l'auteur du document imaginait.

**Outils à considérer :** `curl` ou un navigateur pour récupérer les
documents, `exiftool` ou `mat2` pour en inspecter les métadonnées.

**Piste :** le flag se trouve dans l'un des champs de métadonnées d'un des
documents — pas dans son contenu visible.
