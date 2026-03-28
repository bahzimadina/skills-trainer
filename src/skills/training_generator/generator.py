import os
import re
import logging
from typing import List, Optional
from pydantic import ValidationError
from .models import TrainingRequest, Slide, TrainingPart
from .templates import SYSTEM_PROMPT, SLIDE_TEMPLATE_PROMPT

logger = logging.getLogger(__name__)

class TrainingGenerator:
    def __init__(self, output_dir: str = "./output", max_retries: int = 3):
        self.output_dir = output_dir
        self.max_retries = max_retries
        os.makedirs(self.output_dir, exist_ok=True)

    def generate_prompt(self, request: TrainingRequest, num_slides: int = 5, previous_summary: str = "") -> str:
        system = SYSTEM_PROMPT.format(
            part_number=request.part_number,
            total_parts=request.total_parts
        )
        
        user = SLIDE_TEMPLATE_PROMPT.format(
            num_slides=num_slides,
            topic=request.topic,
            part_number=request.part_number,
            total_parts=request.total_parts
        )
        
        if previous_summary:
            user += f"\n\nContext from previous parts:\n{previous_summary}\n"
            
        return f"{system}\n\n{user}"

    def mock_llm_call(self, prompt: str) -> str:
        # In a real implementation, this would call the LLM API.
        # Here we mock the response based on the strict markdown format.
        
        # Extract part_number and topic from prompt for mock
        part_number = 1
        topic = "Topic"
        
        match_part = re.search(r"part (\d+)", prompt)
        if match_part:
            part_number = int(match_part.group(1))
            
        match_topic = re.search(r'topic: "(.*?)"', prompt)
        if match_topic:
            topic = match_topic.group(1)
            
        slides_md = ""
        start_idx = (part_number - 1) * 5 + 1
        for i in range(start_idx, start_idx + 5):
            slides_md += f"# Slide {i}: Introduction to {topic} Part {part_number}\n"
            slides_md += f"**Visuals:** Image of a neural network connection.\n"
            slides_md += f"**Content:**\n"
            slides_md += f"* Point 1 for slide {i}\n"
            slides_md += f"* Point 2 for slide {i}\n"
            slides_md += f"**Speaker Notes:** \"Welcome everyone to slide {i}. We will discuss this important topic in great detail to ensure full understanding.\"\n"
            slides_md += f"---\n\n"
            
        return slides_md.strip()

    def parse_markdown_to_part(self, markdown_text: str, request: TrainingRequest) -> TrainingPart:
        # Simple parser to validate structure and convert to model
        slides = []
        slide_blocks = re.split(r'---', markdown_text)
        
        for block in slide_blocks:
            block = block.strip()
            if not block:
                continue
                
            title_match = re.search(r'^# Slide (\d+): (.*?)$', block, re.MULTILINE)
            visuals_match = re.search(r'\*\*Visuals:\*\* (.*?)$', block, re.MULTILINE)
            content_match = re.search(r'\*\*Content:\*\*\n(.*?)(?=\*\*Speaker Notes:\*\*)', block, re.DOTALL)
            notes_match = re.search(r'\*\*Speaker Notes:\*\* "(.*?)"$', block, re.MULTILINE)
            
            if title_match and visuals_match and content_match and notes_match:
                number = int(title_match.group(1))
                title = title_match.group(2).strip()
                visuals = visuals_match.group(1).strip()
                content_raw = content_match.group(1).strip()
                content = [line.strip().lstrip("* ") for line in content_raw.split("\n") if line.strip()]
                notes = notes_match.group(1).strip()
                
                try:
                    slide = Slide(
                        number=number,
                        title=title,
                        visuals=visuals,
                        content=content,
                        speaker_notes=notes
                    )
                    slides.append(slide)
                except ValidationError as e:
                    logger.warning(f"Slide validation failed: {e}")
                    raise e
                
        file_name = f"slide_part_{request.part_number}.md"
        return TrainingPart(
            part_id=request.part_number,
            file_name=file_name,
            slides=slides
        )

    def save_part(self, part: TrainingPart, raw_markdown: str) -> str:
        file_path = os.path.join(self.output_dir, part.file_name)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(raw_markdown)
        return file_path

    def generate(self, request: TrainingRequest, previous_summary: str = "") -> str:
        prompt = self.generate_prompt(request, num_slides=5, previous_summary=previous_summary)
        
        for attempt in range(self.max_retries):
            try:
                logger.info(f"Attempt {attempt + 1} to generate part {request.part_number}")
                markdown_response = self.mock_llm_call(prompt)
                
                # Validate parsing and density
                part = self.parse_markdown_to_part(markdown_response, request)
                
                if not part.slides:
                    raise ValueError("Failed to generate any valid slides.")
                    
                file_path = self.save_part(part, markdown_response)
                logger.info(f"Successfully generated and saved {file_path}")
                return file_path
            except (ValidationError, ValueError) as e:
                logger.warning(f"Generation attempt {attempt + 1} failed due to validation: {e}")
                if attempt == self.max_retries - 1:
                    raise RuntimeError(f"Generation failed after {self.max_retries} attempts: {str(e)}")

