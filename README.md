# PDF Text Extraction API

A FastAPI-based service for extracting text content and metadata from PDF files.

## Features

- 📄 Extract text from PDF files via HTTP API
- 📊 Retrieve PDF metadata (author, title, creation date, etc.)
- 🚀 Fast and efficient using `uv` package manager
- 🐳 Docker containerized for easy deployment
- 📝 Auto-generated API documentation (Swagger UI)
- ✅ Health check endpoint

## Prerequisites

- Docker and Docker Compose
- OR Python 3.11+ with `uv` for local development

## Quick Start with Docker

### 1. Clone or create the project structure

```
pdf-extraction-api/
├── main.py
├── pyproject.toml
├── Dockerfile
├── docker-compose.yml
├── README.md
└── .gitignore
```

### 2. Build and run the service

```bash
# Build and start the container
docker-compose up --build -d

# View logs
docker-compose logs -f pdf-api

# Stop the service
docker-compose down
```

### 3. Access the API

- **API Base URL:** http://localhost:9000
- **Interactive Documentation:** http://localhost:9000/docs
- **Alternative Docs (ReDoc):** http://localhost:9000/redoc

## API Usage

### Extract PDF Text

**Endpoint:** `POST /extract-pdf/`

**Request:**
```bash
curl -X POST "http://localhost:9000/extract-pdf/" \
  -F "file=@/path/to/your/document.pdf"
```

**Response:**
```json
{
  "filename": "document.pdf",
  "num_pages": 5,
  "text_content": "--- Page 1 ---\nExtracted text content...",
  "metadata": {
    "author": "John Doe",
    "creator": "Microsoft Word",
    "producer": "Adobe PDF Library",
    "subject": "Sample Document",
    "title": "My Document",
    "creation_date": "D:20231015120000"
  },
  "extracted_at": "2025-11-05T10:30:00.123456"
}
```

### Health Check

**Endpoint:** `GET /`

```bash
curl http://localhost:9000/
```

**Response:**
```json
{
  "status": "active",
  "service": "PDF Text Extraction API"
}
```

## Local Development

### Setup with uv

```bash
# Install uv (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate  # Linux/Mac
# or
.venv\Scripts\activate     # Windows

# Install dependencies
uv pip install fastapi uvicorn[standard] PyPDF2 python-multipart pydantic requests
```

### Run locally

```bash
# Make sure virtual environment is activated
source .venv/bin/activate  # Linux/Mac

# Development mode with auto-reload
uvicorn main:app --reload --port 9000

# Production mode
uvicorn main:app --host 0.0.0.0 --port 9000
```

## Configuration

### Changing the Port

Edit `docker-compose.yml` and modify the port mapping:

```yaml
ports:
  - "YOUR_PORT:8000"  # Change YOUR_PORT to desired port
```

### Environment Variables

You can add environment variables in `docker-compose.yml`:

```yaml
environment:
  - ENVIRONMENT=production
  - MAX_FILE_SIZE=10485760  # 10MB in bytes
```

## Docker Commands

```bash
# Build the image
docker-compose build

# Start services
docker-compose up -d

# View logs
docker-compose logs -f pdf-api

# Restart service
docker-compose restart pdf-api

# Stop and remove containers
docker-compose down

# Stop and remove containers with volumes
docker-compose down -v
```

## Testing

### Using curl

```bash
# Test with a PDF file
curl -X POST "http://localhost:9000/extract-pdf/" \
  -F "file=@sample.pdf" \
  -o response.json

# View the response
cat response.json | jq '.'
```

### Using Python requests

```python
import requests

url = "http://localhost:9000/extract-pdf/"
files = {"file": open("sample.pdf", "rb")}
response = requests.post(url, files=files)

print(response.json())
```

### Using Postman

1. Create a new POST request to `http://localhost:9000/extract-pdf/`
2. In the Body tab, select `form-data`
3. Add a key named `file` with type `File`
4. Select your PDF file
5. Send the request

## Project Structure

```
.
├── main.py              # FastAPI application
├── pyproject.toml       # Python dependencies (managed by uv)
├── Dockerfile          # Docker image definition
├── docker-compose.yml  # Docker Compose configuration
├── README.md           # This file
└── .gitignore          # Git ignore rules
```

## Troubleshooting

### Port already in use

If port 9000 is already in use, modify the port in `docker-compose.yml`:

```yaml
ports:
  - "9001:8000"  # Use a different port
```

### Container fails to start

Check the logs:
```bash
docker-compose logs pdf-api
```

### PDF extraction fails

- Ensure the uploaded file is a valid PDF
- Check file size limits (default Docker limit is usually 100MB)
- Some PDFs with complex formatting or scanned images may have limited text extraction

## Dependencies

- **FastAPI** - Modern web framework for building APIs
- **Uvicorn** - ASGI server for running FastAPI
- **PyPDF2** - PDF processing library
- **Pydantic** - Data validation
- **uv** - Fast Python package installer

## License

MIT License - feel free to use this project for any purpose.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions, please open an issue on the project repository.