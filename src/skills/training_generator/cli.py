import argparse
import sys
import logging
from src.skills.training_generator.generator import TrainingGenerator
from src.skills.training_generator.models import TrainingRequest

def main():
    parser = argparse.ArgumentParser(description="Training Material Generator Skill")
    parser.add_argument("--topic", type=str, required=True, help="Topic of the training")
    parser.add_argument("--part", type=int, required=True, help="Current part number")
    parser.add_argument("--total", type=int, required=True, help="Total number of parts")
    parser.add_argument("--output-dir", type=str, default="./output", help="Directory to save generated files")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose logging")

    args = parser.parse_args()

    log_level = logging.INFO
    if args.verbose:
        log_level = logging.DEBUG
    
    logging.basicConfig(level=log_level, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    logger = logging.getLogger(__name__)

    try:
        generator = TrainingGenerator(output_dir=args.output_dir)
        request = TrainingRequest(
            topic=args.topic,
            part_number=args.part,
            total_parts=args.total
        )
        
        logger.info(f"Starting generation for topic: {args.topic}, Part: {args.part}/{args.total}")
        file_path = generator.generate(request)
        print(f"Successfully generated training material: {file_path}")
        
    except Exception as e:
        logger.error(f"Error during generation: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
