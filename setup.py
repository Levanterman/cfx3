"""Python setup.py for cfx3 package"""
import io
import os
from setuptools import find_packages, setup


def read(*paths, **kwargs):
    """Read the contents of a text file safely.
    >>> read("cfx3", "VERSION")
    '0.1.0'
    >>> read("README.md")
    ...
    """

    content = ""
    with io.open(
        os.path.join(os.path.dirname(__file__), *paths),
        encoding=kwargs.get("encoding", "utf8"),
    ) as open_file:
        content = open_file.read().strip()
    return content


def read_requirements(path):
    return [
        line.strip()
        for line in read(path).split("\n")
        if not line.startswith(('"', "#", "-", "git+"))
    ]


setup(
    name="cfx3",
    version=read("cfx3", "VERSION"),
    description="Awesome cfx3 created by Levanterman",
    url="https://github.com/Levanterman/cfx3/",
    long_description=read("README.md"),
    long_description_content_type="text/markdown",
    author="Levanterman",
    packages=find_packages(exclude=["tests", ".github"]),
    install_requires=read_requirements("requirements.txt"),
    entry_points={
        "console_scripts": ["cfx3 = cfx3.__main__:main"]
    },
    extras_require={"test": read_requirements("requirements-test.txt")},
)
