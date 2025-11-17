# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a FastAPI-based PDF text extraction microservice. The entire application is contained in a single file (`main.py`) and is designed for containerized deployment. It extracts text content and metadata from uploaded PDF files.

## Architecture

**Single-file application structure:**
- `main.py` - Complete FastAPI application with all endpoints and logic
- Two endpoints:
  - `POST /extract-pdf/` - Accepts PDF file upload, returns text content and metadata
  - `GET /` - Health check endpoint
- Response model: `PDFResponse` (Pydantic) with filename, num_pages, text_content, metadata, extracted_at

**Key architectural decisions:**
- Uses `uv` package manager (not pip) for faster dependency installation
- PyPDF2 for PDF text extraction (handles page-by-page extraction)
- Docker-first deployment with multi-stage build
- Port mapping: External 9000 → Internal 8000
- Volume mounting in docker-compose.yml enables hot-reload during development

## Development Commands

### Local Development (without Docker)
```bash
# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate  # Linux/Mac

# Install dependencies
uv pip install -r pyproject.toml

# Run with auto-reload
uvicorn main:app --reload --port 9000

# Run in production mode
uvicorn main:app --host 0.0.0.0 --port 9000
```

### Docker Development
```bash
# Build and start container
docker-compose up --build -d

# View logs (follow mode)
docker-compose logs -f pdf-api

# Restart after code changes (if volumes not mounted)
docker-compose restart pdf-api

# Stop and remove containers
docker-compose down
```

### Testing the API
```bash
# Health check
curl http://localhost:9000/

# Extract PDF text
curl -X POST "http://localhost:9000/extract-pdf/" \
  -F "file=@/path/to/document.pdf"

# Pretty print response
curl -X POST "http://localhost:9000/extract-pdf/" \
  -F "file=@sample.pdf" | jq '.'
```

## Dependencies and Package Management

This project uses `uv` (not `pip`) for package management:
- Install dependencies: `uv pip install -r pyproject.toml`
- Add new dependency: Edit `pyproject.toml` dependencies array, then reinstall
- Dev dependencies: Listed in `[project.optional-dependencies]` section

**Core dependencies:**
- FastAPI (web framework)
- Uvicorn (ASGI server)
- PyPDF2 (PDF processing)
- Pydantic (data validation)
- python-multipart (file upload handling)

## API Documentation

FastAPI auto-generates interactive documentation:
- Swagger UI: http://localhost:9000/docs
- ReDoc: http://localhost:9000/redoc

## Important Implementation Notes

**PDF Processing (main.py:36-83):**
- Files are loaded into memory using `io.BytesIO` (no disk writes)
- Metadata extraction uses PyPDF2's metadata dictionary with `/Author`, `/Creator`, etc. keys
- Text extraction is page-by-page with `--- Page N ---` separators
- File validation checks `.pdf` extension only (main.py:30)

**Docker Configuration:**
- Base image: `python:3.11-slim`
- Health checks run every 30s via HTTP GET to `/`
- Volume mounting in docker-compose.yml allows live code updates during development
- Production deployment should comment out volume mount (docker-compose.yml:14-15)

**Port Configuration:**
- Application listens on port 8000 internally
- Docker Compose maps to port 9000 externally
- Change external port in docker-compose.yml `ports` section if needed

## Testing

No test suite currently exists, but dev dependencies include pytest and httpx. To add tests:
1. Create `test_main.py`
2. Use `httpx.AsyncClient` for testing FastAPI endpoints
3. Install dev dependencies: `uv pip install -e ".[dev]"`
4. Run tests: `pytest`
