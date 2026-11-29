#!/bin/bash
# Attend que novacorp-infra soit prêt, puis rejoue une session Telnet
# toutes les ~20 secondes pendant toute la durée de l'examen.

sleep 10
while true; do
  /telnet-session.exp >/tmp/last-session.log 2>&1 || true
  sleep 20
done
