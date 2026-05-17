"""
NL2Viz Pro - Natural Language to Visualization Engine

A production-grade Python library for converting natural language queries 
into beautiful, insightful visualizations.
"""
from setuptools import setup, find_packages
from pathlib import Path

README_FILE = Path(__file__).parent / "README.md"
readme_content = README_FILE.read_text(encoding="utf-8") if README_FILE.exists() else ""

setup(
    name="nl2viz-pro",
    version="1.0.0",
    author="AI Systems",
    author_email="dheenkamal681@gmail.com",
    description="Natural Language to Visualization Engine",
    long_description=readme_content,
    long_description_content_type="text/markdown",
    url="https://github.com/kamaldheen20/nl2viz-pro",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Visualization",
        "Topic :: Office/Business",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "pandas>=1.3.0",
        "numpy>=1.20.0",
        "matplotlib>=3.5.0",
        "seaborn>=0.11.0",
        "plotly>=5.0.0",
        "openpyxl>=3.0.0",
        "gradio>=3.0.0",
    ],
    entry_points={
        'console_scripts': [
            'nl2viz=cli:main',
        ],
    },
    keywords='visualization natural-language nlp data-analysis charts',
    project_urls={
        "Bug Reports": "https://github.com/kamaldheen20/nl2viz-pro/issues",
        "Documentation": "https://github.com/kamaldheen20/nl2viz-pro#readme",
        "Source Code": "https://github.com/kamaldheen20/nl2viz-pro",
    },
)
