# Installation instructions for llama-cpp-python

To install llama-cpp-python, follow these steps:

1. Update the package list:
   ```bash
   sudo apt update
   ```

2. Install required dependencies:
   ```bash
   sudo apt install build-essential cmake python3-dev -y
   ```

3. Upgrade pip, setuptools, and wheel:
   ```bash
   python -m pip install --upgrade pip setuptools wheel
   ```

4. Install llama-cpp-python:
   ```bash
   pip install llama-cpp-python --no-cache-dir
   ```