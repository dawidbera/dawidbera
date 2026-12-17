# Dawid Bera — Cloud, Platform, DevSecOps & AI Architecture Portfolio

Welcome to my engineering portfolio. Across **36 public repositories**, this profile showcases production-oriented blueprints spanning **AI / LLMOps / MCP**, **AWS & Terraform Cloud Governance**, **Kubernetes / OpenShift / GitOps & FinOps**, and **Event-Driven Enterprise Systems** in **Java 21, Python, Go, C# (.NET 8), and HCL**.

> [!NOTE]
> Almost every blueprint is built to run **100% locally at zero cloud cost** using KinD / k3d, LocalStack, Moto, Docker Compose, and GitHub Actions (`act`), while maintaining production-grade IaC, security policies, observability, and CI/CD quality gates.

---

## Core Focus Areas

- **AI & LLMOps Architecture:** Corrective RAG (CRAG), hybrid dense + BM25 search, Model Context Protocol (MCP) servers, CI/CD LLM evaluation gates (DeepEval, Ragas), OpenTelemetry/Langfuse tracing, prompt-injection & PII guardrails, and AWS Bedrock / local LLM serving.
- **Cloud & DevSecOps (AWS & Terraform):** Enterprise AWS Landing Zones (Organizations SCPs, CloudTrail + KMS, AWS Config, Budgets), Zero-Trust IAM/STS, EKS & ECS Fargate blueprints, edge networking (CloudFront, WAFv2, Route 53), serverless pipelines, and Kyverno/Trivy/OWASP security automation.
- **Platform Engineering, GitOps & FinOps:** Red Hat OpenShift & Kubernetes operators (Go & Java), Argo CD GitOps closed-loop autoscaling/rightsizing, wake-on-traffic scale-to-zero, admission webhooks, and full observability stacks (Prometheus, Grafana, Loki, Jaeger, OpenTelemetry).
- **Event-Driven & Distributed Systems:** High-throughput Kafka / Kafka Streams / RabbitMQ microservices (Spring Boot 3.4, Quarkus, FastAPI, .NET 8) across fintech, healthcare, insurance, logistics, and retail EDI domains.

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
        EVT["Kafka / Kafka Streams / RabbitMQ / SQS"]
        SVC["Java 21 / Go / Python / .NET 8 Microservices"]
        LAKE["S3 Data Lake + Glue + Athena + PostgreSQL + Qdrant"]
    end

    subgraph AIPlatform["5. Enterprise AI, RAG & LLMOps"]
        RAG["rag-stream (CRAG + Hybrid Search) & clip-search"]
        MCP["mcp-bridge (AST Read-Only SQL + K8s Diagnostics)"]
        EVAL["llmops-sentinel (DeepEval / Ragas Gates + Guardrails)"]
        LLM["AWS Bedrock / Local LLMs (Ollama)"]
    end

    ORG --> CI
    NET --> K8S
    IAM --> SVC
    CI --> SEC --> GITOPS --> K8S
    K8S --> OPS --> OBS
    K8S --> SVC --> EVT --> LAKE
    SVC --> AIPlatform
    RAG --> LLM
    MCP --> K8S
    MCP --> LAKE
    EVAL --> LLM
    EVAL --> OBS
```

---

## Complete Repository Map (36 Repositories)

### 1. AI, LLMOps, RAG & MCP Agents (5)

| Repository | Stack | Focus & Key Capabilities |
| --- | --- | --- |
| [llmops-sentinel](https://github.com/dawidbera/llmops-sentinel) | Python, FastAPI, DeepEval, Ragas, Langfuse, OTel | Production LLMOps pipeline with CI/CD evaluation gates, latency/cost tracing, and input security guardrails |
| [rag-stream](https://github.com/dawidbera/rag-stream) | Python, FastAPI, Qdrant, Helm | Corrective RAG (CRAG), hybrid dense + BM25 + RRF search, cross-encoder reranking, hierarchical chunking, SSE citations |
| [mcp-bridge](https://github.com/dawidbera/mcp-bridge) | Python, MCP, SQLGlot, FastAPI, K8s SDK | Enterprise MCP server (stdio & SSE) with AST-verified read-only SQL, schema introspection, secret redaction, K8s diagnostics |
| [bedrock-document-vault](https://github.com/dawidbera/bedrock-document-vault) | Java 21, AWS Lambda, Bedrock, RDS, Terraform, Angular | Event-driven S3 -> Lambda -> AWS Bedrock (Claude/Llama) summarization & tagging with PostgreSQL |
| [clip-search](https://github.com/dawidbera/clip-search) | Java, Quarkus, LangChain4j, Ollama, OpenShift | Asynchronous file upload, text extraction, local LLM summarization, and Elasticsearch full-text search on OpenShift |

### 2. Cloud, AWS, Terraform & DevSecOps (12)

| Repository | Stack | Focus & Key Capabilities |
| --- | --- | --- |
| [aws-landing-zone-governance](https://github.com/dawidbera/aws-landing-zone-governance) | Terraform, Python, LocalStack, Moto | Enterprise AWS Landing Zone with Organizations SCPs, KMS CloudTrail, Budgets FinOps alerts, and AWS Config compliance |
| [devsecops-cloudnative-sandbox](https://github.com/dawidbera/devsecops-cloudnative-sandbox) | Terraform, KinD, Kyverno, Trivy, Grafana/Loki | Zero-cost local DevSecOps platform sandbox under Zero-Trust architecture with automated admission & vulnerability checks |
| [eks-spring-blueprint](https://github.com/dawidbera/eks-spring-blueprint) | Terraform, EKS, IRSA, Helm, Kustomize, Spring Boot | Production-ready Amazon EKS blueprint with ALB Controller, External Secrets Operator, S3, and k3d verification |
| [aws-cicd-automation](https://github.com/dawidbera/aws-cicd-automation) | Terraform, GitHub Actions (`act`), Docker, Java 21 | Automated CI/CD pipeline with Checkstyle, OWASP Dependency-Check, and Blue/Green deployment on LocalStack |
| [aws-global-edge-networking](https://github.com/dawidbera/aws-global-edge-networking) | Terraform, CloudFront, Route 53, ACM, WAFv2 | Global edge networking, CloudFront OAC, DNS, TLS certificates, WAF rules, and multi-AZ VPC infrastructure |
| [aws-stack-observability](https://github.com/dawidbera/aws-stack-observability) | Terraform, Java 21, CloudWatch, X-Ray, SNS | AWS observability stack with telemetry, alerting, and burn-and-rebuild disaster recovery on LocalStack |
| [aws-serverless-datalake](https://github.com/dawidbera/aws-serverless-datalake) | Java 21, S3, Glue, Athena, Lambda, Terraform | Serverless data lake with S3 tiers, Glue Data Catalog, Athena SQL, and Avro/Parquet Lambda ETL |
| [ecs-fargate-spring-boot](https://github.com/dawidbera/ecs-fargate-spring-boot) | Terraform, ECS Fargate, Docker, Spring Boot | Containerized Spring Boot on ECS Fargate with Actuator probes and SIGTERM graceful shutdown |
| [zero-trust-document-vault](https://github.com/dawidbera/zero-trust-document-vault) | Java 21, Spring Cloud AWS, STS, Secrets Manager | Zero-Trust credential bootstrapping via STS AssumeRole and least-privilege Terraform IAM |
| [cloud-document-vault](https://github.com/dawidbera/cloud-document-vault) | Java 21, Angular 19, S3, Secrets Manager, Terraform | Full-stack AWS-native document vault with S3 presigned URLs and CloudWatch metrics |
| [serverless-pdf-processor](https://github.com/dawidbera/serverless-pdf-processor) | Java 21, AWS Lambda, S3, SQS + DLQ, Terraform | Event-driven serverless PDF processing pipeline with dead-letter queue resilience |
| [secure-serverless-marketplace](https://github.com/dawidbera/secure-serverless-marketplace) | Java, AWS SAM, DynamoDB, Step Functions, Cognito | Secure serverless reference implementations with KMS, Kinesis, and Cognito authentication |

### 3. Kubernetes, OpenShift, GitOps & FinOps (12)

| Repository | Stack | Focus & Key Capabilities |
| --- | --- | --- |
| [enterprise-logistics-hub](https://github.com/dawidbera/enterprise-logistics-hub) | Java, Quarkus, OpenShift, Argo CD, Helm | Distributed logistics platform demonstrating OpenShift builds/routes, HPA, NetworkPolicy, and GitOps |
| [trade-mesh](https://github.com/dawidbera/trade-mesh) | Java 21, Quarkus, gRPC, GraphQL, OpenShift | Real-time financial data mesh with TimescaleDB, Redis, and RabbitMQ on Red Hat OpenShift |
| [devops-observability-platform](https://github.com/dawidbera/devops-observability-platform) | Terraform, k3d, Jenkins, SonarQube, Nexus | Automated K8s provisioning, multi-stage Jenkins CI/CD quality gates, and Prometheus/Grafana/Loki stack |
| [spring-boot-autoheal-operator](https://github.com/dawidbera/spring-boot-autoheal-operator) | Java, Kubernetes Operator, Actuator, SRE | Kubernetes-native operator for intelligent self-healing of Spring Boot microservices via JVM metrics |
| [kube-zero](https://github.com/dawidbera/kube-zero) | Go, Kubernetes Operator, Helm, Prometheus | FinOps Auto-Sleep & Wake-on-Traffic operator with transparent request buffering and savings metrics |
| [kube-tollgate](https://github.com/dawidbera/kube-tollgate) | Go, Mutating/Validating Webhooks, CRD | Automated Kubernetes FinOps gatekeeper enforcing namespace budgets and cost tag inheritance |
| [kube-cost-lens](https://github.com/dawidbera/kube-cost-lens) | Go, Bubbletea, client-go | Interactive FinOps Terminal UI (TUI) for cluster waste analysis and one-click rightsizing patches |
| [cost-stream](https://github.com/dawidbera/cost-stream) | Go, gRPC, Hexagonal Architecture, Redis, Postgres | High-throughput FinOps cloud cost and OpenTelemetry aggregation engine |
| [kube-finops-autopilot](https://github.com/dawidbera/kube-finops-autopilot) | Java, Spring Boot, Argo CD, Prometheus, Kafka | Closed-loop GitOps FinOps autopilot computing rightsizing recommendations and opening Argo CD PRs |
| [kube-chargeback](https://github.com/dawidbera/kube-chargeback) | Java, Quarkus, React/TypeScript, Kustomize | Kubernetes showback/chargeback CronJob and REST API for CPU/RAM allocation and budget alerts |
| [billing-pipeline](https://github.com/dawidbera/billing-pipeline) | Java, Spring Boot, k3d/K3s, Argo CD, LocalStack | Billing pipeline deployed on K3s/k3d integrated with S3 and Argo CD GitOps |
| [smarthealth-gitops](https://github.com/dawidbera/smarthealth-gitops) | Argo CD, Kubernetes, GitOps, FinOps | Declarative GitOps source-of-truth repository synced by Argo CD with automated KubeFinOps optimization PRs |

### 4. Event-Driven Microservices & Enterprise Domains (7)

| Repository | Stack | Focus & Key Capabilities |
| --- | --- | --- |
| [market-data-pipeline](https://github.com/dawidbera/market-data-pipeline) | Java 21 (Virtual Threads), Kafka Streams, TimescaleDB | Real-time fintech data pipeline with Jaeger/OTel observability and Gatling load testing |
| [schema-retry](https://github.com/dawidbera/schema-retry) | Java 21, Kafka, Confluent Schema Registry, Avro, Redis | High-performance non-blocking Kafka retry library using virtual threads and Schema Registry |
| [cloud-event-platform](https://github.com/dawidbera/cloud-event-platform) | Python, FastAPI, Kafka, Kubernetes, Terraform | Distributed event-driven backend processing platform with Helm and GitHub Actions |
| [smarthealth-platform](https://github.com/dawidbera/smarthealth-platform) | Java 21, Spring Boot 3.4, RabbitMQ, Keycloak, Angular 21 | Event-driven healthcare microservices architecture with identity management and LocalStack AWS integration |
| [insure-cloud](https://github.com/dawidbera/insure-cloud) | Java 21, DDD, DynamoDB, Elasticsearch, Vault, Keycloak | Cloud-native insurance policy management microservices platform |
| [hybrid-scm-hub](https://github.com/dawidbera/hybrid-scm-hub) | Java, Spring Boot, Hexagonal Architecture, WebSocket | Supply chain management platform bridging on-premise warehouse operations with cloud analytics |
| [retail-edi-gateway](https://github.com/dawidbera/retail-edi-gateway) | C#, .NET 8, Clean Architecture, MediatR, OpenTelemetry | Enterprise EDIFACT retail supply chain gateway with order orchestration and OTel tracing |

---

## Experience, Certifications & Links

- **Primary Domains:** Enterprise Cloud Architecture (AWS, Terraform, Zero-Trust), Kubernetes & OpenShift Platform Engineering (GitOps, Operators, FinOps), Distributed Event-Driven Systems (Java/Go/Python), and Production AI / LLMOps (RAG, MCP, Evaluation Gates).
- **Selected Blueprints for Technical Reviewers:**
  - AI / LLMOps: [llmops-sentinel](https://github.com/dawidbera/llmops-sentinel) | [rag-stream](https://github.com/dawidbera/rag-stream) | [mcp-bridge](https://github.com/dawidbera/mcp-bridge)
  - Cloud / DevSecOps: [aws-landing-zone-governance](https://github.com/dawidbera/aws-landing-zone-governance) | [devsecops-cloudnative-sandbox](https://github.com/dawidbera/devsecops-cloudnative-sandbox) | [eks-spring-blueprint](https://github.com/dawidbera/eks-spring-blueprint)
  - Platform / FinOps: [enterprise-logistics-hub](https://github.com/dawidbera/enterprise-logistics-hub) | [kube-zero](https://github.com/dawidbera/kube-zero) | [kube-tollgate](https://github.com/dawidbera/kube-tollgate)
- **Certifications & CV Links:**
  - LinkedIn / CV: *Add profile URL*
  - Cloud & Kubernetes Certifications: *Add Credly / verification links*
