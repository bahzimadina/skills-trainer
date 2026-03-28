import os
import pytest
from src.skills.training_generator.generator import TrainingGenerator
from src.skills.training_generator.models import TrainingRequest

def test_generator_flow(tmp_path):
    # Setup
    output_dir = str(tmp_path / "output")
    generator = TrainingGenerator(output_dir=output_dir)
    
    request = TrainingRequest(
        topic="Neural Networks",
        part_number=2,
        total_parts=3
    )
    
    # Execute
    file_path = generator.generate(request)
    
    # Assert
    assert os.path.exists(file_path)
    assert os.path.basename(file_path) == "slide_part_2.md"
    
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
        
    assert "# Slide 6" in content
    assert "# Slide 10" in content
    assert "**Visuals:**" in content
    assert "**Content:**" in content
    assert "**Speaker Notes:**" in content
    assert "---" in content
