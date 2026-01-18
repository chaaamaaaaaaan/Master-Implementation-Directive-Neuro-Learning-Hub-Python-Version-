"""
Setup script for Neuro-Learning Hub
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="neuro-learning-hub",
    version="1.0.0",
    author="Neuro-Learning Research",
    description="Brain-optimized learning efficiency desktop application",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[
        "PyQt6>=6.4.0",
        "sounddevice>=0.4.6",
        "numpy>=1.24.0",
        "pyqtgraph>=0.13.3",
    ],
    entry_points={
        "console_scripts": [
            "neuro-hub=main:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
