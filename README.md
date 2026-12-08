# DevOps Labs

A collection of hands-on, practical DevOps labs designed for easy browsing and showcasing real-world skills.

This repository is structured as a monorepo so recruiters and others can quickly see the full range of topics in one place.

## Topics Covered
- Containers & Docker
- Kubernetes
- CI/CD Pipelines (GitHub Actions)
- Infrastructure as Code (Terraform, Ansible)
- Monitoring & Observability
- DevSecOps basics

## Lab Index

| # | Lab | Description | Status |
|---|-----|-------------|--------|
| 01 | Docker Basics | Building images, running containers, Docker Compose | **Ready** |
| 02 | Kubernetes Intro | Deploying apps with Deployments, Services, and basic YAML | Planned |
| 03 | GitHub Actions CI/CD | Building a simple pipeline for build, test, and deploy | Planned |
| 04 | Terraform Fundamentals | Provisioning infrastructure as code | Planned |
| 05 | Monitoring with Prometheus & Grafana | Basic observability setup | Planned |

## How to Use
1. Clone the repository:
   ```bash
   git clone https://github.com/natesolis/devops-labs.git
   cd devops-labs
   ```
2. Browse the `labs/` directory for individual labs.
3. Each lab has its own README with objectives, prerequisites, and step-by-step instructions.

## Prerequisites
- Git
- Docker (for most labs)
- Basic command-line familiarity
- Optional: Kubernetes cluster (minikube, kind, or cloud), Terraform, etc. depending on the lab

## Structure
```
devops-labs/
├── README.md          # You are here
├── labs/
│   ├── 01-docker-basics/
│   ├── 02-kubernetes-intro/
│   └── ...
└── docs/               # Additional notes (optional)
```

## Why This Repo?
These labs demonstrate practical application of DevOps tools and concepts commonly expected in modern engineering roles.

---

*More labs coming soon. Feedback and contributions welcome.*
