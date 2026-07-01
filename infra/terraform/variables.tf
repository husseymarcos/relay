variable "project_id" {
  description = "GCP project id for future Relay infrastructure."
  type        = string
}

variable "region" {
  description = "GCP region for future GKE/cloud resources."
  type        = string
  default     = "us-central1"
}
