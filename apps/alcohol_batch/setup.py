# -*- coding: utf-8 -*-
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
	long_description = f.read()

setup(
	name="alcohol_batch",
	version="0.0.1",
	description="Mobile-first ERPNext solution for alcohol batch production",
	author="devancormick",
	author_email="devancormick@users.noreply.github.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=[],
)
