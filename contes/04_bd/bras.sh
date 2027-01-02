#!/bin/bash
# bras.sh : contrôle de tous les bras du film (4 parts) ; affiche les mouvements trop brusques
cd "$(dirname "$0")"; export NODE_PATH=$(npm root -g); D=$(mktemp -d)
for g in 0 1 2 3; do node controle_bras.js $((g*2013)) $((g*2013+2013)) > $D/$g & done; wait
cat $D/? | grep coude
