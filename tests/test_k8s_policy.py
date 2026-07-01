from pathlib import Path

import yaml


K8S_DIR = Path(__file__).resolve().parents[1] / "infra" / "k8s"


def manifests():
    for path in sorted(K8S_DIR.glob("*.yaml")):
        for document in yaml.safe_load_all(path.read_text()):
            if document:
                yield path.name, document


def test_workloads_have_basic_runtime_guardrails():
    for name, manifest in manifests():
        if manifest["kind"] != "Deployment":
            continue

        spec = manifest["spec"]["template"]["spec"]
        assert spec["securityContext"]["runAsNonRoot"] is True, name
        assert spec["securityContext"]["seccompProfile"]["type"] == "RuntimeDefault", name

        for container in spec["containers"]:
            assert not container["image"].endswith(":latest"), container["name"]
            assert container["resources"]["requests"], container["name"]
            assert container["resources"]["limits"], container["name"]
            assert container["livenessProbe"], container["name"]
            assert container["readinessProbe"], container["name"]

            security = container["securityContext"]
            assert security["allowPrivilegeEscalation"] is False, container["name"]
            assert security["capabilities"]["drop"] == ["ALL"], container["name"]


def test_services_stay_internal_by_default():
    for name, manifest in manifests():
        if manifest["kind"] == "Service":
            assert manifest["spec"].get("type", "ClusterIP") == "ClusterIP", name
