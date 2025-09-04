# Menu App CI/CD on Minikube with Jenkins + SonarQube

### Tools
- GitHub (source repo)
- Jenkins (pipeline)
- SonarQube (code quality)
- Docker (inside Minikube)
- Kubernetes (Minikube cluster)

### Pipeline Flow
1. Checkout from GitHub
2. Run SonarQube scan + enforce quality gate
3. Build Docker image inside Minikube’s Docker
4. Deploy app + MySQL to Minikube namespace `menuapp`

### Run locally
```bash
minikube start
minikube addons enable ingress
kubectl apply -f k8s/
```
