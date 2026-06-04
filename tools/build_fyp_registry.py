from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path


def chapter_key(project_dir: Path) -> tuple[int, str]:
    match = re.search(r"fyp-ch(\d+)", project_dir.name)
    if match:
        return int(match.group(1)), project_dir.name
    return 999, project_dir.name


def runner_is_python_only(run_backend_path: Path) -> bool:
    if not run_backend_path.exists():
        return False
    text = run_backend_path.read_text(encoding="utf-8")
    lowered = text.lower()
    return "rscript" not in lowered and ".r" not in lowered and ".py" in lowered


def collect_project(project_dir: Path) -> dict[str, object]:
    run_backend = project_dir / "run" / "run_backend.ps1"
    run_frontend = project_dir / "run" / "run_frontend.ps1"
    frontend_index = project_dir / "frontend" / "index.html"
    output_path = project_dir / "outputs" / "backend" / "dashboard.json"
    raw_dir = project_dir / "data" / "raw"
    datasets = []
    if raw_dir.exists():
        datasets = sorted(
            item.name
            for item in raw_dir.iterdir()
            if item.is_file() and item.name.lower() != "readme.md"
        )

    payload = {}
    if output_path.exists():
        payload = json.loads(output_path.read_text(encoding="utf-8"))

    chapter_match = re.search(r"fyp-ch(\d+)", project_dir.name)
    chapter_number = int(chapter_match.group(1)) if chapter_match else None
    title = payload.get("project", {}).get("title") or project_dir.name
    python_only = runner_is_python_only(run_backend)

    return {
        "chapter": chapter_number,
        "chapter_label": f"Chapter {chapter_number:02d}" if chapter_number is not None else project_dir.name,
        "folder": project_dir.name,
        "title": title,
        "launch_path": f"{project_dir.name}/frontend/index.html",
        "readme_path": f"{project_dir.name}/README.md",
        "output_path": f"{project_dir.name}/outputs/backend/dashboard.json",
        "python_only": python_only,
        "run_backend_ready": run_backend.exists(),
        "run_frontend_ready": run_frontend.exists(),
        "frontend_ready": frontend_index.exists(),
        "live_output_ready": output_path.exists(),
        "local_data_ready": bool(datasets),
        "dataset_count": len(datasets),
        "datasets": datasets,
        "generated_at": payload.get("project", {}).get("generated_at"),
        "independent": run_backend.exists() and run_frontend.exists() and frontend_index.exists() and output_path.exists() and bool(datasets) and python_only,
    }


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    projects = [collect_project(project_dir) for project_dir in sorted(root.glob("fyp-ch*"), key=chapter_key)]
    summary = {
        "total_projects": len(projects),
        "python_only_projects": sum(1 for project in projects if project["python_only"]),
        "local_data_ready_projects": sum(1 for project in projects if project["local_data_ready"]),
        "live_output_projects": sum(1 for project in projects if project["live_output_ready"]),
        "independent_projects": sum(1 for project in projects if project["independent"]),
    }
    registry = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "summary": summary,
        "projects": projects,
    }
    (root / "fyp-registry.json").write_text(json.dumps(registry, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
