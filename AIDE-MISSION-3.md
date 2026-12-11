# Aide — Mission 3 : Attaque réseau

*Consulter cette page retire 0.5 point sur la note finale.*

Sur un réseau local commuté (switché), le trafic d'une autre machine ne
vous arrive normalement pas — sauf si vous détournez ce trafic vers vous.

**Technique attendue :** une attaque de type **ARP spoofing** (usurpation
de la table ARP d'une ou des deux machines pour vous placer en position
d'intercepteur), suivie d'une capture/analyse du trafic intercepté entre
`10.13.0.20` et `10.13.0.21`, réalisée avec **bettercap**.

## Utiliser bettercap

1. **Identifier votre interface réseau** (celle sur le même segment que
   `10.13.0.20`/`10.13.0.21`) :
   ```
   ip a
   ```
   Repérez le nom de l'interface (`eth0`, `br-xxxx`, …).

2. **Lancer bettercap sur cette interface** :
   ```
   sudo bettercap -iface <votre_interface>
   ```
   Vous arrivez dans la console interactive de bettercap (`» `).

3. **Vérifier que les deux machines sont visibles** :
   ```
   net.probe on
   net.show
   ```
   Vous devez voir `10.13.0.20` et `10.13.0.21` dans la liste.

4. **Cibler précisément les deux machines pour le spoofing** (évite de
   perturber tout le réseau) :
   ```
   set arp.spoof.targets 10.13.0.20,10.13.0.21
   set arp.spoof.fullduplex true
   ```

5. **Démarrer le spoofing ARP** :
   ```
   arp.spoof on
   ```
   À partir de là, le trafic entre les deux machines transite par vous.

6. **`net.sniff` ne suffit pas pour lire le contenu.** La console de
   bettercap ne décode pas le protocole Telnet : avec `net.sniff on` (même
   avec `set net.sniff.verbose true`), vous ne verrez que des lignes du
   type `tcp 10.13.0.21:xxxx > 10.13.0.20:telnet 32 bytes` — la taille des
   paquets, jamais leur contenu. Pour lire réellement la session (et donc
   le flag), **capturez en parallèle avec `tcpdump`**, dans un second
   terminal, pendant que le spoofing ARP tourne dans le premier :
   ```
   sudo tcpdump -i <votre_interface> port 23 -w capture_mission3.pcap
   ```
   Laissez tourner 20 à 30 secondes : `novacorp-client` (10.13.0.21) se
   reconnecte périodiquement à `novacorp-infra` (10.13.0.20) — c'est cette
   connexion qu'il faut intercepter. Arrêtez avec `Ctrl+C`.

7. **Ouvrir la capture dans Wireshark** et lire la session en clair :
   ```
   wireshark capture_mission3.pcap
   ```
   Clic droit sur un paquet du port 23 → **Follow → TCP Stream**. Vous
   obtenez la session Telnet complète et lisible (identifiant, mot de
   passe, commande `cat flag.txt` et sa sortie, flag compris).

8. **Arrêter proprement** bettercap une fois le flag récupéré :
   ```
   arp.spoof off
   ```
   (`Ctrl+C` puis `quit` pour sortir de bettercap.)

**Piste :** vérifiez quel protocole est utilisé pour cette communication —
un protocole non chiffré transmettra tout en clair, identifiants compris,
et le flag s'y trouve directement dans la suite de la session interceptée.

**Si `arp.spoof` répète `could not find spoof targets` ou que les
endpoints apparaissent/disparaissent sans arrêt dans `net.show` :** ce
n'est pas forcément bloquant. Si vous lancez bettercap directement sur
l'interface du bridge Docker (celle visible dans `ip a`, de la forme
`br-xxxxxxxx`), vous voyez déjà tout le trafic qui traverse ce bridge,
avec ou sans ARP spoofing réussi — la capture `tcpdump` ci-dessus
fonctionnera donc même si `arp.spoof` ne se stabilise jamais.
