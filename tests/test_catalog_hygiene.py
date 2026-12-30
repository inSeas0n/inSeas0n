#!/usr/bin/env python3
"""Stdlib-only hygiene and 117-repo SSOT invariants test suite for @inSeas0n."""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
EXPECTED_SHIPPED_REPOS = 117
EXPECTED_PILLAR_COUNTS = {"geometry": 12, "silicon": 15, "formal": 90}

SKIP_DIRS = {".git", ".pytest_cache", "__pycache__"}
TEXT_SUFFIXES = {".md", ".txt", ".json", ".py", ".yml", ".yaml", ".svg"}
TEXT_NAMES = {".gitattributes"}

RE_ZENODO_DOI = re.compile(r"^10\.5281/zenodo\.\d{7,9}$")
RE_PLACEHOLDER_DOI = re.compile(
    r"10\.5281/zenodo\.(?:xxxx|tbd|0{4,}|pending|\?)", re.IGNORECASE
)
RE_WIN_DRIVE_PATH = re.compile(r"[A-Za-z]:\\")
RE_UNIX_HOME_PATH = re.compile(r"(?:/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/)")
RE_FILE_URI = re.compile(r"file:///")
RE_GITHUB_REPO = re.compile(r"github\.com/inSeas0n/([A-Za-z0-9_.-]+)")
RE_MD_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
RE_HTML_SRC = re.compile(r'(?:src|srcset)="([^"]+)"')
RE_BADGE = re.compile(r"img\.shields\.io|badge\.svg")

# Split banned brand/domain tokens so the test file itself never embeds literal matches.
BANNED_IDENTITY_TOKENS = (
    "analytica" + ".gg",
    "linkedin" + ".com",
    "x.com/" + "analyticagg",
    "youtube.com/" + "@analytica_gg",
    "google " + "research",
    "anthro" + "pic",
    "nature " + "2-col",
    "nature preprint " + "pdf",
)

PUBLIC_CONTENT_FILES = (
    "README.md",
    "docs/CATALOG.md",
    "llms.txt",
    "llms-full.txt",
    "SKILL.md",
    "catalog.json",
    "facts.json",
    "assets/hero-dark.svg",
    "assets/hero-light.svg",
    "assets/research-map-dark.svg",
    "assets/research-map-light.svg",
)


def _iter_repo_text_files() -> list[Path]:
    files: list[Path] = []
    for path in sorted(REPO_ROOT.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in TEXT_SUFFIXES or path.name in TEXT_NAMES:
            files.append(path)
    return files


def _parse_catalog_md(text: str) -> dict[str, dict[str, Any]]:
    sections = re.split(r"(?=^### \[)", text, flags=re.MULTILINE)
    parsed: dict[str, dict[str, Any]] = {}
    for sec in sections:
        hdr = re.match(
            r"^### \[([^\]]+)\]\(https://github\.com/inSeas0n/([^)]+)\)"
            r" \(`([^`]+)` · `([^`]+)`",
            sec,
        )
        if not hdr:
            continue
        slug = hdr.group(2)
        vdoi_m = re.search(
            r"\*\*Version DOI:\*\* \[`([^`]+)`\]\(https://doi\.org/([^)]+)\)", sec
        )
        cdoi_m = re.search(
            r"\*\*Concept DOI:\*\* \[`([^`]+)`\]\(https://doi\.org/([^)]+)\)", sec
        )
        bib_doi_m = re.search(r"\bdoi\s*=\s*\{([^}]+)\}", sec)
        bib_ver_m = re.search(r"\bversion\s*=\s*\{([^}]+)\}", sec)
        parsed[slug] = {
            "name": hdr.group(1),
            "version": hdr.group(3),
            "date": hdr.group(4),
            "version_doi": vdoi_m.group(1) if vdoi_m else None,
            "version_doi_href": vdoi_m.group(2) if vdoi_m else None,
            "concept_doi": cdoi_m.group(1) if cdoi_m else None,
            "concept_doi_href": cdoi_m.group(2) if cdoi_m else None,
            "bibtex_doi": bib_doi_m.group(1) if bib_doi_m else None,
            "bibtex_version": bib_ver_m.group(1) if bib_ver_m else None,
        }
    return parsed


class TestCatalogHygiene(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.catalog = json.loads(
            (REPO_ROOT / "catalog.json").read_text(encoding="utf-8")
        )
        cls.facts = json.loads((REPO_ROOT / "facts.json").read_text(encoding="utf-8"))
        cls.readme_bytes = (REPO_ROOT / "README.md").read_bytes()
        cls.readme_text = cls.readme_bytes.decode("utf-8")
        cls.catalog_md_text = (REPO_ROOT / "docs" / "CATALOG.md").read_text(
            encoding="utf-8"
        )
        cls.llms_text = (REPO_ROOT / "llms.txt").read_text(encoding="utf-8")
        cls.llms_full_text = (REPO_ROOT / "llms-full.txt").read_text(encoding="utf-8")
        cls.skill_text = (REPO_ROOT / "SKILL.md").read_text(encoding="utf-8")
        cls.text_files = _iter_repo_text_files()

    def test_zero_crlf_across_all_text_files(self) -> None:
        crlf_files = [
            p.relative_to(REPO_ROOT).as_posix()
            for p in self.text_files
            if b"\r\n" in p.read_bytes()
        ]
        self.assertEqual(crlf_files, [], f"CRLF line endings found in: {crlf_files}")

    def test_zero_host_paths_or_local_file_uris(self) -> None:
        self_path = Path(__file__).resolve()
        leaks: list[str] = []
        for path in self.text_files:
            if path.resolve() == self_path:
                continue
            rel = path.relative_to(REPO_ROOT).as_posix()
            text = path.read_text(encoding="utf-8")
            for label, regex in (
                ("win_drive", RE_WIN_DRIVE_PATH),
                ("unix_home", RE_UNIX_HOME_PATH),
                ("file_uri", RE_FILE_URI),
            ):
                if regex.search(text):
                    leaks.append(f"{rel}:{label}")
        self.assertEqual(leaks, [], f"Host-path leaks detected: {leaks}")

    def test_exact_117_shipped_zenodo_doi_parity(self) -> None:
        cat_by_repo = {r["repo"]: r for r in self.catalog["repos"]}
        facts_by_repo = {r["repo"]: r for r in self.facts["repos"]}
        md_by_repo = _parse_catalog_md(self.catalog_md_text)

        self.assertEqual(len(self.catalog["repos"]), EXPECTED_SHIPPED_REPOS)
        self.assertEqual(len(cat_by_repo), EXPECTED_SHIPPED_REPOS)
        self.assertEqual(len(facts_by_repo), EXPECTED_SHIPPED_REPOS)
        self.assertEqual(len(md_by_repo), EXPECTED_SHIPPED_REPOS)
        self.assertEqual(set(cat_by_repo), set(facts_by_repo))
        self.assertEqual(set(cat_by_repo), set(md_by_repo))

        vdois = {r["versionDoi"] for r in self.catalog["repos"]}
        cdois = {r["conceptDoi"] for r in self.catalog["repos"]}
        self.assertEqual(len(vdois), EXPECTED_SHIPPED_REPOS)
        self.assertEqual(len(cdois), EXPECTED_SHIPPED_REPOS)

        for slug, ca in cat_by_repo.items():
            fa = facts_by_repo[slug]
            md = md_by_repo[slug]
            self.assertRegex(ca["versionDoi"], RE_ZENODO_DOI, slug)
            self.assertRegex(ca["conceptDoi"], RE_ZENODO_DOI, slug)
            self.assertEqual(ca["versionDoi"], fa["version_doi"], slug)
            self.assertEqual(ca["conceptDoi"], fa["concept_doi"], slug)
            self.assertEqual(ca["version"], fa["version"], slug)
            self.assertEqual(ca["date"], fa["date"], slug)

            self.assertEqual(md["version"], ca["version"], slug)
            self.assertEqual(md["date"], ca["date"], slug)
            self.assertEqual(md["version_doi"], ca["versionDoi"], slug)
            self.assertEqual(md["version_doi_href"], ca["versionDoi"], slug)
            self.assertEqual(md["concept_doi"], ca["conceptDoi"], slug)
            self.assertEqual(md["concept_doi_href"], ca["conceptDoi"], slug)
            self.assertEqual(md["bibtex_doi"], ca["versionDoi"], slug)
            self.assertEqual(md["bibtex_version"], ca["version"].lstrip("v"), slug)

            self.assertIn(f"doi:{ca['versionDoi']}", self.llms_full_text, slug)
            self.assertIn(f"- {slug} | {ca['version']} |", self.llms_full_text, slug)

        # Ensure zero placeholder/unminted DOI strings anywhere in the repo.
        self_path = Path(__file__).resolve()
        placeholders: list[str] = []
        for path in self.text_files:
            if path.resolve() == self_path:
                continue
            text = path.read_text(encoding="utf-8")
            if RE_PLACEHOLDER_DOI.search(text):
                placeholders.append(path.relative_to(REPO_ROOT).as_posix())
        self.assertEqual(placeholders, [], f"Placeholder DOIs found in: {placeholders}")

    def test_closed_world_github_repo_allowlist(self) -> None:
        allowed_slugs = {"inSeas0n"} | {r["repo"] for r in self.catalog["repos"]}
        unexpected: dict[str, set[str]] = {}
        for path in self.text_files:
            rel = path.relative_to(REPO_ROOT).as_posix()
            text = path.read_text(encoding="utf-8")
            for match in RE_GITHUB_REPO.finditer(text):
                slug = match.group(1).rstrip(".)],;\"'")
                if slug not in allowed_slugs:
                    unexpected.setdefault(rel, set()).add(slug)
        self.assertEqual(
            unexpected,
            {},
            f"Non-catalog GitHub repo links detected (possible private/embargo leak): {unexpected}",
        )

    def test_zero_broken_local_links_and_assets(self) -> None:
        broken: list[str] = []
        for rel in ("README.md", "docs/CATALOG.md", "SKILL.md"):
            md_path = REPO_ROOT / rel
            text = md_path.read_text(encoding="utf-8")
            for match in RE_MD_LINK.finditer(text):
                href = match.group(1).strip()
                if href.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_rel = href.split("#", 1)[0]
                if not target_rel:
                    continue
                target = (md_path.parent / target_rel).resolve()
                if not target.is_file():
                    broken.append(f"{rel} -> {href}")
        for match in RE_HTML_SRC.finditer(self.readme_text):
            src = match.group(1).strip()
            if src.startswith(("http://", "https://")):
                continue
            if not (REPO_ROOT / src).is_file():
                broken.append(f"README.md asset -> {src}")
        self.assertEqual(broken, [], f"Broken local links/assets: {broken}")

    def test_readme_flagships_pillars_palomar_and_budgets(self) -> None:
        self.assertLessEqual(len(self.readme_bytes), 8192)
        self.assertLessEqual(len(RE_BADGE.findall(self.readme_text)), 12)
        self.assertLessEqual(len(self.llms_text.encode("utf-8")), 8192)
        self.assertLessEqual(len(self.skill_text.encode("utf-8")), 6500)

        pillar_counts: dict[str, int] = {}
        for repo in self.catalog["repos"]:
            pillar = repo["pillar"]
            pillar_counts[pillar] = pillar_counts.get(pillar, 0) + 1
        self.assertEqual(pillar_counts, EXPECTED_PILLAR_COUNTS)
        self.assertEqual(sum(pillar_counts.values()), EXPECTED_SHIPPED_REPOS)

        cat_by_repo = {r["repo"]: r for r in self.catalog["repos"]}
        flagship_rows = re.findall(
            r"\| \[([^\]]+)\]\(https://github\.com/inSeas0n/([^)]+)\)"
            r" \[([^\]]+)\]\(https://doi\.org/([^)]+)\)",
            self.readme_text,
        )
        self.assertEqual(len(flagship_rows), 19)
        for _label, slug, ver, doi in flagship_rows:
            self.assertIn(slug, cat_by_repo)
            self.assertEqual(ver, cat_by_repo[slug]["version"], slug)
            self.assertEqual(doi, cat_by_repo[slug]["versionDoi"], slug)

        pal = self.catalog["palomarSummary"]
        fpal = self.facts["palomar_summary"]
        self.assertEqual(pal["totalRepos"], EXPECTED_SHIPPED_REPOS)
        self.assertEqual(pal["palomarReadyRepos"], 115)
        self.assertEqual(pal["leanRepos"], 115)
        self.assertEqual(pal["fiveKernelRepos"], 115)
        self.assertEqual(pal["challengeTheoremsPinned"], 5592)
        self.assertEqual(fpal["total_repos"], pal["totalRepos"])
        self.assertEqual(fpal["palomar_ready_repos"], pal["palomarReadyRepos"])
        self.assertEqual(fpal["lean_repos"], pal["leanRepos"])
        self.assertEqual(fpal["five_kernel_repos"], pal["fiveKernelRepos"])
        self.assertEqual(fpal["mathlib_challenge_repos"], pal["mathlibChallengeRepos"])
        self.assertEqual(fpal["challenge_theorems_pinned"], pal["challengeTheoremsPinned"])
        self.assertEqual(fpal["zero_axiom_pins"], pal["zeroAxiomPins"])
        self.assertEqual(fpal["zero_choice_pins"], pal["zeroChoicePins"])
        self.assertEqual(fpal["kernels"], pal["kernels"])
        self.assertIn("115/115", self.readme_text)
        self.assertIn("5,592", self.readme_text)
        self.assertIn("115/115", self.catalog_md_text)
        self.assertIn("5,592", self.catalog_md_text)
        self.assertIn("115/115", self.llms_text)
        self.assertIn("115/115", self.llms_full_text)
        self.assertIn("115/115", self.skill_text)

    def test_public_identity_and_non_affiliation_invariants(self) -> None:
        for label, text in (
            ("README.md", self.readme_text),
            ("llms.txt", self.llms_text),
            ("llms-full.txt", self.llms_full_text),
        ):
            self.assertIn("Jordan D. Endres", text, label)
            self.assertIn("0009-0007-1081-324X", text, label)
            self.assertIn("Gemini 4 Neon xHigh", text, label)
            self.assertIn("not affiliated with", text.lower(), label)
            self.assertIn("Google LLC", text, label)
            self.assertIn("Springer Nature", text, label)

        hits: list[str] = []
        for rel in PUBLIC_CONTENT_FILES:
            low = (REPO_ROOT / rel).read_text(encoding="utf-8").lower()
            for token in BANNED_IDENTITY_TOKENS:
                if token in low:
                    hits.append(f"{rel}:{token}")
        self.assertEqual(hits, [], f"Forbidden identity/brand strings found: {hits}")


if __name__ == "__main__":
    unittest.main()
