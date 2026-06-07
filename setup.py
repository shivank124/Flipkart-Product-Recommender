from setuptools import setup, find_packages

with open('requirements.txt', 'r') as f:
    requirement = f.read().splitlines()


setup(
    name="flipkart-product-recommender",
    version='0.1',
    author="Shivank",
    packages=find_packages(),
    install_requires=requirement
)