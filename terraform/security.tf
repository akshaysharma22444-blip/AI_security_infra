#########################################
# Service Account
#########################################

resource "google_service_account" "sentinel_sa" {

  account_id   = "sentinel-ai-service-account"
  display_name = "Sentinel AI Service Account"
}

#########################################
# IAM Roles
#########################################

resource "google_project_iam_member" "logging_admin" {

  project = var.project_id
  role    = "roles/logging.admin"

  member = "serviceAccount:${google_service_account.sentinel_sa.email}"
}

resource "google_project_iam_member" "storage_admin" {

  project = var.project_id
  role    = "roles/storage.admin"

  member = "serviceAccount:${google_service_account.sentinel_sa.email}"
}

resource "google_project_iam_member" "container_admin" {

  project = var.project_id
  role    = "roles/container.admin"

  member = "serviceAccount:${google_service_account.sentinel_sa.email}"
}
