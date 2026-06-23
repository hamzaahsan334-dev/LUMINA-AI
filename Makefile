.PHONY: help install run test lint format clean docker-build docker-run

# Default target
help:
	@echo "Lumina AI - Available Commands:"
	@echo ""
	@echo "  Development:"
	@echo "    install     Install dependencies"
	@echo "    run         Start development server"
	@echo "    test        Run test suite"
	@echo "    lint        Run code linter (ruff)"
	@echo "    format      Format code with black"
	@echo ""
	@echo "  Docker:"
	@echo "    docker-build    Build Docker image"
	@echo "    docker-run      Start with Docker Compose"
	@echo "    docker-stop     Stop Docker containers"
	@echo ""
	@echo "  Maintenance:"
	@echo "    clean       Remove temporary files"

# Install dependencies
install:
	pip install -r requirements.txt

# Run development server
run:
	uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000

# Run tests
test:
	pytest tests/ -v --tb=short --cov=src --cov-report=term-missing

# Run linter
lint:
	ruff check src/ tests/

# Format code
format:
	black src/ tests/

# Clean temporary files
clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache/
	rm -rf htmlcov/
	rm -rf .coverage
	rm -rf build/
	rm -rf dist/

# Docker operations
docker-build:
	docker build -t lumina-ai:latest .

docker-run:
	docker-compose up -d

docker-stop:
	docker-compose down
