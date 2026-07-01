# Relay

Relay is a small DevEx Platform Starter Kit for taking a Python backend service from local development to a production-like Kubernetes deployment.

It is intentionally boring: FastAPI, Docker, Docker Compose, plain Kubernetes YAML, Terraform placeholders for GCP, Jenkins CI, JSON logs, request IDs, and a tiny test suite.

## Developer Lifecycle

```mermaid
flowchart LR
  Code[Code] --> Test[make test]
  Test --> Local[make dev]
  Local --> Image[make docker-build]
  Image --> K8s[make k8s-apply]
  K8s --> Operate[probes, logs, metrics]
```

## From Zero To Deploy

```sh
make test
make dev
make docker-build
make docker-run
make k8s-apply
make k8s-delete
make terraform-plan
```

The API exposes:

- `GET /health` for liveness.
- `GET /ready` for readiness.
- `GET /metrics` for a minimal Prometheus-style heartbeat.

## Local Development

`make dev` starts the FastAPI service and PostgreSQL with Docker Compose. The service reads `DATABASE_URL`, `LOG_LEVEL`, `NEW_RELIC_APP_NAME`, and `NEW_RELIC_LICENSE_KEY` from the environment.

## CI/CD

`ci/Jenkinsfile` installs dependencies, runs tests and Kubernetes policy checks, builds the Docker image, validates Kubernetes manifests with `kubectl --dry-run=client`, and runs `terraform fmt` plus `terraform validate`.

## Kubernetes

The manifests in `infra/k8s` include a Deployment, Service, ConfigMap, Secret example, resource requests/limits, and HTTP liveness/readiness probes.

Apply the secret example only after replacing placeholder values:

```sh
kubectl apply -f infra/k8s/secret.example.yaml
kubectl apply -f infra/k8s/
```

## Terraform GCP Skeleton

The Terraform directory configures the Google provider, project/region variables, and outputs. It does not create paid resources yet.

```sh
cd infra/terraform
terraform init -backend=false
terraform plan -var project_id=my-gcp-project
```

## Cost Controls, Compliance Checks, And Tradeoffs

- Cost controls: Terraform is a validating skeleton only; GKE, Cloud SQL, NAT, and load balancers are intentionally placeholders until there is an owner and budget.
- Compliance checks: CI validates tests, manifests, and Terraform formatting before deployment work proceeds.
- Operational tradeoffs: Plain Kubernetes YAML is easy to skim and review, but Helm or Kustomize becomes useful once environments drift or release configuration grows.
- Observability: JSON logs, request IDs, probes, and `/metrics` are enough for a starter. Add tracing and dashboards when there is production traffic to inspect.

## Not Included

No UI, auth system, custom CLI, Helm chart, service mesh, or multi-service architecture. Those are expensive defaults for a starter kit.
