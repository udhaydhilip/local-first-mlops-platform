# Local-First MLOps Platform

A safe, low-cost, local-first MLOps platform built and tested inside a local Ubuntu VM using Docker, kind Kubernetes, MLflow, Prometheus, Grafana, and Terraform AWS-ready infrastructure code.

This project is designed to demonstrate a complete MLOps workflow without creating paid cloud resources.

---

## 1. Project Goal

The goal of this project is to build a professional local MLOps lab that can later be extended to AWS.

This project demonstrates:

- Local Kubernetes using kind
- Containerized ML API using Docker
- FastAPI-based prediction service
- Prometheus metrics endpoint
- Prometheus monitoring
- Grafana dashboard visualization
- MLflow experiment tracking
- Terraform AWS-ready infrastructure code
- Safe local-first development approach

---

## 2. Local Lab Configuration

This project was built inside a Hyper-V Ubuntu VM.

| Component | Configuration |
|---|---|
| Host | Windows PC with Hyper-V |
| VM Name | mlops-lab |
| VM OS | Ubuntu Server |
| vCPU | 4 |
| RAM | 8 GB |
| Disk | 100 GB |
| VM Generation | Generation 2 |
| Network | External Switch |
| Kubernetes | kind single-node cluster |

---

## 3. High-Level Architecture

```text
Windows Host with Hyper-V
└── Ubuntu VM: mlops-lab
    ├── Docker Engine
    ├── Docker Compose
    │   ├── MLflow Tracking Server
    │   ├── Prometheus
    │   └── Grafana
    ├── kind Kubernetes Cluster
    │   └── FastAPI ML Demo API
    ├── MLflow Experiment Tracking
    ├── Prometheus Metrics Collection
    ├── Grafana Monitoring Dashboard
    └── Terraform AWS-ready Infrastructure Code
```

---

## 4. Tools Used

| Tool | Purpose |
|---|---|
| Docker | Container runtime |
| Docker Compose | Run local services |
| kind | Local Kubernetes cluster |
| kubectl | Kubernetes CLI |
| Helm | Kubernetes package manager |
| FastAPI | ML API framework |
| Prometheus | Metrics collection |
| Grafana | Metrics dashboard |
| MLflow | Experiment tracking |
| Terraform | Infrastructure as Code |
| Git | Version control |

---

## 5. Project Structure

```text
mlops-local-first-project/
├── app/
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── k8s/
│   └── mlops-api.yaml
├── mlflow/
│   └── artifacts/
├── monitoring/
│   ├── grafana/
│   └── prometheus/
│       └── prometheus.yml
├── terraform/
│   └── aws-ready/
│       ├── main.tf
│       ├── variables.tf
│       └── s3.tf
├── training/
│   └── train_model.py
├── docker-compose.yml
├── kind-config.yaml
├── README.md
├── RUNBOOK.md
└── .gitignore
```

---

## 6. Local Service URLs

Replace `VM-IP` with the Ubuntu VM IP address.

Get VM IP:

```bash
hostname -I
```

| Service | URL |
|---|---|
| ML API | http://VM-IP:30080 |
| MLflow | http://VM-IP:5000 |
| Prometheus | http://VM-IP:9090 |
| Grafana | http://VM-IP:3000 |

---

## 7. API Endpoints

| Endpoint | Description |
|---|---|
| `/` | API health check |
| `/predict?value=25` | Demo prediction endpoint |
| `/metrics` | Prometheus metrics endpoint |

Example:

```bash
curl http://localhost:30080/
curl "http://localhost:30080/predict?value=25"
curl http://localhost:30080/metrics
```

---

## 8. Docker Compose Services

The following services run using Docker Compose:

- MLflow Tracking Server
- Prometheus
- Grafana

Start services:

```bash
docker compose up -d
```

Check services:

```bash
docker ps
```

Stop services:

```bash
docker compose down
```

---

## 9. Kubernetes with kind

This project uses kind as a lightweight local Kubernetes cluster.

Create the kind cluster:

```bash
kind create cluster --config kind-config.yaml
```

Check cluster:

```bash
kubectl get nodes
kubectl get pods -A
```

Delete cluster:

```bash
kind delete cluster --name mlops-local
```

---

## 10. kind Port Mapping

The kind cluster exposes the ML API using port `30080`.

Example `kind-config.yaml`:

```yaml
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
name: mlops-local
nodes:
  - role: control-plane
    extraPortMappings:
      - containerPort: 30080
        hostPort: 30080
        protocol: TCP
```

---

## 11. Build and Deploy ML API

Build the Docker image:

```bash
docker build -t mlops-demo-api:local ./app
```

Load image into kind:

```bash
kind load docker-image mlops-demo-api:local --name mlops-local
```

Deploy API to Kubernetes:

```bash
kubectl apply -f k8s/mlops-api.yaml
```

Check deployment:

```bash
kubectl get pods
kubectl get svc
```

Test API:

```bash
curl http://localhost:30080/
curl "http://localhost:30080/predict?value=25"
curl http://localhost:30080/metrics
```

---

## 12. FastAPI Demo Application

The API provides a simple prediction endpoint and Prometheus metrics.

Main features:

- Health check endpoint
- Prediction endpoint
- Prometheus-compatible `/metrics` endpoint
- Request counter metric

Example metric:

```text
prediction_requests_total
```

---

## 13. Prometheus Monitoring

Prometheus scrapes metrics from the FastAPI application.

Prometheus configuration file:

```text
monitoring/prometheus/prometheus.yml
```

Example config:

```yaml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: "prometheus"
    static_configs:
      - targets: ["localhost:9090"]

  - job_name: "mlops-demo-api"
    metrics_path: /metrics
    static_configs:
      - targets: ["VM-IP:30080"]
```

Open Prometheus:

```text
http://VM-IP:9090
```

Check targets:

```text
Status → Targets
```

Expected target status:

```text
mlops-demo-api   UP
```

Query metric:

```text
prediction_requests_total
```

---

## 14. Grafana Dashboard

Grafana is used to visualize Prometheus metrics.

Open Grafana:

```text
http://VM-IP:3000
```

Default login:

```text
Username: admin
Password: admin
```

Prometheus data source URL inside Grafana:

```text
http://prometheus:9090
```

Recommended dashboard name:

```text
Local First MLOps Monitoring
```

Recommended panels:

| Panel | Query | Visualization |
|---|---|---|
| Total Prediction Requests | `prediction_requests_total` | Stat |
| Prediction Requests Per Second | `rate(prediction_requests_total[1m])` | Time series |

---

## 15. MLflow Experiment Tracking

MLflow is used to track model training experiments.

Open MLflow:

```text
http://VM-IP:5000
```

Run training:

```bash
source .venv/bin/activate
python training/train_model.py
```

Expected MLflow experiment:

```text
local-first-mlops-demo
```

Expected run:

```text
linear-regression-baseline
```

Logged items:

| Type | Items |
|---|---|
| Parameters | model_type, test_size, random_state |
| Metrics | mse, r2_score |
| Model artifact | diabetes-linear-regression-model |

---

## 16. Python Virtual Environment

Create virtual environment:

```bash
python3 -m venv .venv
```

Activate:

```bash
source .venv/bin/activate
```

Install packages:

```bash
pip install --upgrade pip
pip install mlflow scikit-learn pandas numpy
```

Run training script:

```bash
python training/train_model.py
```

Do not run the training script with `sudo`.

Correct:

```bash
python training/train_model.py
```

Avoid:

```bash
sudo python training/train_model.py
```

---

## 17. Terraform AWS-Ready Infrastructure

Terraform code is stored in:

```text
terraform/aws-ready/
```

Current Terraform purpose:

- Prepare AWS-ready Infrastructure as Code
- Validate infrastructure code locally
- Avoid creating paid cloud resources during local development

Run Terraform validation:

```bash
cd terraform/aws-ready
terraform fmt
terraform init
terraform validate
```

Optional plan:

```bash
terraform plan
```

Do not run the following unless ready to create AWS resources:

```bash
terraform apply
```

---

## 18. Cost-Safe Local-First Approach

This project is intentionally designed to avoid unnecessary cloud costs.

Safe local-first rules:

- Run Kubernetes locally using kind
- Run MLflow locally
- Run Prometheus and Grafana locally
- Keep Terraform as AWS-ready code only
- Do not run `terraform apply` unless cloud deployment is required
- Do not create EKS, EC2, RDS, S3, or ECR resources during local testing

---

## 19. Daily Start Commands

Start Docker services:

```bash
cd ~/mlops-local-first-project
docker compose up -d
```

Check kind cluster:

```bash
kind get clusters
kubectl get nodes
```

If cluster does not exist:

```bash
kind create cluster --config kind-config.yaml
docker build -t mlops-demo-api:local ./app
kind load docker-image mlops-demo-api:local --name mlops-local
kubectl apply -f k8s/mlops-api.yaml
```

Check application:

```bash
kubectl get pods
kubectl get svc
curl http://localhost:30080/
```

---

## 20. Daily Stop Commands

Stop Docker services:

```bash
docker compose down
```

Delete kind cluster to save resources:

```bash
kind delete cluster --name mlops-local
```

---

## 21. Useful Troubleshooting Commands

Check Docker containers:

```bash
docker ps
docker logs mlflow --tail=50
docker logs prometheus --tail=50
docker logs grafana --tail=50
```

Check Kubernetes:

```bash
kubectl get nodes
kubectl get pods
kubectl get svc
kubectl describe pod -l app=mlops-demo-api
kubectl logs deployment/mlops-demo-api
```

Check API:

```bash
curl http://localhost:30080/
curl "http://localhost:30080/predict?value=25"
curl http://localhost:30080/metrics
```

Check Prometheus target access from container:

```bash
docker exec -it prometheus wget -qO- http://VM-IP:30080/metrics
```

Validate Docker Compose file:

```bash
docker compose config
```

---

## 22. Common Issues and Fixes

### Grafana container restarting

Usually caused by folder permission issues.

Fix:

```bash
sudo chown -R 472:472 monitoring/grafana
docker compose up -d
```

### NodePort not accessible in kind

Make sure `kind-config.yaml` contains port mapping:

```yaml
extraPortMappings:
  - containerPort: 30080
    hostPort: 30080
    protocol: TCP
```

Then recreate the cluster:

```bash
kind delete cluster --name mlops-local
kind create cluster --config kind-config.yaml
```

### Docker Compose YAML error

Validate:

```bash
docker compose config
```

If broken, check line numbers:

```bash
nl -ba docker-compose.yml
```

### MLflow permission error

Do not run training with `sudo`.

Use:

```bash
source .venv/bin/activate
python training/train_model.py
```

---

## 23. Git Ignore Recommendation

Recommended `.gitignore`:

```gitignore
.venv/
__pycache__/
*.pyc

mlflow/mlflow.db
mlflow/artifacts/
mlruns/

monitoring/grafana/

terraform/**/.terraform/
terraform/**/*.tfstate
terraform/**/*.tfstate.*
terraform/**/*.tfvars

.env
.DS_Store
```

---

## 24. Git Commands

Initialize Git:

```bash
git init
git status
```

Add files:

```bash
git add .
```

Commit:

```bash
git commit -m "Initial local-first MLOps platform setup"
```

Add remote repository:

```bash
git remote add origin https://github.com/YOUR-USERNAME/local-first-mlops-platform.git
```

Push:

```bash
git branch -M main
git push -u origin main
```

---

## 25. Skills Demonstrated

This project demonstrates practical knowledge in:

- Linux server setup
- Docker containerization
- Docker Compose service orchestration
- Local Kubernetes using kind
- Kubernetes deployments and services
- FastAPI application deployment
- Prometheus metrics integration
- Grafana dashboard creation
- MLflow experiment tracking
- Terraform Infrastructure as Code
- Local-first cost-safe MLOps architecture

---

## 26. Future Improvements

Planned improvements:

- Serve the trained MLflow model through FastAPI
- Add model versioning workflow
- Add CI/CD using GitHub Actions
- Add Docker image push to AWS ECR
- Add Terraform module for AWS EKS
- Add S3 artifact backend for MLflow
- Add Prometheus alerting rules
- Add Grafana dashboard JSON export
- Add model drift monitoring
- Add automated retraining workflow
- Add production AWS deployment option

---

## 27. Future AWS Deployment Plan

The local-first setup can later be mapped to AWS as follows:

| Local Component | Future AWS Equivalent |
|---|---|
| kind Kubernetes | Amazon EKS |
| Local Docker images | Amazon ECR |
| Local MLflow artifacts | Amazon S3 |
| Local MLflow DB | Amazon RDS PostgreSQL |
| Local Prometheus | Amazon Managed Prometheus |
| Local Grafana | Amazon Managed Grafana |
| Terraform local code | Terraform AWS deployment pipeline |

---

## 28. Project Summary

This project provides a complete local-first MLOps foundation.

It allows development, testing, monitoring, and experiment tracking to happen safely on a local VM before moving to AWS.

The project is suitable for:

- MLOps learning
- DevOps portfolio
- AI infrastructure portfolio
- Kubernetes practice
- Cloud migration preparation
- AWS-ready infrastructure planning

---

## 29. Author

Udaya Dhilip Gopinath
🤝 Technical Head |☁️ Senior Cloud / Platform / SRE Engineer | 🤖 AI Infrastructure & MLOps | 🚀 AWS | 🔧 Kubernetes | 🤝 Offshore Engineering | 🔧 Terraform | 💻 Open to Leadership & Business Collaboration
