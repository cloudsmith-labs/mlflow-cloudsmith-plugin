from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [
        line.strip() for line in fh if line.strip() and not line.startswith("#")
    ]

setup(
    name="mlflow-cloudsmith-plugin",
    version="0.1.0",
    author="Cloudsmith CEng",
    author_email="support@cloudsmith.com",
    description="MLflow plugin for storing artifacts in Cloudsmith repositories",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/bblizniak/mlflow-cloudsmith-plugin",
    project_urls={
        "Bug Tracker": "https://github.com/bblizniak/mlflow-cloudsmith-plugin/issues",
        "Documentation": "https://github.com/bblizniak/mlflow-cloudsmith-plugin#readme",
        "Source": "https://github.com/bblizniak/mlflow-cloudsmith-plugin",
    },
    packages=find_packages(exclude=["tests", "tests.*"]),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: Apache Software License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: System :: Archiving :: Packaging",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
            "black>=22.0",
            "flake8>=4.0",
            "mypy>=0.950",
        ],
        "test": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
        ],
    },
    entry_points={
        "mlflow.artifact_repository": [
            "cloudsmith=plugin.cloudsmith_repository:CloudsmithArtifactRepository"
        ],
    },
    keywords=[
        "mlflow",
        "cloudsmith",
        "artifacts",
        "machine-learning",
        "package-management",
        "storage",
    ],
    license="Apache License 2.0",
    include_package_data=True,
    zip_safe=False,
)
