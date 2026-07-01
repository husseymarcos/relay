# Relay Architecture

```mermaid
flowchart LR
  Dev[Developer] --> Make[Makefile]
  Make --> Compose[Docker Compose]
  Compose --> API[FastAPI service]
  Compose --> DB[(PostgreSQL)]
  API --> Logs[JSON logs]
  API --> Metrics["/metrics"]
  CI[Jenkins] --> Tests[pytest]
  CI --> Image[Docker image]
  CI --> K8s[Kubernetes YAML validation]
  CI --> TF[Terraform fmt and validate]
  K8s --> Pod[Relay pods]
  Pod --> Config[ConfigMap and Secret]
```

Relay keeps application code small and pushes operational behavior into standard platform primitives: Docker for packaging, Compose for local dependencies, Kubernetes probes and resources for runtime health, and Terraform placeholders for future GCP infrastructure.
