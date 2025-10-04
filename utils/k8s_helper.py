from kubernetes import client, config

def load_k8s_config():
    try:
        config.load_kube_config()  # for local
    except:
        config.load_incluster_config()  # for inside cluster

def create_deployment(cfg):
    load_k8s_config()
    apps_v1 = client.AppsV1Api()
    container = client.V1Container(
        name=cfg["deployment_name"],
        image=cfg["image"],
        ports=[client.V1ContainerPort(container_port=cfg["port"])]
    )
    template = client.V1PodTemplateSpec(
        metadata=client.V1ObjectMeta(labels={"app": cfg["deployment_name"]}),
        spec=client.V1PodSpec(containers=[container])
    )
    spec = client.V1DeploymentSpec(
        replicas=cfg["replicas"],
        template=template,
        selector={'matchLabels': {'app': cfg["deployment_name"]}}
    )
    deployment = client.V1Deployment(
        api_version="apps/v1",
        kind="Deployment",
        metadata=client.V1ObjectMeta(name=cfg["deployment_name"]),
        spec=spec
    )
    apps_v1.create_namespaced_deployment(
        namespace=cfg["namespace"],
        body=deployment
    )
    print(f"✅ Deployment '{cfg['deployment_name']}' created.")

def scale_deployment(namespace, name, replicas):
    load_k8s_config()
    apps_v1 = client.AppsV1Api()
    apps_v1.patch_namespaced_deployment_scale(
        name=name,
        namespace=namespace,
        body={"spec": {"replicas": replicas}}
    )
    print(f"📈 Scaled deployment '{name}' to {replicas} replicas.")

def get_pod_logs(namespace, name):
    load_k8s_config()
    core_v1 = client.CoreV1Api()
    pods = core_v1.list_namespaced_pod(namespace, label_selector=f"app={name}")
    for pod in pods.items:
        logs = core_v1.read_namespaced_pod_log(pod.metadata.name, namespace)
        print(f"\nLogs for Pod {pod.metadata.name}:\n{logs}")

def delete_deployment(namespace, name):
    load_k8s_config()
    apps_v1 = client.AppsV1Api()
    apps_v1.delete_namespaced_deployment(name, namespace)
    print(f"🛑 Deployment '{name}' deleted.")
