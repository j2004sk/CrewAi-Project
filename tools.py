## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai.tools import tool
from crewai_tools import SerperDevTool
from pypdf import PdfReader

## Creating search tool
search_tool = SerperDevTool()

## Creating custom PDF reader tool
@tool("Read Financial Document")
def read_data_tool(file_path: str = "data/sample.pdf") -> str:
    """Read and extract text content from a financial PDF document.

    Args:
        file_path: Path to the PDF file to read. Defaults to 'data/sample.pdf'.

    Returns:
        The full extracted text content from the financial PDF document.
    """
    if not os.path.exists(file_path):
        return f"Error: File not found at '{file_path}'. Please provide a valid file path."

    try:
        reader = PdfReader(file_path)
        full_report = ""
        for page in reader.pages:
            content = page.extract_text() or ""

            # Remove extra whitespace and format properly
            while "\n\n" in content:
                content = content.replace("\n\n", "\n")

            full_report += content + "\n"

        if not full_report.strip():
            return "Warning: The PDF file appears to be empty or could not be read."

        return full_report

    except Exception as e:
        return f"Error reading PDF file: {str(e)}"