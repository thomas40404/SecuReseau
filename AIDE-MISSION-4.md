# Aide — Mission 4 : Sécurité applicative web

*Consulter cette page retire 0.5 point sur la note finale.*

Le portail client de NovaCorp (`http://10.13.0.30/`) contient plusieurs
failles indépendantes. Pour chacune, demandez-vous : *qu'est-ce que
l'application fait confiance sans le vérifier ?*

- **Injection SQL (contournement d'authentification).** Le formulaire de
  connexion construit-il sa requête en concaténant directement vos
  entrées ? Que se passe-t-il si vous injectez une syntaxe SQL dans le
  champ identifiant ou mot de passe plutôt qu'un simple texte ?
- **IDOR (Insecure Direct Object Reference).** Une fois connecté à votre
  propre compte, l'URL de votre espace client contient un identifiant
  numérique. L'application vérifie-t-elle que cet identifiant correspond
  bien à vous avant d'afficher les données ?
- **Injection de commande.** L'outil de diagnostic réseau (côté
  administrateur) exécute une commande système à partir d'une adresse que
  vous fournissez. Le serveur distingue-t-il une adresse légitime d'un
  texte contenant des métacaractères shell (`;`, `&&`, `|`) ?

**Piste :** chacune des trois failles donne accès à un flag différent.
