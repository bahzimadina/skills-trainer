from typing import List, Optional
from pydantic import BaseModel, Field, field_validator

class TrainingRequest(BaseModel):
    topic: str = Field(..., description="Primary subject of the training")
    part_number: int = Field(..., description="Current segment index", ge=1)
    total_parts: int = Field(..., description="Total segmented output", ge=1)
    target_audience: Optional[str] = Field(None, description="Optional target audience")

class Slide(BaseModel):
    number: int = Field(..., description="Incremental slide index")
    title: str = Field(..., description="Title of the slide")
    visuals: str = Field(..., description="Description of visual elements")
    content: List[str] = Field(..., description="Bulleted training points")
    speaker_notes: str = Field(..., description="Speaker notes, usually enclosed in double quotes")

    @field_validator('content')
    @classmethod
    def check_content_points(cls, v):
        if len(v) < 2:
            raise ValueError("Slide must have at least 2 content points")
        return v

    @field_validator('speaker_notes')
    @classmethod
    def check_notes_length(cls, v):
        if len(v.split()) < 10:
            raise ValueError("Speaker notes must be at least 10 words")
        return v

class TrainingPart(BaseModel):
    part_id: int = Field(..., description="The part number")
    file_name: str = Field(..., description="The file name format: slide_part_{N}.md")
    slides: List[Slide] = Field(..., description="List of slides in this part")
