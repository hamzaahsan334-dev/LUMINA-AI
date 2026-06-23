"""
Lumina AI - MCP Server
Model Context Protocol integration for IDE/embedded AI tutoring.
"""
import asyncio
import json
import logging
from mcp.server.fastmcp import FastMCP
from src.config import get_settings, ensure_directories
from src.database import get_db_manager
from src.services import TutorService
from src.utils.logger import setup_logging

# Initialize logging
setup_logging()
logger = logging.getLogger(__name__)

# Initialize MCP server
mcp = FastMCP("Lumina_AI_Tutor")


@mcp.tool()
async def invoke_tutor(
    task: str,
    student_id: str,
    student_name: str,
    grade_level: str,
    age: int,
    learning_style: str = "reading",
    language: str = "English"
) -> str:
    """
    Submit an educational task to the Lumina AI Tutor.
    
    The orchestrator classifies the request and routes it to the appropriate
    specialized agent (Lesson Personalizer, Quiz Generator, Progress Tracker,
    Doubt Resolver, or Parent Reporter).
    
    Args:
        task: Educational request (e.g., "teach me fractions", "generate a quiz about photosynthesis")
        student_id: Unique student identifier
        student_name: Student's first name
        grade_level: Grade level (e.g., "Grade 7")
        age: Student's age
        learning_style: Preferred learning style (visual, auditory, reading, kinesthetic)
        language: Language for instruction (default: English)
    
    Returns:
        JSON string with agent response
    """
    try:
        # Validate age
        if age <= 0 or age >= 150:
            return json.dumps({
                "status": "error",
                "message": "Invalid age. Must be between 0 and 150."
            }, indent=2)
        
        # Get database manager and retrieve existing mastery levels
        db = get_db_manager()
        mastery_levels = db.get_student_mastery(student_id)
        
        # Build student profile
        student_profile = {
            "student_id": student_id,
            "name": student_name,
            "grade_level": grade_level,
            "age": age,
            "learning_style": learning_style,
            "language": language,
            "mastery_levels": mastery_levels
        }
        
        # Execute task through tutor service
        tutor_service = TutorService()
        result = await tutor_service.process_task(
            task=task,
            student_profile=student_profile
        )
        
        logger.info(f"MCP task completed: {student_id}, agent={result['agent_invoked']}")
        return json.dumps(result, indent=2)
        
    except Exception as e:
        logger.error(f"MCP task failed: {e}", exc_info=True)
        return json.dumps({
            "status": "error",
            "message": str(e)
        }, indent=2)


def main():
    """Main entry point for MCP server."""
    ensure_directories()
    logger.info("Starting Lumina AI MCP Server...")
    mcp.run(transport='stdio')


if __name__ == "__main__":
    main()
