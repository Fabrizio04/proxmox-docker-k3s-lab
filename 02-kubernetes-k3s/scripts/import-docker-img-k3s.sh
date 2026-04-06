# Nota: Dovrai farlo sul master e su tutti i nodi (Worker 1 e 2) se vuoi che K3s possa far girare il backend ovunque.
# Se si vuole importare l'immagine solo sul Master, bisogna forzare il backend a girare lì.
sudo k3s ctr images import $1