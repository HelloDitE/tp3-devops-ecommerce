# 🚀 TP3 : Déploiement Automatisé d'une API E-commerce

Ce projet implémente une chaîne de déploiement **Infrastructure as Code (IaC)** et **Configuration as Code (CaC)** complète. L'objectif est de déployer une API Flask conteneurisée sur une instance AWS EC2 de manière totalement automatisée.

## 🏗️ Architecture du Projet

Le projet utilise une orchestration en couches :

1. **Terraform** : Provisionne l'infrastructure sur AWS (EC2, Security Group, Key Pair).
2. **Python (Orchestrateur)** : Récupère les données de Terraform, génère dynamiquement l'inventaire Ansible et lance le déploiement.
3. **Ansible** : Prépare l'hôte distant (installation de Docker) et déploie l'application.
4. **Docker** : Encapsule l'API Flask pour garantir la portabilité.

---

## 📂 Structure des Fichiers

```text
tp3/
├── terraform/          # Infrastructure AWS
│   ├── main.tf         # Définition des ressources
│   ├── variables.tf    # Paramètres (Région, Type d'instance)
│   ├── outputs.tf      # Données exportées (IP, Ports)
│   └── keys/           # Clés SSH (Générées localement)
├── ansible/            # Configuration logicielle
│   ├── playbook.yml    # Recette de déploiement
│   └── inventory.ini   # Généré par le script Python
├── pipeline/           # Orchestration
│   └── deploy.py       # Script Python principal
└── web/                # Application
    ├── app.py          # API Flask
    ├── requirements.txt
    └── Dockerfile      # Image de l'application

```

---

## 🛠️ Prérequis

Avant de lancer le projet, assurez-vous d'avoir :

* Un compte **AWS** (Free Tier recommandé).
* **Terraform** installé.
* **Ansible** installé sur votre environnement (WSL/Linux).
* **Python 3** avec les bibliothèques standard.
* **AWS CLI** configuré avec vos accès (`aws configure`).

---

## 🚀 Utilisation

### 1. Préparation des clés SSH

Générez la paire de clés nécessaire pour la connexion SSH à l'instance EC2 (à faire une seule fois) :

```bash
mkdir -p terraform/keys
ssh-keygen -t rsa -f terraform/keys/id_rsa -N ""

```

### 2. Initialisation de l'infrastructure

```bash
cd terraform
terraform init
terraform apply -auto-approve

```

### 3. Déploiement automatisé

Lancez le script d'orchestration Python qui fait le lien entre l'infrastructure et la configuration :

```bash
cd ../pipeline
python3 deploy.py

```

### 4. Test de l'application

Une fois le script terminé, récupérez l'IP publique affichée par Terraform et testez dans votre navigateur :

```text
http://<VOTRE_IP_PUBLIQUE>:5000

```

---

## 📋 Contraintes de Sécurité & Free Tier

* **Coûts** : Utilisation exclusive d'instances `t3.micro` (éligibles AWS Free Tier).
* **Sécurité** :
* Les fichiers sensibles (`.tfstate`, `id_rsa`) sont exclus du dépôt via le `.gitignore`.
* Le Security Group ouvre uniquement les ports 22 (SSH) et 5000 (API).



## 🧹 Nettoyage

Pour éviter toute facturation inutile, détruisez les ressources après usage :

```bash
cd terraform
terraform destroy -auto-approve

```

---

### Auteur

* **Elodie** - *Projet DevOps / TP3*
