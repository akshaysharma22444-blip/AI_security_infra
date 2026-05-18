############################################
# SentinelAI Enterprise Governance Platform
# Makefile
############################################

# Variables
APP_NAME=sentinel-ai

############################################
# Install Dependencies
############################################

install:
	pip install -r requirements.txt

############################################
# Run FastAPI Locally
############################################

run:
	uvicorn app.main:app --reload

############################################
# Run FastAPI Production Mode
############################################

run-prod:
	uvicorn app.main:app --host 0.0.0.0 --port 8000

############################################
# Run Tests
############################################

test:
	pytest

############################################
# Run Security Tests
############################################

test-security:
	pytest tests/test_security.py

############################################
# Run API Tests
############################################

test-api:
	pytest tests/test_api.py

############################################
# Run Agent Tests
############################################

test-agents:
	pytest tests/test_agents.py

############################################
# Build Docker Image
############################################

docker-build:
	docker build -t $(APP_NAME) .

############################################
# Run Docker Container
############################################

docker-run:
	docker run -p 8000:8000 $(APP_NAME)

############################################
# Stop Running Containers
############################################

docker-stop:
	docker ps -q | xargs docker stop

############################################
# Kubernetes Deployment
############################################

k8s-deploy:
	kubectl apply -f kubernetes/

############################################
# Kubernetes Delete
############################################

k8s-delete:
	kubectl delete -f kubernetes/

############################################
# Terraform Initialize
############################################

tf-init:
	cd terraform && terraform init

############################################
# Terraform Plan
############################################

tf-plan:
	cd terraform && terraform plan

############################################
# Terraform Apply
############################################

tf-apply:
	cd terraform && terraform apply -auto-approve

############################################
# Terraform Destroy
############################################

tf-destroy:
	cd terraform && terraform destroy -auto-approve

############################################
# Format Python Code
############################################

format:
	black app/

############################################
# Lint Python Code
############################################

lint:
	flake8 app/

############################################
# Clean Python Cache
############################################

clean:
	find . -type d -name "__pycache__" -exec rm -r {} +

############################################
# Show Available Commands
############################################

help:
	@echo "Available Commands:"
	@echo ""
	@echo "make install"
	@echo "make run"
	@echo "make run-prod"
	@echo "make test"
	@echo "make docker-build"
	@echo "make docker-run"
	@echo "make k8s-deploy"
	@echo "make tf-apply"
