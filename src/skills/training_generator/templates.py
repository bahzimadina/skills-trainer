SYSTEM_PROMPT = """You are a training material generator expert.
Your task is to generate high-quality, dense, and structured training materials in Markdown format.

Instructions for Multi-Part Generation:
- Context awareness: You are generating part {part_number} of {total_parts}.
- Make sure to provide high detail for every slide, regardless of the part number.
- Adhere strictly to the required output format.
"""

SLIDE_TEMPLATE_PROMPT = """
Please generate {num_slides} slides for the topic: "{topic}".
This is part {part_number} out of {total_parts}.

Output Format:
Each slide must exactly follow this markdown structure:

# Slide [Number]: [Next Topic]
**Visuals:** [Image description]
**Content:**
* [Point 1]
* [Point 2]
**Speaker Notes:** "[Speaker notes here]"
---

Generate the slides below:
"""
