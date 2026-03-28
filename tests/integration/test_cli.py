import subprocess
import os
import pytest

def test_cli_help():
    result = subprocess.run(
        ["python3", "-m", "src.skills.training_generator.cli", "--help"],
        capture_output=True,
        text=True
    )
    assert result.returncode == 0
    assert "Training Material Generator Skill" in result.stdout

def test_cli_execution(tmp_path):
    output_dir = tmp_path / "output"
    result = subprocess.run(
        [
            "python3", "-m", "src.skills.training_generator.cli",
            "--topic", "CLI Test",
            "--part", "1",
            "--total", "1",
            "--output-dir", str(output_dir)
        ],
        capture_output=True,
        text=True
    )
    assert result.returncode == 0
    assert "Successfully generated" in result.stdout
    assert os.path.exists(output_dir / "slide_part_1.md")
