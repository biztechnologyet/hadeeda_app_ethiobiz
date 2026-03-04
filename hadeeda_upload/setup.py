from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

# get version
version = '0.0.1'

setup(
	name="hadeeda_app",
	version=version,
	description="Hadeeda AI Assistant & Chat Widget",
	author="EthioBiz",
	author_email="admin@ethiobiz.et",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
