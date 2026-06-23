# Contributing to Lumina AI

Thank you for your interest in contributing to Lumina AI! We welcome contributions from the community and are grateful for any help you can provide.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [How to Contribute](#how-to-contribute)
- [Development Workflow](#development-workflow)
- [Code Standards](#code-standards)
- [Pull Request Guidelines](#pull-request-guidelines)
- [Reporting Bugs](#reporting-bugs)
- [Suggesting Features](#suggesting-features)
- [Community](#community)

## Code of Conduct

By participating in this project, you agree to abide by our Code of Conduct. We expect all contributors to:

- Be respectful and inclusive
- Welcome constructive feedback
- Focus on what is best for the community
- Show empathy towards other community members

## Getting Started

### Prerequisites

- Python 3.11+
- Git
- OpenAI or Anthropic API key (for testing)
- Docker (optional, for containerized testing)

### Setup Development Environment

1. **Fork and Clone**
   ```bash
   git clone https://github.com/YOUR_USERNAME/lumina-ai.git
   cd lumina-ai
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   pip install -e .  # Install in editable mode
   ```

4. **Configure Environment**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

5. **Run Tests**
   ```bash
   make test
   ```

## How to Contribute

### Types of Contributions

- **🐛 Bug Fixes**: Fix issues reported in GitHub Issues
- **✨ Features**: Add new functionality or improve existing features
- **📚 Documentation**: Improve documentation, examples, or tutorials
- **🧪 Testing**: Add tests, improve test coverage
- **♻️ Refactoring**: Improve code quality without changing behavior
- **🎨 Code Style**: Fix formatting, linting issues

### Workflow

1. **Create a Branch**
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/issue-number-description
   ```

2. **Make Changes**
   - Write clean, documented code
   - Follow existing code style (Black + Ruff)
   - Add tests for new features

3. **Test Your Changes**
   ```bash
   make test      # Run all tests
   make lint      # Run linter
   make format    # Format code
   ```

4. **Commit Changes**
   ```bash
   git add .
   git commit -m "feat: add new feature X"
   ```

5. **Push and Create PR**
   ```bash
   git push origin feature/your-feature-name
   ```

## Code Standards

### Style Guide

- Follow [PEP 8](https://peps.python.org/pep-0008/) for Python code
- Use [Black](https://black.readthedocs.io/) for formatting
- Use [Ruff](https://docs.astral.sh/ruff/) for linting
- Use type hints for all function signatures
- Write docstrings for all public functions and classes

### Commit Messages

We follow [Conventional Commits](https://www.conventionalcommits.org/) specification:

```
<type>(<scope>): <description>

[optional body]

[optional footer(s)]
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**
```
feat(api): add student history endpoint
fix(agents): resolve JSON parsing error in quiz generator
docs(readme): update installation instructions
test(database): add unit tests for repository layer
```

### Testing Requirements

- Write unit tests for all new features
- Maintain minimum 85% code coverage
- Add integration tests for API endpoints
- Mark slow tests with `@pytest.mark.slow`

## Pull Request Guidelines

### Before Submitting

1. **Update your branch** with latest `main`
   ```bash
   git fetch origin
   git rebase origin/main
   ```

2. **Run all checks** locally
   ```bash
   make lint
   make test
   ```

3. **Update documentation** if needed

### PR Template

When creating a PR, include:

- **Description**: What does this PR do?
- **Type**: Bug fix, feature, docs, etc.
- **Testing**: How was this tested?
- **Screenshots**: For UI changes (if applicable)
- **Checklist**:
  - [ ] Tests added/updated
  - [ ] Documentation updated
  - [ ] Code follows style guidelines
  - [ ] Self-review completed

### Review Process

1. Maintainer reviews code
2. Automated CI checks run
3. Feedback provided (if needed)
4. Approved and merged

## Reporting Bugs

### Bug Report Template

When reporting bugs, include:

- **Description**: Clear description of the issue
- **Steps to Reproduce**: Exact steps to reproduce
- **Expected Behavior**: What should happen
- **Actual Behavior**: What actually happens
- **Environment**: Python version, OS, dependencies
- **Logs**: Error messages, stack traces

### Example

```markdown
**Describe the bug**
Quiz generator fails when student profile has no mastery levels.

**To Reproduce**
1. Create student with empty mastery_levels
2. Send quiz generation request
3. See error: `KeyError: 'mastery_levels'`

**Expected behavior**
Should handle empty mastery levels gracefully.

**Environment:**
- Python: 3.11.4
- OS: macOS 13.0
- Lumina AI: v2.0.0
```

## Suggesting Features

We welcome feature suggestions! Please:

1. Check existing issues/PRs to avoid duplicates
2. Describe the problem the feature solves
3. Provide use cases
4. Suggest implementation approach (optional)

## Community

- **Discussions**: Use GitHub Discussions for questions
- **Issues**: Report bugs and request features
- **Discord**: Join our community server (link coming soon)

## Questions?

Feel free to open an issue or reach out to the maintainers.

---

Thank you for contributing to Lumina AI! 🌟
