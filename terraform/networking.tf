#########################################
# VPC Network
#########################################

resource "google_compute_network" "sentinel_vpc" {

  name                    = "sentinel-vpc"
  auto_create_subnetworks = false
}

#########################################
# Subnet
#########################################

resource "google_compute_subnetwork" "sentinel_subnet" {

  name          = "sentinel-subnet"
  ip_cidr_range = "10.10.0.0/24"

  region  = var.region
  network = google_compute_network.sentinel_vpc.id
}

#########################################
# Firewall Rule
#########################################

resource "google_compute_firewall" "allow_fastapi" {

  name    = "allow-fastapi"
  network = google_compute_network.sentinel_vpc.name

  allow {

    protocol = "tcp"
    ports    = ["8000"]
  }

  source_ranges = ["0.0.0.0/0"]

  target_tags = ["sentinel-ai"]
}
