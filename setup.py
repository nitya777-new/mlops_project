from setuptools import find_packages, setup

setup(
    name='water-potability-ml',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    version='0.1.0',
    description='water potability prediction using ML',
    author='nitya',
    license='',
    python_requires='>=3.6',
    install_requires=[],
    zip_safe=False,
)
