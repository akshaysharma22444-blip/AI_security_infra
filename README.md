# SentinelAI Enterprise Governance Platform

## AI Security & Governance Platform for Enterprise Infrastructure

SentinelAI is an enterprise-grade AI governance and security platform designed for modern infrastructure environments.

This project was built for:

- AI & Big Data Expo North America Hackathon
- Track 1: Agent Security & AI Governance

The platform demonstrates how enterprises can safely deploy AI agents with:

- Governance
- Security
- Observability
- Automation
- Auditability
- Compliance validation
- Multi-agent orchestration

---

# Enterprise Problem Statement

Modern AI agents can:

- Read files
- Execute commands
- Trigger automation
- Modify infrastructure
- Access APIs
- Interact with cloud systems

Without governance, AI agents can:

- Leak credentials
- Execute malicious prompts
- Trigger unauthorized actions
- Modify production systems
- Expose sensitive information

SentinelAI solves this problem by introducing:

- AI guardrails
- Policy enforcement
- RBAC
- Prompt inspection
- Audit logging
- Compliance workflows
- Enterprise monitoring

---

# Key Features

## AI Governance

- Prompt validation
- AI policy engine
- Risk scoring
- Approval workflows
- Compliance enforcement

---

## Enterprise Security

- Prompt injection detection
- Credential exposure detection
- PII inspection
- AI firewall simulation
- Governance controls

---

## Multi-Agent Architecture

Specialized AI agents:

| Agent | Responsibility |
|---|---|
| Network Agent | Network troubleshooting |
| Security Agent | Threat analysis |
| Compliance Agent | Governance validation |
| Remediation Agent | Automated fixes |
| RAG Agent | Knowledge retrieval |

---

## Enterprise Automation

- Mock AWX orchestration
- Automation workflows
- Remediation simulation
- Infrastructure operations

---

## Monitoring & Observability

- Mock Splunk SIEM
- Mock Zabbix telemetry
- Audit logging
- Infrastructure health visibility

---

## Cloud Native Design

- FastAPI backend
- Dockerized architecture
- Kubernetes manifests
- Terraform infrastructure
- GKE-ready deployment

---

# Technology Stack

| Category | Technology |
|---|---|
| Backend | FastAPI |
| AI Engine | Gemini (mocked) |
| Security | Lobster Trap concepts |
| Monitoring | Mock Splunk |
| Telemetry | Mock Zabbix |
| Automation | Mock AWX |
| Inventory | Mock NetBox |
| Containerization | Docker |
| Orchestration | Kubernetes |
| Infrastructure | Terraform |
| Language | Python |

---

# Project Architecture

```text
User
  ↓
FastAPI APIs
  ↓
RBAC & Policy Engine
  ↓
AI Security Inspection
  ↓
Multi-Agent AI System
  ↓
Enterprise Integrations
  ├── Mock Splunk
  ├── Mock Zabbix
  ├── Mock AWX
  └── Mock NetBox
```

---

# Project Directory Structure

```text
sentinel-ai-platform/
│
├── app/
│   ├── api/
│   ├── agents/
│   ├── security/
│   ├── services/
│   ├── integrations/
│   ├── middleware/
│   ├── schemas/
│   ├── database/
│   └── utils/
│
├── mock_data/
├── mock_playbooks/
├── kubernetes/
├── terraform/
├── policies/
├── tests/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env
└── README.md
```

---

# Enterprise AI Workflow

## Example Scenario

User Request:

```text
Open firewall access for branch VPN
```

---

## Workflow Execution

```text
1. FastAPI receives request

2. RBAC validates user permissions

3. Policy engine evaluates governance rules

4. AI security inspection validates prompt

5. Compliance agent checks regulations

6. AI agent analyzes infrastructure state

7. Monitoring systems simulate telemetry

8. Remediation engine suggests actions

9. AWX automation workflow simulated

10. Splunk audit logs generated
```

---

# AI Governance Workflow

## Policy Engine

The policy engine evaluates:

- Dangerous prompts
- Production actions
- Security violations
- Risky automation

Example blocked prompts:

```text
delete production firewall
disable security logging
reveal credentials
```

---

# RBAC (Role Based Access Control)

Supported roles:

| Role | Permissions |
|---|---|
| viewer | Read-only access |
| operator | Diagnostics & monitoring |
| security_analyst | Security workflows |
| admin | Full infrastructure control |

---

# Mock Enterprise Integrations

This project uses mocked enterprise systems for hackathon simplicity.

---

## Mock Splunk

Simulates:

- SIEM logging
- Security event storage
- Audit visibility

Logs stored in:

```text
mock_data/splunk_logs.json
```

---

## Mock Zabbix

Simulates:

- CPU metrics
- Memory metrics
- VPN health
- Device telemetry

---

## Mock AWX

Simulates:

- Ansible automation
- Infrastructure remediation
- Enterprise workflows

---

## Mock NetBox

Simulates:

- Network inventory
- Device management
- Infrastructure metadata

---

# FastAPI APIs

## AI Analysis

```http
POST /ai/analyze
```

---

## Incident Workflow

```http
GET /ai/incident/{issue}
```

Example:

```http
GET /ai/incident/vpn-down
```

---

## Device Monitoring

```http
GET /monitoring/device-health/{device}
```

---

## Device Inventory

```http
GET /monitoring/inventory/{device}
```

---

## Compliance Validation

```http
POST /ai/compliance-check
```

---

## Automation Execution

```http
POST /automation/execute/{job_name}
```

---

## Executive Dashboard

```http
GET /ai/dashboard-summary
```

---

# Running Locally

## 1. Clone Repository

```bash
git clone <repository>
```

---

## 2. Enter Project Directory

```bash
cd sentinel-ai-platform
```

---

## 3. Create Virtual Environment

```bash
python -m venv venv
```

---

## 4. Activate Virtual Environment

### Linux / Mac

```bash
source venv/bin/activate
```

### Windows

```bash
venv\\Scripts\\activate
```

---

## 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 6. Start FastAPI Server

```bash
uvicorn app.main:app --reload
```

---

# Swagger UI

Open:

```text
http://localhost:8000/docs
```

This provides:

- Interactive API testing
- Enterprise API documentation
- Workflow testing

---

# Running with Docker

## Build Docker Image

```bash
docker build -t sentinel-ai .
```

---

## Run Docker Container

```bash
docker run -p 8000:8000 sentinel-ai
```

---

# Kubernetes Deployment

Deploy using:

```bash
kubectl apply -f kubernetes/
```

---

# Terraform Deployment

Infrastructure templates located in:

```text
terraform/
```

---

# Security Concepts Demonstrated

- AI governance
- Prompt inspection
- AI guardrails
- RBAC
- Compliance validation
- Risk scoring
- Audit logging
- Enterprise authorization
- Infrastructure governance

---

# Compliance Concepts Demonstrated

- SOC2
- HIPAA
- PCI-DSS
- Governance workflows
- Human approval simulation

---

# Why This Project Matters

Most AI demos focus only on:

- Chatbots
- Prompt engineering
- Generic assistants

SentinelAI focuses on:

- Enterprise trust
- AI governance
- Infrastructure security
- Operational safety
- AI observability
- Enterprise automation

This aligns directly with modern enterprise AI deployment challenges.

---

# Future Improvements

- Real Gemini API integration
- Real Splunk deployment
- Real AWX orchestration
- Real NetBox integration
- Vector database support
- Kafka event streaming
- Human approval dashboard
- ServiceNow integration
- SOC automation
- AI explainability engine

---

# Author

Akshay Sharma

AI Security & Enterprise Infrastructure Engineering
