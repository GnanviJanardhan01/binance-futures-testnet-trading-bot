# Contributing to Binance Futures Trading Bot

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/yourusername/trading_bot.git`
3. Create a new branch: `git checkout -b feature/your-feature-name`
4. Make your changes
5. Test your changes thoroughly
6. Commit your changes: `git commit -m "Add feature: description"`
7. Push to your fork: `git push origin feature/your-feature-name`
8. Open a Pull Request

## Development Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest -v

# Run manual tests
python run_tests.py
```

## Code Style

- Follow PEP 8 style guide
- Use type hints where possible
- Write descriptive docstrings for functions and classes
- Keep functions focused and single-purpose
- Maximum line length: 88 characters (Black default)

## Testing

- Write unit tests for new features
- Ensure all tests pass before submitting PR
- Aim for high code coverage
- Test both success and error cases

## Pull Request Guidelines

- Provide a clear description of the changes
- Reference any related issues
- Ensure all tests pass
- Update documentation if needed
- Keep PRs focused on a single feature/fix

## Bug Reports

When reporting bugs, please include:

- Python version
- Operating system
- Steps to reproduce
- Expected behavior
- Actual behavior
- Error messages and logs

## Feature Requests

When suggesting features:

- Explain the use case
- Describe expected behavior
- Consider backward compatibility
- Provide examples if possible

## Questions?

Feel free to open an issue for questions or discussions.

Thank you for contributing! 🚀
