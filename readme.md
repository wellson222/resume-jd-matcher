# Resume-Job Description Matcher

A Python tool that uses semantic similarity to match resumes against job descriptions. It leverages sentence transformers and NLP techniques to calculate how well a resume aligns with a specific job posting.

## Features

- **PDF Processing**: Extracts text from PDF resumes and job descriptions
- **Smart Text Extraction**: Intelligently extracts relevant sections (skills, experience, requirements) from documents
- **Semantic Matching**: Uses transformer-based embeddings to understand content context beyond keyword matching
- **Dual Scoring**: Compares both key sections and full text for comprehensive matching
- **Stop Word Filtering**: Removes common English words to focus on meaningful content
- **Results Table**: Displays similarity scores in a clear, formatted output

## Usage

1. Place your files in the project directory:
   - `resume.pdf` - Your resume file
   - `job_description.pdf` - The job posting file

2. Run the matcher:
```bash
python main.py
```

3. View the results:
   - The script will output a comparison table showing:
     - **Key Sections Only**: Similarity score based on extracted relevant content
     - **Full Text**: Similarity score based on complete document content
     - Score ranges from 0.0 (no match) to 1.0 (perfect match)

## Output Explanation

The tool provides two matching approaches:

- **Key Sections Only**: Focuses on relevant keywords (skills, experience, technologies) extracted from both documents
- **Full Text**: Considers the entire content of both documents for a broader perspective

Both scores help identify how well your resume matches the job requirements.

## How It Works

1. **Text Extraction**: PDFs are converted to raw text
2. **Preprocessing**: Text is cleaned, lowercased, and numbers are removed
3. **Relevant Section Extraction**: The tool identifies key phrases and sections relevant to the document type
4. **Embedding Generation**: Sentence transformers convert text to numerical embeddings
5. **Similarity Calculation**: Cosine similarity is computed between resume and job description embeddings

## Requirements

- **pypdf**: PDF reading and text extraction
- **sentence-transformers**: Semantic similarity modeling (uses `all-MiniLM-L6-v2` model)
- **nltk**: Natural language processing and stopword filtering
- **pandas**: Data formatting and output display

## License

MIT License - feel free to use this project for personal or commercial purposes.

## Future Enhancements

- Support for multiple file formats (DOCX, TXT)
- Customizable keyword patterns for different industries
- Detailed matching report with highlighted matches
- Batch processing for multiple resume-job pairs
- Web interface for easier use
