#########################################
# SentinelAI Enterprise Platform
# Main Terraform Configuration
#########################################

terraform {

  required_version = ">= 1.5.0"

  required_providers {

    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

#########################################
# Google Cloud Provider
#########################################

provider "google" {

  project = var.project_id
  region  = var.region
  zone    = var.zone
}

#########################################
# Enable Required APIs
#########################################

resource "google_project_service" "services" {

  for_each = toset([
    "container.googleapis.com",
    "compute.googleapis.com",
    "artifactregistry.googleapis.com",
    "cloudbuild.googleapis.com"
  ])

  project = var.project_id
  service = each.key
}
