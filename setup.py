from setuptools import setup

setup(
    name="macronsay",
    version="0.1",
    py_modules=["main", "generate_speech", "generate_dict"],
    install_requires=[
        "pandas"
    ],
    entry_points={
        "console_scripts": [
            "macronsay = main:main"
        ]
    },
)