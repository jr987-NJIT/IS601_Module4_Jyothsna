"""
Setup configuration for the Professional Calculator Application.
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="professional-calculator",
    version="1.0.0",
    author="Jyothsna",
    author_email="jr987@njit.edu",
    description="A modular, professional-grade command-line calculator application",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/jr987-NJIT/IS601_Module4_Jyothsna",
    project_urls={
        "Bug Tracker": "https://github.com/jr987-NJIT/IS601_Module4_Jyothsna/issues",
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Mathematics",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "black",
            "isort",
            "flake8",
            "mypy",
            "bandit",
            "pre-commit",
        ],
    },
    entry_points={
        "console_scripts": [
            "calculator=app.calculator.calculator:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)