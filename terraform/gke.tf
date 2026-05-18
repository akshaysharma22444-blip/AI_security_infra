#########################################
# Google Kubernetes Engine Cluster
#########################################

resource "google_container_cluster" "sentinel_cluster" {

  name     = "sentinel-gke-cluster"
  location = var.region

  network    = google_compute_network.sentinel_vpc.id
  subnetwork = google_compute_subnetwork.sentinel_subnet.id

  deletion_protection = false

  remove_default_node_pool = true

  initial_node_count = 1
}

#########################################
# Node Pool
#########################################

resource "google_container_node_pool" "primary_nodes" {

  name       = "sentinel-node-pool"
  location   = var.region
  cluster    = google_container_cluster.sentinel_cluster.name

  node_count = 2

  node_config {

    machine_type = "e2-standard-2"

    oauth_scopes = [
      "https://www.googleapis.com/auth/cloud-platform"
    ]

    service_account = google_service_account.sentinel_sa.email

    tags = ["sentinel-ai"]
  }
}
