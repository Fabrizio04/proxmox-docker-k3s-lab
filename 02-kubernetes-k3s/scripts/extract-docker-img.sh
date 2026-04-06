# Comando per estrazione immagine docker per kubernetes.
# Per immagine distrubuite pubblicamente, usare Docker Hub o altro registro.
docker save $1:latest > $1.tar