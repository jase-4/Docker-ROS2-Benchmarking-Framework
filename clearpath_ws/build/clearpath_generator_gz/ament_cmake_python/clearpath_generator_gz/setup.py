from setuptools import find_packages
from setuptools import setup

setup(
    name='clearpath_generator_gz',
    version='2.7.1',
    packages=find_packages(
        include=('clearpath_generator_gz', 'clearpath_generator_gz.*')),
)
