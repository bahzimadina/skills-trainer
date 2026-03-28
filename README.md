# Training Material Generator Skill

This AI Agent skill generates high-quality, dense training materials in Markdown format. It supports multi-part generation with context awareness to handle large training topics consistently.

## Features
- **Multi-Part Generation**: Segments large topics into manageable files (`slide_part_{N}.md`).
- **Context Awareness**: Maintains continuity between parts.
- **High Content Density**: Built-in validation ensures detailed slides and speaker notes.
- **Strict Formatting**: Produces predictable Markdown structure for easy conversion to slides.

## Installation

```bash
# Clone the repository
git clone <repo-url>
cd create-skills

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -e ".[dev]"
```

## Usage

Use the CLI tool to generate training parts:

```bash
python -m src.skills.training_generator.cli --topic "Advanced Python Patterns" --part 1 --total 2
```

## Project Structure
- `src/skills/training_generator/`: Core logic, models, and templates.
- `specs/001-training-material-generator/`: Design documents and specifications.
- `tests/`: Unit and integration tests.

## Development Principles
This project follows the **Skills AI Agent Constitution**, prioritizing:
1. Code Excellence & Modularity
2. Rigorous Testing (TDD)
3. Seamless UX Consistency
4. High-Performance & Scalability
5. Security & Safety First
