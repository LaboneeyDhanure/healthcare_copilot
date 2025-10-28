import os
import re
import logging
from pathlib import Path
from typing import Dict, List
import fitz  # PyMuPDF
from docx import Document

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def parse_document(file_path: str, output_dir: str = "outputs/clean_text") -> Dict[str, str]:
    """Main function to parse any document type (PDF or Word)."""
    try:
        logger.info(f"Processing: {file_path}")

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        file_ext = Path(file_path).suffix.lower()

        if file_ext == '.pdf':
            raw_text = parse_pdf(file_path)
        elif file_ext in ['.docx', '.doc']:
            raw_text = parse_word(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_ext}")

        cleaned_text = clean_text(raw_text)
        output_path = save_clean_text(cleaned_text, file_path, output_dir)

        logger.info(f"✓ Successfully processed: {file_path}")

        return {
            'status': 'success',
            'text': cleaned_text,
            'output_path': output_path,
            'char_count': len(cleaned_text),
            'word_count': len(cleaned_text.split()),
            'file_name': Path(file_path).name
        }

    except Exception as e:
        logger.error(f"✗ Failed to process {file_path}: {str(e)}")
        return {
            'status': 'error',
            'text': '',
            'output_path': '',
            'error': str(e),
            'file_name': Path(file_path).name
        }


def parse_pdf(pdf_path: str) -> str:
    """Extract text from PDF (digital only)."""
    try:
        logger.info("Extracting text from PDF (digital only)...")
        pdf_document = fitz.open(pdf_path)
        text = ""

        for page_num in range(len(pdf_document)):
            page = pdf_document[page_num]
            text += page.get_text()

        pdf_document.close()
        return text

    except Exception as e:
        logger.error(f"Error parsing PDF: {str(e)}")
        raise


def parse_word(docx_path: str) -> str:
    """Extract text from Word document (.docx)."""
    try:
        doc = Document(docx_path)
        text = ""

        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"

        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    text += cell.text + " "
                text += "\n"

        return text

    except Exception as e:
        logger.error(f"Error parsing Word document: {str(e)}")
        raise


def clean_text(raw_text: str) -> str:
    """Clean and normalize extracted text."""
    if not raw_text:
        return ""

    text = raw_text.replace('\x00', '').replace('\ufffd', '')
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\n\s*\n', '\n\n', text)
    text = re.sub(r'\n\s*\d+\s*\n', '\n', text)
    text = re.sub(r'Page \d+ of \d+', '', text, flags=re.IGNORECASE)
    return text.strip()


def save_clean_text(text: str, original_path: str, output_dir: str) -> str:
    """Save cleaned text to a file."""
    os.makedirs(output_dir, exist_ok=True)
    original_name = Path(original_path).stem
    output_filename = f"{original_name}_cleaned.txt"
    output_path = os.path.join(output_dir, output_filename)

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(text)

    logger.info(f"Saved cleaned text to: {output_path}")
    return output_path


def get_all_documents(directory: str) -> List[str]:
    """Get all PDF and Word documents from a directory."""
    supported_extensions = ['.pdf', '.docx', '.doc']
    documents = []
    
    if not os.path.exists(directory):
        logger.warning(f"Directory not found: {directory}")
        return documents
    
    for file in os.listdir(directory):
        file_path = os.path.join(directory, file)
        if os.path.isfile(file_path):
            file_ext = Path(file_path).suffix.lower()
            if file_ext in supported_extensions:
                documents.append(file_path)
    
    return documents


def parse_all_documents(input_dir: str = "test_documents", 
                       output_dir: str = "outputs/clean_text") -> Dict[str, List]:
    """Parse all documents in a directory."""
    logger.info(f"Scanning directory: {input_dir}")
    
    documents = get_all_documents(input_dir)
    
    if not documents:
        logger.warning(f"No documents found in {input_dir}")
        return {
            'total': 0,
            'successful': 0,
            'failed': 0,
            'results': []
        }
    
    logger.info(f"Found {len(documents)} document(s) to process")
    
    results = []
    successful = 0
    failed = 0
    
    for doc_path in documents:
        result = parse_document(doc_path, output_dir)
        results.append(result)
        
        if result['status'] == 'success':
            successful += 1
        else:
            failed += 1
    
    summary = {
        'total': len(documents),
        'successful': successful,
        'failed': failed,
        'results': results
    }
    
    return summary


if __name__ == "__main__":
    print("=" * 70)
    print("HEALTHCARE COPILOT - DOCUMENT PARSER")
    print("=" * 70)
    print()

    # Define directories
    test_dir = "test_documents"
    output_dir = "outputs/clean_text"

    # Parse all documents
    summary = parse_all_documents(test_dir, output_dir)

    # Print summary
    print()
    print("=" * 70)
    print("PROCESSING SUMMARY")
    print("=" * 70)
    print(f"Total documents found: {summary['total']}")
    print(f"Successfully processed: {summary['successful']}")
    print(f"Failed: {summary['failed']}")
    print()

    if summary['results']:
        print("DETAILED RESULTS:")
        print("-" * 70)
        for i, result in enumerate(summary['results'], 1):
            status_icon = "✓" if result['status'] == 'success' else "✗"
            print(f"\n{i}. {status_icon} {result['file_name']}")
            print(f"   Status: {result['status']}")
            
            if result['status'] == 'success':
                print(f"   Characters: {result.get('char_count', 0):,}")
                print(f"   Words: {result.get('word_count', 0):,}")
                print(f"   Output: {result.get('output_path', 'N/A')}")
            else:
                print(f"   Error: {result.get('error', 'Unknown error')}")
    else:
        print(f"\n⚠ No documents found in '{test_dir}' folder")
        print("Please add PDF or Word documents to process.")
    
    print()
    print("=" * 70)
