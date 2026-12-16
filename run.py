"""Запускает все ячейки из чистого ядра Python в папке проекта."""
import os
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient

if __name__ == "__main__":
    start = time.monotonic()
    os.chdir(Path(__file__).resolve().parent)
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"
    notebook = nbformat.read("project.ipynb", as_version=4)
    client = NotebookClient(notebook, timeout=300, kernel_name="python3")
    # Ядро должно использовать библиотеки того же окружения, что и run.py.
    client.create_kernel_manager()
    client.km.kernel_spec.argv[0] = sys.executable
    client.execute()
    nbformat.write(notebook, "project.executed.ipynb")
    print("Готовы submission.csv и project.executed.ipynb")
    print(f"Время запуска {time.monotonic() - start:.1f} с")
