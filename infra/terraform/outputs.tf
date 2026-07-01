output "cluster_name_placeholder" {
  description = "Reserved GKE cluster name for the paid-resource implementation."
  value       = local.cluster_name
}

output "region" {
  value = var.region
}
