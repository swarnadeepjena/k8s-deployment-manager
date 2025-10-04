import yaml
from utils.k8s_helper import create_deployment, scale_deployment, get_pod_logs, delete_deployment

def load_config():
    with open("config.yaml") as f:
        return yaml.safe_load(f)

def menu():
    print("\n=== Kubernetes Deployment Manager ===")
    print("1. Create Deployment")
    print("2. Scale Deployment")
    print("3. Get Pod Logs")
    print("4. Delete Deployment")
    print("5. Exit")

if __name__ == "__main__":
    config = load_config()
    while True:
        menu()
        choice = input("Enter choice: ")

        if choice == "1":
            create_deployment(config)
        elif choice == "2":
            replicas = int(input("Enter replica count: "))
            scale_deployment(config["namespace"], config["deployment_name"], replicas)
        elif choice == "3":
            get_pod_logs(config["namespace"], config["deployment_name"])
        elif choice == "4":
            delete_deployment(config["namespace"], config["deployment_name"])
        elif choice == "5":
            break
        else:
            print("❌ Invalid choice.")
