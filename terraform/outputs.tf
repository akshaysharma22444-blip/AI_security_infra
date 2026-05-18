#########################################
# Outputs
#########################################

output "gke_cluster_name" {

  value = google_container_cluster.sentinel_cluster.name
}

output "vpc_name" {

  value = google_compute_network.sentinel_vpc.name
}

output "service_account_email" {

  value = google_service_account.sentinel_sa.email
}
