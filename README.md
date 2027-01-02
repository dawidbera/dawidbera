# Dawid Bera - Cloud, Platform, DevSecOps & AI Architecture Portfolio

Welcome to my engineering portfolio. Across **<!-- REPO_COUNT:START -->44<!-- REPO_COUNT:END --> public repositories**, this profile showcases production-oriented blueprints spanning **AI / MLOps / LLMOps / MCP**, **AWS & Terraform Cloud Governance**, **Kubernetes / OpenShift / GitOps & FinOps**, and **Event-Driven Enterprise Systems** in **Java 21, Python, Go, C# (.NET 8), and HCL**.

> [!NOTE]
> Almost every blueprint is built to run **100% locally at zero cloud cost** using KinD / k3d, LocalStack, Moto, Docker Compose, and GitHub Actions (`act`), while maintaining production-grade IaC, security policies, observability, and CI/CD quality gates.

---

## Core Focus Areas

- **AI, MLOps & LLMOps Architecture:** Stateful multi-agent orchestration (LangGraph), Corrective RAG (CRAG) & Haystack hybrid dense + BM25 search, Model Context Protocol (MCP) servers, end-to-end MLOps (Feast Feature Store, MLflow Registry, PyTorch, Fairlearn fairness gates, Evidently drift detection, Prefect retraining, QLoRA fine-tuning, vLLM serving, Databricks Asset Bundles), CI/CD LLM evaluation gates (DeepEval, Ragas), OpenTelemetry/Langfuse tracing, prompt-injection & PII guardrails, and AWS Bedrock / local LLM serving.
- **Cloud & DevSecOps (AWS & Terraform):** Enterprise AWS Landing Zones (Organizations SCPs, CloudTrail + KMS, AWS Config, Budgets), Zero-Trust IAM/STS, EKS & ECS Fargate blueprints, edge networking (CloudFront, WAFv2, Route 53), serverless pipelines, and Kyverno/Trivy/OWASP security automation.
- **Platform Engineering, GitOps & FinOps:** Red Hat OpenShift & Kubernetes operators (Go & Java), Argo CD GitOps closed-loop autoscaling/rightsizing, wake-on-traffic scale-to-zero, admission webhooks, and full observability stacks (Prometheus, Grafana, Loki, Jaeger, OpenTelemetry).
- **Event-Driven & Distributed Systems:** High-throughput Kafka / Kafka Streams / RabbitMQ / JMS microservices (Spring Boot 3.4, Quarkus, Jakarta EE 10 / WildFly, FastAPI, .NET 8) across fintech, healthcare, insurance, logistics, ticketing, and retail EDI domains.

---

## Cross-Cutting Reference Architecture

```mermaid
flowchart TB
    subgraph EdgeGov["1. Cloud Governance, Edge & Zero-Trust"]
        ORG["AWS Organizations SCP + Config + CloudTrail"]
        NET["CloudFront OAC + WAFv2 + Multi-AZ VPC"]
        IAM["STS AssumeRole + Secrets Manager + Keycloak"]
    end

    subgraph Delivery["2. CI/CD & DevSecOps Pipeline"]
        CI["GitHub Actions / Jenkins + SonarQube"]
        SEC["Trivy + Kyverno + OWASP Dependency-Check"]
        GITOPS["Argo CD + Helm + Kustomize"]
    end

    subgraph Platform["3. Kubernetes / OpenShift & FinOps Runtime"]
        K8S["EKS / OpenShift / k3d / KinD"]
        OPS["Custom Operators & Webhooks (kube-zero, kube-tollgate, autoheal)"]
        OBS["Prometheus + Grafana + Loki + OpenTelemetry + Jaeger"]
    end

    subgraph DataServices["4. Event-Driven & Serverless Backends"]
        EVT["Kafka / Kafka Streams / RabbitMQ / JMS / SQS"]
        SVC["Java 21 / Jakarta EE / Go / Python / .NET 8 Microservices"]
        LAKE["S3 Data Lake + Glue + Athena + PostgreSQL + Qdrant"]
    end

    subgraph AIPlatform["5. Enterprise AI, MLOps, RAG & LLMOps"]
        MLOPS["agentic-mlops-platform (Feast + MLflow + LangGraph + QLoRA)"]
        RAG["rag-stream (CRAG + Hybrid Search) & clip-search"]
        MCP["mcp-bridge (AST Read-Only SQL + K8s Diagnostics)"]
        EVAL["llmops-sentinel (DeepEval / Ragas Gates + Guardrails)"]
        LLM["AWS Bedrock / vLLM / Local LLMs (Ollama)"]
    end

    ORG --> CI
    NET --> K8S
    IAM --> SVC
    CI --> SEC --> GITOPS --> K8S
    K8S --> OPS --> OBS
    K8S --> SVC --> EVT --> LAKE
    SVC --> AIPlatform
    MLOPS --> LLM
    MLOPS --> LAKE
    RAG --> LLM
    MCP --> K8S
    MCP --> LAKE
    EVAL --> LLM
    EVAL --> OBS
```

---

<!-- REPO_MAP:START -->
## Complete Repository Map (44 Repositories)

### 1. AI, LLMOps, RAG & MCP Agents (10)

| Repository | Stack | Focus & Key Capabilities |
| --- | --- | --- |
| [graph-intake-rag](https://github.com/dawidbera/graph-intake-rag) | Python, FastAPI | Microsoft Graph email intake & LlamaIndex RAG microservice with pgvector, grounded draft replies, and HMAC webhooks |
| [contract-ops-ai](https://github.com/dawidbera/contract-ops-ai) | Python, FastAPI, Terraform, Azure, LangGraph | Multi-tenant agentic legal workflow & contract execution platform with FastAPI, LangGraph HITL, Celery/RabbitMQ, PostgreSQL pgvector, MongoDB, Azurite, reversible PII anonymization, Next.js/Zustand, OpenTelemetry, and Azure Terraform. |
| [incident-ops-ai](https://github.com/dawidbera/incident-ops-ai) | Java 21, Spring Boot, LangChain4j, Ollama, RabbitMQ | Java 21 AI incident triage, runbook RAG, tool-calling agent, and log-analysis CLI built with LangChain4j, Spring Boot, RabbitMQ, and pgvector. |
| [compliant-sovereign-ai-gateway](https://github.com/dawidbera/compliant-sovereign-ai-gateway) | Python, FastAPI, Kubernetes, Qdrant, vLLM | Air-gapped Sovereign Enterprise AI & Industrial Vision Gateway for DSGVO, ISO 27001/27701 & TISAX AL3: Presidio PII redaction, Keycloak-ACL Qdrant RAG, GDPR Art. 17 erasure, vLLM/Llama.cpp, OpenCV+PyTorch, and OPA/Kyverno compliance-as-code. |
| [agentic-mlops-platform](https://github.com/dawidbera/agentic-mlops-platform) | Python, Kubernetes, Helm, LangGraph, Qdrant | End-to-end MLOps & Agentic AI platform with Feast, MLflow, PyTorch, Fairlearn, Evidently, Prefect, LangGraph, Haystack, QLoRA, vLLM, and Databricks Asset Bundles |
| [bedrock-document-vault](https://github.com/dawidbera/bedrock-document-vault) | Java, Spring Boot, Terraform, AWS Lambda, AWS Bedrock | Event-driven document vault with S3 triggers, Java 21 AWS Lambda, AWS Bedrock summarization, RDS PostgreSQL, Terraform, and Angular |
| [mcp-bridge](https://github.com/dawidbera/mcp-bridge) | Python, FastAPI, AWS, Kubernetes, MCP | Enterprise MCP server (stdio & SSE) bridging LLM agents with AST-verified read-only SQL, schema introspection, secret redaction, Kubernetes diagnostics, and health checks |
| [llmops-sentinel](https://github.com/dawidbera/llmops-sentinel) | Python, FastAPI, DeepEval, Ragas, Langfuse | Production LLMOps pipeline with CI/CD quality gates (DeepEval/Ragas), OpenTelemetry & Langfuse cost/latency tracing, and input security guardrails. |
| [rag-stream](https://github.com/dawidbera/rag-stream) | Python, FastAPI, Helm, Qdrant, Docker | Production-grade Advanced RAG engine built with FastAPI & Qdrant, featuring Corrective RAG (CRAG), hybrid dense + BM25 search with RRF, cross-encoder reranking, hierarchical chunking, and SSE streaming attributed citations. |
| [clip-search](https://github.com/dawidbera/clip-search) | Java, Quarkus, OpenShift, Kubernetes, Kustomize | Event-driven file upload & search demo on OpenShift |

### 2. Kubernetes, OpenShift, GitOps & FinOps (13)

| Repository | Stack | Focus & Key Capabilities |
| --- | --- | --- |
| [azure-aks-gitops-platform](https://github.com/dawidbera/azure-aks-gitops-platform) | Terraform, Azure, Kyverno, DevSecOps, GitOps | Production-grade Azure AKS & GitOps platform blueprint with Terraform (azurerm), Istio mTLS, Argo Rollouts canary delivery, Syft/Trivy/Cosign supply-chain security, Ansible/Packer CIS hardening, and Strangler-Fig migration verified on KinD. |
| [cost-stream](https://github.com/dawidbera/cost-stream) | Go, Kubernetes, FinOps, OpenTelemetry, Prometheus | High-throughput FinOps cloud cost & telemetry aggregation engine in Go with gRPC, Hexagonal Architecture, Redis, and PostgreSQL. |
| [kube-cost-lens](https://github.com/dawidbera/kube-cost-lens) | Go, Kubernetes, FinOps, Bubbletea | Interactive FinOps Terminal UI (TUI) for Kubernetes resource utilization, idle waste calculation, and rightsizing patch generation |
| [kube-tollgate](https://github.com/dawidbera/kube-tollgate) | Go, Kubernetes, FinOps, Prometheus, CRD | Automated FinOps gatekeeper for Kubernetes: enforce namespace budgets, inherit cost tags, and prevent cluster resource waste via dynamic webhooks. |
| [kube-zero](https://github.com/dawidbera/kube-zero) | Go, Kubernetes, K8s Operator, Helm, FinOps | Kubernetes FinOps Auto-Sleep & Wake-on-Traffic Operator with transparent request buffering and real-time cost savings metrics. |
| [billing-pipeline](https://github.com/dawidbera/billing-pipeline) | Java, Spring Boot, Kubernetes, Argo CD, LocalStack | Spring Boot application on K3s/k3d Kubernetes cluster integrated with LocalStack (S3) and Argo CD GitOps |
| [trade-mesh](https://github.com/dawidbera/trade-mesh) | Java 21, Quarkus, OpenShift, Kubernetes, RabbitMQ | High-performance real-time financial data mesh built with Java 21 (Quarkus), gRPC, and GraphQL. Distributed microservices on Red Hat OpenShift. |
| [kube-finops-autopilot](https://github.com/dawidbera/kube-finops-autopilot) | Java, Spring Boot, Kubernetes, Argo CD, Helm | GitOps‑driven Kubernetes FinOps Autopilot that detects resource waste, computes rightsizing recommendations, and safely applies changes via Pull Requests + Argo CD in a closed-loop control system. |
| [devops-observability-platform](https://github.com/dawidbera/devops-observability-platform) | Terraform, Spring Boot, Kubernetes, Jenkins, SonarQube | Cloud-native DevOps & Observability platform featuring automated K8s infrastructure provisioning (k3d, Terraform), multi-stage Jenkins CI/CD pipelines with SonarQube quality gates, Nexus artifact management, and a full monitoring stack (Prometheus, Grafana, Loki). |
| [spring-boot-autoheal-operator](https://github.com/dawidbera/spring-boot-autoheal-operator) | Java, Spring Boot, Kubernetes, K8s Operator, CI/CD | Kubernetes-native operator for intelligent self-healing of Spring Boot microservices via JVM metrics and Actuator. |
| [kube-chargeback](https://github.com/dawidbera/kube-chargeback) | Java, Quarkus, Kubernetes, Kustomize, FinOps | Java-based Kubernetes showback/chargeback: a CronJob aggregates CPU/RAM requests into cost & budget alerts, while a REST API serves allocation and compliance reports. |
| [enterprise-logistics-hub](https://github.com/dawidbera/enterprise-logistics-hub) | Java, Quarkus, OpenShift, Kubernetes, Argo CD | Enterprise Logistics Hub (EGLH): A production-grade distributed logistics system built with Java (Quarkus), demonstrating advanced Kubernetes & OpenShift orchestration, GitOps, and cloud-native best practices. |
| [smarthealth-gitops](https://github.com/dawidbera/smarthealth-gitops) | Kubernetes, Argo CD, FinOps, GitOps | SmartHealth GitOps: Source of Truth for K8s manifests synced by Argo CD; KubeFinOps Bot opens optimization PRs. |

### 3. Event-Driven Microservices & Enterprise Domains (8)

| Repository | Stack | Focus & Key Capabilities |
| --- | --- | --- |
| [jakarta-event-ticketing](https://github.com/dawidbera/jakarta-event-ticketing) | Java 21, PostgreSQL | Enterprise event ticketing & reservation platform built on Jakarta EE 10, WildFly 34, PostgreSQL, JPA optimistic locking, JTA, and ActiveMQ Artemis JMS |
| [schema-retry](https://github.com/dawidbera/schema-retry) | Java, Kafka, Schema Registry, Redis | High-performance, non-blocking Kafka retry library for Java 21+ using Confluent Schema Registry and Redis |
| [cloud-event-platform](https://github.com/dawidbera/cloud-event-platform) | Python, FastAPI, Terraform, Kubernetes, Helm | Cloud Event Processing Platform demonstrating a distributed, event-driven backend built with Python, Apache Kafka, and Kubernetes. |
| [retail-edi-gateway](https://github.com/dawidbera/retail-edi-gateway) | C#, .NET 8, OpenTelemetry, EDIFACT, MediatR | Enterprise-grade .NET 8 EDI gateway for retail supply chain, featuring order orchestration, warehouse slot management, and full observability with OpenTelemetry. |
| [market-data-pipeline](https://github.com/dawidbera/market-data-pipeline) | Java 21, Spring Boot, Terraform, Kafka Streams, OpenTelemetry | High-performance real-time market data pipeline with Java 21 (Virtual Threads), Kafka Streams, TimescaleDB, and Angular. Features full Observability (Prometheus, Grafana, Jaeger) and automated Load Testing (Gatling). |
| [hybrid-scm-hub](https://github.com/dawidbera/hybrid-scm-hub) | Java, Spring Boot, Angular, Hexagonal Arch, PostgreSQL | A comprehensive solution for bridging On-Premise warehouse operations with Cloud analytics. |
| [smarthealth-platform](https://github.com/dawidbera/smarthealth-platform) | Java, Spring Boot, AWS, RabbitMQ, Angular | SmartHealth Platform - event‑driven healthcare microservices • Java 21 • Spring Boot 3.4 • Angular 21 • RabbitMQ • Keycloak • LocalStack |
| [insure-cloud](https://github.com/dawidbera/insure-cloud) | Java, Spring Boot, Terraform, AWS, Keycloak | Cloud-native Insurance Policy Management Platform with microservices (Java 21, Spring Boot 3.4), Angular 19 frontend, and AWS emulation (LocalStack). |

### 4. Cloud, AWS, Terraform & DevSecOps (12)

| Repository | Stack | Focus & Key Capabilities |
| --- | --- | --- |
| [aws-landing-zone-governance](https://github.com/dawidbera/aws-landing-zone-governance) | Python, Terraform, FinOps, LocalStack, AWS Config | Enterprise AWS Landing Zone & Governance with Terraform, Organizations SCPs, KMS-encrypted CloudTrail, Budgets FinOps alerts, and AWS Config compliance on LocalStack + Moto. |
| [aws-cicd-automation](https://github.com/dawidbera/aws-cicd-automation) | Terraform, GitHub Actions, LocalStack, Blue/Green, CI/CD | Automated CI/CD pipeline with GitHub Actions (act), Java 21, Checkstyle, OWASP Dependency-Check, Docker, Terraform, and Blue/Green deployment on LocalStack |
| [aws-serverless-datalake](https://github.com/dawidbera/aws-serverless-datalake) | Java, Spring Boot, Terraform, AWS, AWS Lambda | Serverless AWS Data Lake & Analytics platform (S3 tiers, Glue Data Catalog, Athena SQL, Spring Boot Audit Logger, Java 21 Avro/Parquet Lambda ETL, Terraform & LocalStack) |
| [aws-global-edge-networking](https://github.com/dawidbera/aws-global-edge-networking) | Terraform, AWS, LocalStack, CloudFront, Route 53 | AWS global edge networking, CloudFront OAC, Route 53, ACM, WAFv2, and multi-AZ VPC infrastructure with Terraform and LocalStack. |
| [eks-spring-blueprint](https://github.com/dawidbera/eks-spring-blueprint) | Java, Spring Boot, Terraform, AWS, EKS | Production-ready Amazon EKS blueprint for a Spring Boot API with Terraform, IRSA, AWS Load Balancer Controller, External Secrets Operator, S3, and k3d verification |
| [aws-stack-observability](https://github.com/dawidbera/aws-stack-observability) | Java 21, Spring Boot, Terraform, LocalStack, CloudWatch | Terraform AWS observability stack with Java 21 CloudWatch metrics, X-Ray telemetry, SNS alerting, and burn-and-rebuild DR on LocalStack. |
| [ecs-fargate-spring-boot](https://github.com/dawidbera/ecs-fargate-spring-boot) | Terraform, Java 21, Spring Boot, AWS, ECS Fargate | Containerized Spring Boot service on AWS ECS Fargate with Actuator health probes, SIGTERM graceful shutdown, Terraform IaC, and LocalStack emulation |
| [serverless-pdf-processor](https://github.com/dawidbera/serverless-pdf-processor) | Java, Terraform, AWS Lambda, LocalStack, S3 | Event-driven serverless PDF processor built with AWS Lambda (Java 21), S3, SQS (Results + DLQ), Terraform, and LocalStack. |
| [zero-trust-document-vault](https://github.com/dawidbera/zero-trust-document-vault) | Java, Spring Boot, Terraform, LocalStack, Secrets Manager | Zero-Trust Spring Boot Document Vault bootstrapping PostgreSQL credentials from AWS Secrets Manager via STS AssumeRole and Terraform-provisioned least-privilege IAM |
| [cloud-document-vault](https://github.com/dawidbera/cloud-document-vault) | Java, Spring Boot, Terraform, AWS, LocalStack | Full-stack AWS-native document vault built with Spring Boot (Java 21), Angular 19, Terraform, PostgreSQL, and LocalStack — featuring S3 presigned downloads, AWS Secrets Manager, and CloudWatch metrics. |
| [devsecops-cloudnative-sandbox](https://github.com/dawidbera/devsecops-cloudnative-sandbox) | Terraform, FastAPI, Kubernetes, Kyverno, Trivy | Production-grade, zero-cost DevSecOps platform sandbox running 100% locally with KinD, LocalStack, Terraform, Kyverno, Trivy Operator, Observability (Prometheus/Grafana/Loki), and GitHub Actions CI/CD under a Zero-Trust architecture. |
| [secure-serverless-marketplace](https://github.com/dawidbera/secure-serverless-marketplace) | Java, AWS, LocalStack, AWS SAM, Cognito | A collection of secure, high-performance serverless reference implementations (Marketplace & Event-Driven Image Processor) using AWS Lambda (Java 17), DynamoDB, Step Functions, Cognito, and LocalStack. |

### 5. Other Projects (1)

| Repository | Stack | Focus & Key Capabilities |
| --- | --- | --- |
| [bedrock-agent-gateway](https://github.com/dawidbera/bedrock-agent-gateway) | Documentation / IaC | No description provided. |
<!-- REPO_MAP:END -->

---

## Experience, Certifications & Links

- **Primary Domains:** Enterprise Cloud Architecture (AWS, Terraform, Zero-Trust), Kubernetes & OpenShift Platform Engineering (GitOps, Operators, FinOps), Distributed Event-Driven Systems (Java/Jakarta EE/Go/Python/.NET), and Production AI / MLOps / LLMOps (LangGraph, RAG, MCP, Evaluation Gates).
- **Selected Blueprints for Technical Reviewers:**
  - AI / MLOps / LLMOps: [agentic-mlops-platform](https://github.com/dawidbera/agentic-mlops-platform) | [llmops-sentinel](https://github.com/dawidbera/llmops-sentinel) | [rag-stream](https://github.com/dawidbera/rag-stream) | [mcp-bridge](https://github.com/dawidbera/mcp-bridge)
  - Cloud / DevSecOps: [aws-landing-zone-governance](https://github.com/dawidbera/aws-landing-zone-governance) | [devsecops-cloudnative-sandbox](https://github.com/dawidbera/devsecops-cloudnative-sandbox) | [eks-spring-blueprint](https://github.com/dawidbera/eks-spring-blueprint)
  - Platform / FinOps: [enterprise-logistics-hub](https://github.com/dawidbera/enterprise-logistics-hub) | [kube-zero](https://github.com/dawidbera/kube-zero) | [kube-tollgate](https://github.com/dawidbera/kube-tollgate)
  - Enterprise Java / .NET: [jakarta-event-ticketing](https://github.com/dawidbera/jakarta-event-ticketing) | [market-data-pipeline](https://github.com/dawidbera/market-data-pipeline) | [retail-edi-gateway](https://github.com/dawidbera/retail-edi-gateway)
- **Certifications & Profile Links:**
  - LinkedIn: [linkedin.com/in/dawid-bera](https://www.linkedin.com/in/dawid-bera/)
  - Cloud & Kubernetes Certifications:
    - [CKAD: Certified Kubernetes Application Developer (Credly)](https://www.credly.com/badges/d5f53f83-097f-4e1f-bad4-74b257737c25)
    - [AWS Certified Cloud Practitioner (Credly)](https://www.credly.com/badges/2e943ea2-58a5-4a46-8571-3bcf3f9b2931)
