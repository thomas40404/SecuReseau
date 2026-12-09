# Aide — Mission 3 : Attaque réseau

*Consulter cette page retire 0.5 point sur la note finale.*

Sur un réseau local commuté (switché), le trafic d'une autre machine ne
vous arrive normalement pas — sauf si vous détournez ce trafic vers vous.

**Technique attendue :** une attaque de type **ARP spoofing** (usurpation
de la table ARP d'une ou des deux machines pour vous placer en position
d'intercepteur), suivie d'une capture/analyse du trafic intercepté entre
`10.13.0.20` et `10.13.0.21`.

**Outils à considérer :** `bettercap` (ou `arpspoof` +
`tcpdump`/`Wireshark`).

**Piste :** vérifiez quel protocole est utilisé pour cette communication —
un protocole non chiffré transmettra tout en clair, identifiants compris,
et le flag s'y trouve directement.
