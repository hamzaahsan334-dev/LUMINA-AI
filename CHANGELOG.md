# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- WebSocket streaming support for real-time responses
- Multi-language support framework (i18n)
- Advanced analytics dashboard endpoints

### Changed
- Improved RAG pipeline with true vector search (removed keyword fallback)
- Enhanced error handling across all endpoints
- Updated Docker configuration with multi-architecture support

### Fixed
- JSON parsing edge cases in agent responses
- Database connection pooling under high load
- Student profile validation for special characters

---

## [2.0.0] - 2026-04-13

### Major Release - Production-Grade Refactoring

#### Added
- **FastAPI Application Structure**
  - Application factory pattern (`create_app()`)
  - Lifespan management for startup/shutdown
  - Comprehensive API documentation (OpenAPI/Swagger)
  - Request/response validation with Pydantic v2

- **Multi-Agent Orchestration**
  - LangGraph-based stateful workflows
  - 5 specialized AI agents (Lesson Personalizer, Quiz Generator, Doubt Resolver, Progress Tracker, Parent Reporter)
  - Conditional routing based on task classification
  - Emotional intelligence detection protocol

- **Database Layer**
  - SQLAlchemy integration with connection pooling
  - Comprehensive schema design with foreign keys
  - Indexed queries for performance
  - Migration support with Alembic

- **RAG Pipeline**
  - ChromaDB vector database integration
  - Curriculum knowledge retrieval
  - Persistent vector storage

- **MCP Server Integration**
  - Model Context Protocol support
  - IDE integration capabilities
  - Claude Desktop compatibility

- **Testing Infrastructure**
  - pytest configuration with markers
  - Unit test suite
  - Integration test suite
  - Code coverage reporting

- **Docker Support**
  - Multi-stage builds for smaller images
  - Non-root user for security
  - Health check endpoints
  - Docker Compose orchestration

- **Developer Experience**
  - Makefile for common commands
  - Black code formatter
  - Ruff linter integration
  - Comprehensive .gitignore
  - Environment configuration with validation

#### Changed
- Migrated from flat structure to modular `src/` layout
- Upgraded from raw sqlite3 to SQLAlchemy ORM
- Improved error handling with structured logging
- Enhanced type safety throughout codebase
- Centralized configuration management with Pydantic Settings

#### Removed
- Duplicate legacy files from project root
- Hardcoded configuration values
- Print statements replaced with proper logging

#### Security
- Non-root Docker container user
- SQL injection protection via parameterized queries
- Input validation on all endpoints
- CORS configuration with explicit origins
- Environment variable management for secrets

---

## [1.0.0] - 2025-12-01

### Initial Release - Proof of Concept

#### Added
- Basic LangGraph agent workflow
- CrewAI integration for specialized agents
- Simple SQLite database for student tracking
- ChromaDB for curriculum knowledge
- FastAPI REST API with basic endpoints
- Educational prompts for 5 agent types
- Docker configuration
- Basic test suite

---

## Version History Summary

| Version | Release Date | Status |
|---------|--------------|--------|
| 2.0.0   | 2026-04-13   | ✅ Current Stable |
| 1.0.0   | 2025-12-01   | ⚠️ Legacy |

---

## Migration Guides

### From v1.0.0 to v2.0.0

**Breaking Changes:**
- Database schema updated with new columns and indexes
- API response format standardized with Pydantic models
- Configuration now requires `.env` file (no defaults for API keys)

**Migration Steps:**
1. Backup your `tutor.db` database
2. Update environment variables (see `.env.example`)
3. Run database migrations: `alembic upgrade head`
4. Test with new API endpoints

**Deprecated:**
- Direct imports from root-level `.py` files (removed)
- Raw database access (use `DatabaseManager` instead)

---

## Release Process

1. Update version in `src/__init__.py`
2. Update this CHANGELOG.md
3. Create git tag: `git tag -a v2.0.0 -m "Release v2.0.0"`
4. Push tag: `git push origin v2.0.0`
5. Create GitHub Release with notes

---

**Note**: This project follows semantic versioning. Major version bumps may include breaking changes.

[Unreleased]: https://github.com/yourusername/lumina-ai/compare/v2.0.0...HEAD
[2.0.0]: https://github.com/yourusername/lumina-ai/releases/tag/v2.0.0
[1.0.0]: https://github.com/yourusername/lumina-ai/releases/tag/v1.0.0
