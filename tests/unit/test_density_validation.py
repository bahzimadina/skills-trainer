import pytest
from src.skills.training_generator.models import Slide, TrainingPart
from pydantic import ValidationError

def test_density_validation_pass():
    slide = Slide(
        number=1,
        title="Test",
        visuals="Image",
        content=["Point 1 with some detail", "Point 2 with more detail", "Point 3 is here"],
        speaker_notes="These are comprehensive notes that have more than ten words in total so it passes."
    )
    assert slide.number == 1

def test_density_validation_fail_low_points():
    with pytest.raises(ValueError, match="Slide must have at least 2 content points"):
        Slide(
            number=1,
            title="Test",
            visuals="Image",
            content=["Only one point"],
            speaker_notes="Notes"
        )

def test_density_validation_fail_short_notes():
    with pytest.raises(ValueError, match="Speaker notes must be at least 10 words"):
        Slide(
            number=1,
            title="Test",
            visuals="Image",
            content=["Point 1", "Point 2", "Point 3"],
            speaker_notes="Too short"
        )
