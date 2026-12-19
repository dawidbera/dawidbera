"""Offline unit tests for scripts/update_readme.py."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import update_readme  # noqa: E402


SAMPLE_README = """# Profile

Portfolio across **<!-- REPO_COUNT:START -->0<!-- REPO_COUNT:END --> public repositories**.

<!-- REPO_MAP:START -->
old content
<!-- REPO_MAP:END -->
"""


class UpdateReadmeTests(unittest.TestCase):
    """Verify repository classification, formatting, and marker replacement."""

    def test_classify_repositories_into_expected_pillars(self) -> None:
        repos = [
            {
                "name": "llmops-sentinel",
                "html_url": "https://github.com/dawidbera/llmops-sentinel",
                "language": "Python",
                "topics": ["llmops", "deepeval", "fastapi"],
                "description": "LLMOps pipeline",
                "updated_at": "2026-12-01T00:00:00Z",
            },
            {
                "name": "clip-search",
                "html_url": "https://github.com/dawidbera/clip-search",
                "language": "Java",
                "topics": ["ai", "langchain4j", "openshift"],
                "description": "Search on OpenShift",
                "updated_at": "2026-12-02T00:00:00Z",
            },
            {
                "name": "kube-zero",
                "html_url": "https://github.com/dawidbera/kube-zero",
                "language": "Go",
                "topics": ["finops", "kubernetes-operator", "helm"],
                "description": "Scale to zero operator",
                "updated_at": "2026-12-03T00:00:00Z",
            },
            {
                "name": "aws-landing-zone-governance",
                "html_url": "https://github.com/dawidbera/aws-landing-zone-governance",
                "language": "Python",
                "topics": ["aws-organizations", "terraform", "devsecops"],
                "description": "AWS Landing Zone",
                "updated_at": "2026-12-04T00:00:00Z",
            },
            {
                "name": "market-data-pipeline",
                "html_url": "https://github.com/dawidbera/market-data-pipeline",
                "language": "Java",
                "topics": ["apache-kafka", "kafka-streams", "java-21", "terraform"],
                "description": "Market pipeline | low latency",
                "updated_at": "2026-12-05T00:00:00Z",
            },
            {
                "name": "jakarta-event-ticketing",
                "html_url": "https://github.com/dawidbera/jakarta-event-ticketing",
                "language": "Java",
                "topics": [],
                "description": "Jakarta EE 10 ticketing platform",
                "updated_at": "2026-12-06T00:00:00Z",
            },
        ]

        updated = update_readme.update_readme_content(SAMPLE_README, repos)

        self.assertIn("<!-- REPO_COUNT:START -->6<!-- REPO_COUNT:END -->", updated)
        self.assertIn("## Complete Repository Map (6 Repositories)", updated)
        self.assertIn("### 1. AI, LLMOps, RAG & MCP Agents (2)", updated)
        self.assertIn("### 2. Kubernetes, OpenShift, GitOps & FinOps (1)", updated)
        self.assertIn("### 3. Event-Driven Microservices & Enterprise Domains (2)", updated)
        self.assertIn("### 4. Cloud, AWS, Terraform & DevSecOps (1)", updated)
        self.assertNotIn("Other Projects", updated)
        self.assertIn("Market pipeline \\| low latency", updated)
        self.assertIn("Java 21", updated)

    def test_missing_markers_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            update_readme.update_readme_content("# No markers here", [])


if __name__ == "__main__":
    unittest.main()
