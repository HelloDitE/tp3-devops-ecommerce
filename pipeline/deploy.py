import subprocess
import json
import os

def get_terraform_outputs():
    tf_dir = "../terraform"
    print("🔍 [1/3] Lecture des outputs Terraform...")
    result = subprocess.run(["terraform", "output", "-json"], cwd=tf_dir, capture_output=True, text=True)
    if result.returncode != 0:
        print("❌ Erreur Terraform"); exit(1)
    return json.loads(result.stdout)

def generate_ansible_inventory(outputs):
    print("📝 [2/3] Génération de l'inventaire Ansible...")
    ip = outputs['api_public_ip']['value']
    key_path = "../terraform/keys/id_rsa"
    # On ajoute le chemin absolu pour éviter les soucis
    key_path_abs = os.path.abspath(os.path.join(os.path.dirname(__file__), key_path))
    
    inventory_content = (
        "[api]\n"
        f"{ip} ansible_user=ec2-user ansible_ssh_private_key_file={key_path_abs} ansible_ssh_common_args='-o StrictHostKeyChecking=no'\n"
    )
    
    with open("../ansible/inventory.ini", "w") as f:
        f.write(inventory_content)
    print(f"   👉 Cible : {ip}")

def run_ansible_playbook():
    print("🚀 [3/3] Lancement du Playbook Ansible...")
    # On lance la commande ansible-playbook depuis le dossier ansible/
    ansible_dir = "../ansible"
    
    # La commande à exécuter
    cmd = ["ansible-playbook", "-i", "inventory.ini", "playbook.yml"]
    
    # check=True fera planter le script python si Ansible échoue
    try:
        subprocess.run(cmd, cwd=ansible_dir, check=True)
        print("\n✅ DÉPLOIEMENT SUCCÈS ! Ton site est en ligne.")
    except subprocess.CalledProcessError:
        print("\n❌ ÉCHEC du déploiement Ansible.")

if __name__ == "__main__":
    outputs = get_terraform_outputs()
    generate_ansible_inventory(outputs)
    run_ansible_playbook()