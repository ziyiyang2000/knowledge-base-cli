from setuptools import find_packages, setup

setup(
    name="knowledge-base-cli",
    version="0.1.0",
    packages=find_packages(),
    entry_points={"console_scripts": ["kb=knowledge_base.cli:main"]},
    extras_require={"dev": ["pytest>=7.0"]},
    python_requires=">=3.9",
    author="Ziyi Yang",
    license="MIT",
)
