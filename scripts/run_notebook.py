"""Execute a Jupyter notebook and save its outputs."""

import argparse
from pathlib import Path

import nbformat
from nbclient import NotebookClient


ROOT = Path(__file__).resolve().parents[1]


def run_notebook(notebook_path, kernel_name="stat159-final"):
    """Execute a notebook from the project root and save its outputs."""
    path = Path(notebook_path).resolve()

    print(f"Executing {path.name}...", flush=True)

    notebook = nbformat.read(path, as_version=4)

    client = NotebookClient(
        notebook,
        timeout=600,
        kernel_name=kernel_name,
        resources={
            "metadata": {
                "path": str(ROOT)
            }
        }
    )

    client.execute()

    nbformat.write(notebook, path)

    print(f"Successfully executed {path.name}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Execute a Jupyter notebook."
    )

    parser.add_argument(
        "notebook",
        help="Path to the notebook"
    )

    parser.add_argument(
        "--kernel",
        default="stat159-final",
        help="Jupyter kernel used to execute the notebook"
    )

    args = parser.parse_args()

    run_notebook(args.notebook, args.kernel)