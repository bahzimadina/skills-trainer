import pytest
from src.skills.training_generator.generator import TrainingGenerator
from src.skills.training_generator.models import TrainingRequest, TrainingPart

def test_parse_markdown_to_part():
    generator = TrainingGenerator()
    request = TrainingRequest(topic="Test", part_number=1, total_parts=1)
    
    markdown_text = """
# Slide 1: Test Slide
**Visuals:** A nice picture
**Content:**
* Point 1
* Point 2
**Speaker Notes:** "These are notes that are very very very very long enough to pass."
---
# Slide 2: Another Slide
**Visuals:** Another picture
**Content:**
* Point A
* Point B
**Speaker Notes:** "More notes that are also very very very very long enough to pass."
---
"""
    
    part = generator.parse_markdown_to_part(markdown_text, request)
    
    assert isinstance(part, TrainingPart)
    assert part.part_id == 1
    assert part.file_name == "slide_part_1.md"
    assert len(part.slides) == 2
    
    assert part.slides[0].number == 1
    assert part.slides[0].title == "Test Slide"
    assert part.slides[0].visuals == "A nice picture"
    assert part.slides[0].content == ["Point 1", "Point 2"]
    assert part.slides[0].speaker_notes == "These are notes that are very very very very long enough to pass."

def test_generate_prompt_structure():
    generator = TrainingGenerator()
    request = TrainingRequest(topic="Test Topic", part_number=2, total_parts=5)
    
    prompt = generator.generate_prompt(request, num_slides=3, previous_summary="Previous info")
    
    assert "part 2 of 5" in prompt
    assert 'topic: "Test Topic"' in prompt
    assert "Context from previous parts:" in prompt
    assert "Previous info" in prompt
