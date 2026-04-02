from setuptools import setup, find_packages
 
setup(
    name='pycn',
    version='1.3',
    packages=find_packages(),
    author='Unwilling to disclose',
    author_email='q1111911111q@outlook.com', 
    description='为中文初学者设计，可以使用中文进行编程。',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    license='MIT',
    classifiers=[
        'Programming Language :: Python :: 3',
        'Operating System :: OS Independent',
        'License :: OSI Approved :: MIT License',
    ],
    python_requires='>=3.6',
    include_package_data=True,
    keywords='pycn',
)