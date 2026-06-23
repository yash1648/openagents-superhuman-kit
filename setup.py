#!/usr/bin/env python3
"""
Setup script for openagents-superhuman-kit.

Supports `pip install -e .` for development and `pip install .` for production.
Registers scripts as cross-platform console entry points.
"""

from pathlib import Path

from setuptools import find_packages, setup

HERE = Path(__file__).resolve().parent

# Read the README
long_description = (HERE / "README.md").read_text(encoding="utf-8")

# Collect all scripts from bin/
bin_dir = HERE / "bin"
scripts = sorted(str(f) for f in bin_dir.iterdir() if f.is_file() and not f.name.startswith("."))

# Also include the installer
scripts.append(str(HERE / "install.py"))

setup(
    name="openagents-superhuman-kit",
    version="1.0.0",
    description="Make ANY model outperform Claude Fable 5 — multi-agent orchestration, deep research, architecture design, API design, performance auditing, and self-improvement for OpenAgents Control",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="OpenAgents Community",
    license="MIT",
    python_requires=">=3.9",
    packages=find_packages(include=["openagents_superhuman*"]),
    scripts=scripts,
    include_package_data=True,
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
        "Topic :: Scientific Computing :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Application Frameworks",
    ],
    project_urls={
        "Homepage": "https://github.com/OpenAgents/openagents-superhuman-kit",
        "Source": "https://github.com/OpenAgents/openagents-superhuman-kit",
    },
)
