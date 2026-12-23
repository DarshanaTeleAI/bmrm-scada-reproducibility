"""Validate notebook syntax, embedded workers and release hygiene without running experiments."""
import ast
import json
from pathlib import Path
from IPython.core.interactiveshell import InteractiveShell

root = Path(__file__).resolve().parents[1]
transformer = InteractiveShell.instance().input_transformer_manager
notebooks = sorted(root.glob("workflows/*.ipynb")) + sorted(root.glob("reference/*.ipynb"))
embedded_count = 0
for path in notebooks:
    notebook = json.loads(path.read_text())
    assert notebook["nbformat"] == 4 and isinstance(notebook["cells"], list), path
    for index, cell in enumerate(notebook["cells"]):
        assert cell["cell_type"] in {"markdown", "code", "raw"}, (path, index)
        if cell["cell_type"] != "code":
            continue
        assert not cell["outputs"] and cell["execution_count"] is None, (path, index, "saved output")
        tree = ast.parse(transformer.transform_cell("".join(cell["source"])), filename=f"{path.name}:cell{index}")
        for node in tree.body:
            if not isinstance(node, ast.Assign):
                continue
            names = [target.id for target in node.targets if isinstance(target, ast.Name)]
            if "EMBEDDED_SOURCES" in names:
                for name, source in ast.literal_eval(node.value).items():
                    if name.endswith(".py"):
                        ast.parse(source, filename=name)
                        embedded_count += 1
            if "WORKER_SOURCE" in names:
                ast.parse(ast.literal_eval(node.value), filename="resource_worker.py")
                embedded_count += 1
    assert "D:\\F\\" not in path.read_text(), path
for path in root.rglob("*"):
    if path.is_file() and path.suffix.lower() in {".csv", ".xlsx", ".parquet", ".npy", ".npz", ".pkl", ".joblib", ".pt", ".pth"}:
        raise AssertionError(f"Data or model file in release: {path}")
for path in root.glob("scripts/*.py"):
    ast.parse(path.read_text(), filename=str(path))
print(json.dumps({"notebooks": len(notebooks), "embedded_python_sources": embedded_count, "status": "static checks passed; experiments not executed"}, indent=2))
