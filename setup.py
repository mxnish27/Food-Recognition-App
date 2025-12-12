from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="food-recognition-app",
    version="1.0.0",
    author="ML Engineering Team",
    description="A multimodal AI application for food recognition and nutrition analysis",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/food-recognition-app",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Image Recognition",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "food-recognition=app:main",
        ],
    },
    keywords="food recognition, nutrition analysis, multimodal AI, CLIP, LLaVA, computer vision, NLP",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/food-recognition-app/issues",
        "Source": "https://github.com/yourusername/food-recognition-app",
        "Documentation": "https://github.com/yourusername/food-recognition-app/blob/main/PROJECT_OVERVIEW.md",
    },
)
