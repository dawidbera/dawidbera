#!/usr/bin/env python3
"""Synchronize the repository map and count in README.md from GitHub public repos."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any

DEFAULT_OWNER = "dawidbera"
API_BASE = "https://api.github.com"

COUNT_START = "<!-- REPO_COUNT:START -->"
COUNT_END = "<!-- REPO_COUNT:END -->"
MAP_START = "<!-- REPO_MAP:START -->"
MAP_END = "<!-- REPO_MAP:END -->"


@dataclass(frozen=True)
class CategoryRule:
    """Ordered classification rule mapping repository metadata to a README section."""

    slug: str
    title: str
    topics: frozenset[str]
    name_prefixes: tuple[str, ...] = ()
    exact_names: frozenset[str] = frozenset()


CATEGORY_RULES: tuple[CategoryRule, ...] = (
    CategoryRule(
        slug="ai",
        title="AI, LLMOps, RAG & MCP Agents",
        topics=frozenset(
            {
                "ai",
                "ai-agents",
                "aws-bedrock",
                "deepeval",
                "langchain",
                "langchain4j",
                "langfuse",
                "langgraph",
                "llm",
                "llm-agents",
                "llmops",
                "mcp",
                "mcp-server",
                "mlflow",
                "mlops",
                "model-context-protocol",
                "qdrant",
                "rag",
                "ragas",
                "retrieval-augmented-generation",
                "vllm",
            }
        ),
    ),
    CategoryRule(
        slug="k8s_finops",
        title="Kubernetes, OpenShift, GitOps & FinOps",
        topics=frozenset(
            {
                "argocd",
                "finops",
                "gitops",
                "jenkins",
                "k3d",
                "k3s",
                "kubernetes-controller",
                "kubernetes-operator",
                "mutating-webhook",
                "nexus",
                "openshift",
                "sonarqube",
                "validating-webhook",
            }
        ),
        name_prefixes=("kube-",),
        exact_names=frozenset(
            {
                "billing-pipeline",
                "devops-observability-platform",
                "enterprise-logistics-hub",
                "smarthealth-gitops",
                "spring-boot-autoheal-operator",
                "trade-mesh",
            }
        ),
    ),
    CategoryRule(
        slug="event_driven",
        title="Event-Driven Microservices & Enterprise Domains",
        topics=frozenset(
            {
                "apache-kafka",
                "ddd",
                "edi",
                "edifact",
                "fintech",
                "healthcare",
                "jakarta-ee",
                "jms",
                "kafka",
                "kafka-streams",
                "schema-registry",
                "supply-chain",
                "wildfly",
            }
        ),
        exact_names=frozenset(
            {
                "cloud-event-platform",
                "hybrid-scm-hub",
                "insure-cloud",
                "jakarta-event-ticketing",
                "market-data-pipeline",
                "retail-edi-gateway",
                "schema-retry",
                "smarthealth-platform",
            }
        ),
    ),
    CategoryRule(
        slug="cloud_devsecops",
        title="Cloud, AWS, Terraform & DevSecOps",
        topics=frozenset(
            {
                "acm",
                "aws",
                "aws-athena",
                "aws-budgets",
                "aws-config",
                "aws-glue",
                "aws-lambda",
                "aws-organizations",
                "aws-sam",
                "aws-secrets-manager",
                "azure",
                "blue-green-deployment",
                "cloudfront",
                "cloudtrail",
                "cloudwatch",
                "devsecops",
                "ecs-fargate",
                "eks",
                "external-secrets",
                "irsa",
                "kyverno",
                "landing-zone",
                "localstack",
                "route53",
                "serverless",
                "terraform",
                "trivy",
                "wafv2",
                "zero-trust",
            }
        ),
        name_prefixes=("aws-", "azure-"),
        exact_names=frozenset(
            {
                "aws-landing-zone-governance",
                "eks-spring-blueprint",
            }
        ),
    ),
)

OTHER_TITLE = "Other Projects"

TOPIC_DISPLAY_MAP: dict[str, str] = {
    "ai-agents": "AI Agents",
    "angular": "Angular",
    "apache-kafka": "Kafka",
    "argocd": "Argo CD",
    "aspnetcore": ".NET 8",
    "aws": "AWS",
    "aws-athena": "Athena",
    "aws-bedrock": "AWS Bedrock",
    "aws-config": "AWS Config",
    "aws-glue": "AWS Glue",
    "aws-lambda": "AWS Lambda",
    "aws-organizations": "Organizations",
    "aws-sam": "AWS SAM",
    "aws-secrets-manager": "Secrets Manager",
    "azure": "Azure",
    "blue-green-deployment": "Blue/Green",
    "bubbletea": "Bubbletea",
    "ci-cd": "CI/CD",
    "cloudfront": "CloudFront",
    "cloudwatch": "CloudWatch",
    "cognito": "Cognito",
    "crd": "CRD",
    "ddd": "DDD",
    "deepeval": "DeepEval",
    "devsecops": "DevSecOps",
    "docker": "Docker",
    "dynamodb": "DynamoDB",
    "ecs-fargate": "ECS Fargate",
    "edifact": "EDIFACT",
    "eks": "EKS",
    "elasticsearch": "Elasticsearch",
    "external-secrets": "External Secrets",
    "fastapi": "FastAPI",
    "finops": "FinOps",
    "gatling": "Gatling",
    "github-actions": "GitHub Actions",
    "gitops": "GitOps",
    "go": "Go",
    "grafana": "Grafana",
    "graphql": "GraphQL",
    "grpc": "gRPC",
    "helm": "Helm",
    "hexagonal-architecture": "Hexagonal Arch",
    "irsa": "IRSA",
    "java-21": "Java 21",
    "jenkins": "Jenkins",
    "k3d": "k3d",
    "kafka": "Kafka",
    "kafka-streams": "Kafka Streams",
    "keycloak": "Keycloak",
    "kind": "KinD",
    "kubernetes": "Kubernetes",
    "kubernetes-operator": "K8s Operator",
    "kustomize": "Kustomize",
    "kyverno": "Kyverno",
    "langchain4j": "LangChain4j",
    "langfuse": "Langfuse",
    "langgraph": "LangGraph",
    "localstack": "LocalStack",
    "loki": "Loki",
    "mcp": "MCP",
    "mediatr": "MediatR",
    "mlflow": "MLflow",
    "mutating-webhook": "Webhooks",
    "nexus": "Nexus",
    "ollama": "Ollama",
    "openshift": "OpenShift",
    "opentelemetry": "OpenTelemetry",
    "postgresql": "PostgreSQL",
    "prometheus": "Prometheus",
    "python": "Python",
    "qdrant": "Qdrant",
    "quarkus": "Quarkus",
    "rabbitmq": "RabbitMQ",
    "ragas": "Ragas",
    "react": "React",
    "redis": "Redis",
    "route53": "Route 53",
    "s3": "S3",
    "schema-registry": "Schema Registry",
    "sonarqube": "SonarQube",
    "spring-boot": "Spring Boot",
    "sqlglot": "SQLGlot",
    "step-functions": "Step Functions",
    "sts": "STS",
    "terraform": "Terraform",
    "timescaledb": "TimescaleDB",
    "trivy": "Trivy",
    "vault": "Vault",
    "vllm": "vLLM",
    "wafv2": "WAFv2",
    "x-ray": "X-Ray",
}

LANGUAGE_DISPLAY_MAP: dict[str, str] = {
    "C#": "C#",
    "Go": "Go",
    "HCL": "Terraform",
    "Java": "Java",
    "Python": "Python",
}

PREFERRED_TOPIC_ORDER: tuple[str, ...] = (
    "java-21",
    "aspnetcore",
    "fastapi",
    "spring-boot",
    "quarkus",
    "terraform",
    "aws",
    "azure",
    "eks",
    "ecs-fargate",
    "aws-lambda",
    "aws-bedrock",
    "openshift",
    "kubernetes",
    "kubernetes-operator",
    "argocd",
    "helm",
    "kustomize",
    "finops",
    "deepeval",
    "ragas",
    "langfuse",
    "langgraph",
    "langchain4j",
    "mcp",
    "qdrant",
    "mlflow",
    "vllm",
    "ollama",
    "kafka",
    "kafka-streams",
    "apache-kafka",
    "rabbitmq",
    "schema-registry",
    "kyverno",
    "trivy",
    "jenkins",
    "sonarqube",
    "github-actions",
    "opentelemetry",
    "prometheus",
    "grafana",
    "keycloak",
    "localstack",
    "angular",
    "react",
)


def fetch_public_repos(owner: str, token: str | None = None) -> list[dict[str, Any]]:
    """Fetch all non-fork public owner repositories for the given GitHub user."""
    repos: list[dict[str, Any]] = []
    page = 1

    while True:
        url = f"{API_BASE}/users/{owner}/repos?per_page=100&type=owner&sort=updated&page={page}"
        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "dawidbera-profile-readme-sync",
        }
        if token:
            headers["Authorization"] = f"Bearer {token}"

        request = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(request, timeout=30) as response:
            batch = json.loads(response.read().decode("utf-8"))

        if not batch:
            break

        for repo in batch:
            name = str(repo.get("name", ""))
            if repo.get("fork") or repo.get("private") or name.lower() == owner.lower():
                continue
            repos.append(repo)

        if len(batch) < 100:
            break
        page += 1

    return repos


def classify_repo(repo: dict[str, Any]) -> str:
    """Assign a repository to one of the curated portfolio category titles."""
    name = str(repo.get("name", "")).lower()
    topics = {str(t).lower() for t in (repo.get("topics") or [])}

    # Explicit overrides win first so cross-cutting repos stay in their primary pillar.
    for rule in CATEGORY_RULES:
        if name in rule.exact_names:
            return rule.title

    for rule in CATEGORY_RULES:
        if any(name.startswith(prefix) for prefix in rule.name_prefixes):
            return rule.title
        if topics & rule.topics:
            return rule.title

    return OTHER_TITLE


def format_stack(repo: dict[str, Any], max_items: int = 5) -> str:
    """Build a concise, readable stack summary from repository language and topics."""
    items: list[str] = []
    language = repo.get("language")
    if isinstance(language, str) and language:
        items.append(LANGUAGE_DISPLAY_MAP.get(language, language))

    topics = [str(t).lower() for t in (repo.get("topics") or [])]
    topic_set = set(topics)

    # Prefer curated high-signal topics first, then fall back to remaining mapped topics.
    ordered_candidates = [t for t in PREFERRED_TOPIC_ORDER if t in topic_set]
    ordered_candidates.extend(t for t in topics if t not in ordered_candidates)

    for topic in ordered_candidates:
        label = TOPIC_DISPLAY_MAP.get(topic)
        if not label:
            continue
        if label in items or any(label in existing for existing in items):
            continue
        if label == "Java 21" and "Java" in items:
            items[items.index("Java")] = "Java 21"
            continue
        items.append(label)
        if len(items) >= max_items:
            break

    return ", ".join(items) if items else "Documentation / IaC"


def sanitize_cell(text: str | None) -> str:
    """Escape Markdown table pipes and normalize whitespace for clean table rows."""
    cleaned = " ".join((text or "No description provided.").split())
    return cleaned.replace("|", "\\|")


def render_repo_map(repos: list[dict[str, Any]]) -> str:
    """Render the grouped Markdown tables inside the REPO_MAP marker block."""
    grouped: dict[str, list[dict[str, Any]]] = {rule.title: [] for rule in CATEGORY_RULES}
    grouped[OTHER_TITLE] = []

    for repo in repos:
        grouped[classify_repo(repo)].append(repo)

    lines: list[str] = [f"## Complete Repository Map ({len(repos)} Repositories)", ""]

    ordered_titles = [rule.title for rule in CATEGORY_RULES] + [OTHER_TITLE]
    section_index = 0
    for title in ordered_titles:
        bucket = grouped[title]
        if not bucket:
            continue
        section_index += 1
        bucket.sort(key=lambda r: (str(r.get("updated_at", "")), str(r.get("name", ""))), reverse=True)
        lines.append(f"### {section_index}. {title} ({len(bucket)})")
        lines.append("")
        lines.append("| Repository | Stack | Focus & Key Capabilities |")
        lines.append("| --- | --- | --- |")
        for repo in bucket:
            name = str(repo["name"])
            html_url = str(repo["html_url"])
            stack = sanitize_cell(format_stack(repo))
            desc = sanitize_cell(repo.get("description"))
            lines.append(f"| [{name}]({html_url}) | {stack} | {desc} |")
        lines.append("")

    return "\n".join(lines).rstrip()


def replace_marker_block(content: str, start_marker: str, end_marker: str, replacement: str, inline: bool = False) -> str:
    """Replace text enclosed between start_marker and end_marker deterministically."""
    pattern = re.compile(
        re.escape(start_marker) + r".*?" + re.escape(end_marker),
        flags=re.DOTALL,
    )
    if not pattern.search(content):
        raise ValueError(f"Missing required markers: {start_marker} ... {end_marker}")

    if inline:
        block = f"{start_marker}{replacement}{end_marker}"
    else:
        block = f"{start_marker}\n{replacement}\n{end_marker}"

    return pattern.sub(lambda _: block, content, count=1)


def update_readme_content(readme_text: str, repos: list[dict[str, Any]]) -> str:
    """Return updated README.md content with synchronized count and repository tables."""
    updated = replace_marker_block(
        readme_text,
        COUNT_START,
        COUNT_END,
        str(len(repos)),
        inline=True,
    )
    updated = replace_marker_block(
        updated,
        MAP_START,
        MAP_END,
        render_repo_map(repos),
        inline=False,
    )
    return updated


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments for local runs and CI checks."""
    parser = argparse.ArgumentParser(description="Update profile README.md from GitHub repositories.")
    parser.add_argument("--owner", default=os.environ.get("GITHUB_OWNER", DEFAULT_OWNER), help="GitHub username")
    parser.add_argument("--readme", type=Path, default=Path("README.md"), help="Path to README.md")
    parser.add_argument("--dry-run", action="store_true", help="Print whether changes would be written without editing")
    parser.add_argument("--check", action="store_true", help="Exit with code 1 if README.md is out of date")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""
    args = parse_args(argv)
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    repos = fetch_public_repos(args.owner, token=token)
    original = args.readme.read_text(encoding="utf-8")
    updated = update_readme_content(original, repos)

    changed = updated != original
    if args.check:
        if changed:
            print("README.md is out of date.", file=sys.stderr)
            return 1
        print(f"README.md is up to date ({len(repos)} repositories).")
        return 0

    if args.dry_run:
        print(f"Dry run complete: {len(repos)} repositories fetched; changed={changed}.")
        return 0

    if changed:
        args.readme.write_text(updated, encoding="utf-8")
        print(f"Updated {args.readme} with {len(repos)} repositories.")
    else:
        print(f"No changes needed for {args.readme} ({len(repos)} repositories).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
