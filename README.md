# 🚀 Proxmox Docker & K3s Lab

Questo repository documenta l'evoluzione di un'infrastruttura di microservizi: dal deployment singolo su **Docker Compose** alla gestione di un cluster **Kubernetes (K3s)** ad alta disponibilità, il tutto virtualizzato su **Proxmox VE**.

## 🏗️ L'Infrastruttura Hardware
Il laboratorio gira su un nodo Proxmox dedicato, configurato con 3 macchine virtuali Ubuntu Server:
* **k8s-master**: 2 CPU / 3 GB RAM (Control Plane)
* **k8s-worker-1**: 1 CPU / 2.5 GB RAM
* **k8s-worker-2**: 1 CPU / 2.5 GB RAM

---

## 📂 Struttura del Progetto

### 🔹 01. Docker Compose

* **Redis** come sistema di caching.
* **PostgreSQL** per la persistenza dei dati.
* **MongoDB** per la gestione dei log.
* **Proxy-Network** per la comunicazione Frontend / Backend.
* **Data-Network** per la comunicazione interna tra i container.
* **Monitoring**: Controllo visivo dei container tramite **Portainer CE**.

### 🔹 02. Kubernetes K3s

* **Orchestrazione**: Gestione di Pod, Deployment e Service.
* **Networking & Ingress**: Esposizione dell'app tramite **Traefik Ingress Controller** sull'host `app.local`.
* **Security**: Gestione delle credenziali sensibili (password DB) tramite **Kubernetes Secrets**.
* **Storage**: Persistenza dei dati garantita da **Persistent Volume Claims (PVC)**.
* **Monitoring**: Controllo visivo del cluster tramite **Portainer CE**.

---

## 🛠️ Stack Tecnologico
* **OS/Virt**: Proxmox VE, Ubuntu Server 22.04
* **Container**: Docker, K3s (Kubernetes).
* **Backend**: FastAPI (Python).
* **Database**: PostgreSQL, MongoDB.
* **Caching**: Redis.
* **Reverse Proxy / Load Balancer**: Traefik.