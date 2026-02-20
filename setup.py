from setuptools import setup, find_packages
import os

# Read the contents of README.md
this_directory = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(this_directory, "README.md"), encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="meddatasets",
    version="0.1.0",
    author="Renzo Caceres Rossi",
    author_email="arenzocaceresrossi@gmail.com",
    description=(
        "A curated collection of medical and healthcare datasets for data analysis, "
    "clinical research, epidemiology, and education. Includes cancer data, "
    "chronic disease diagnostics, hospital management records, public health "
    "statistics, and more from Kaggle sources."
    ),
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/lightbluetitan/meddatasets-py",
    project_urls={
        "Bug Tracker": "https://github.com/lightbluetitan/meddatasets-py/issues",
        "Documentation": "https://github.com/lightbluetitan/meddatasets-py",
        "Source Code": "https://github.com/lightbluetitan/meddatasets-py",
    },
    packages=find_packages(),
    include_package_data=True,
    package_data={
        "meddatasets": [
            "data/*.csv",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
    
    # Audience
    "Intended Audience :: Developers",
    "Intended Audience :: Education",
    "Intended Audience :: Science/Research",
    
    # License
    "License :: OSI Approved :: MIT License",
    
    # Topics
    "Topic :: Scientific/Engineering :: Medical Science Apps.",
    "Topic :: Scientific/Engineering :: Bio-Informatics",
    "Topic :: Scientific/Engineering :: Information Analysis",
    "Topic :: Software Development :: Libraries :: Python Modules",
    
    # Python Versions
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.8",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    
    # OS
    "Operating System :: OS Independent",
    
    # Language
    "Natural Language :: English",

    ],
    keywords=(
        "datasets, medical, healthcare, public health, epidemiology, clinical data, "
    "chronic diseases, cancer, diabetes, hospital management, "
    "health statistics, machine learning, data analysis, data science, research, kaggle"
    ),
    python_requires=">=3.8",
    install_requires=[
        "pandas>=1.5",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov",
            "black",
            "flake8",
            "mypy",
        ],
        "docs": [
            "mkdocs",
            "mkdocs-material",
        ],
    },
    license="MIT",
    zip_safe=False,
)