# Contributing to Neuro-Learning Hub

Thank you for your interest in contributing to the Neuro-Learning Hub! This document provides guidelines for contributing to the project.

## 🎯 Ways to Contribute

1. **Bug Reports** - Found a bug? Let us know!
2. **Feature Requests** - Have an idea? We'd love to hear it!
3. **Code Contributions** - Submit pull requests for improvements
4. **Documentation** - Help improve or translate documentation
5. **Testing** - Test on different platforms and report issues
6. **Research** - Share neuroscience research that could enhance the app

## 🐛 Reporting Bugs

When reporting bugs, please include:

- **Operating System**: (Windows/macOS/Linux + version)
- **Python Version**: (e.g., 3.10.5)
- **PyQt6 Version**: (run `pip show PyQt6`)
- **Steps to Reproduce**: Detailed steps to reproduce the issue
- **Expected Behavior**: What should happen
- **Actual Behavior**: What actually happens
- **Error Messages**: Full error messages or stack traces
- **Screenshots**: If applicable

### Bug Report Template

```markdown
**Environment:**
- OS: Windows 11
- Python: 3.10.5
- PyQt6: 6.4.0

**Steps to Reproduce:**
1. Launch application
2. Click "Activate Focus Lens"
3. Press ESC

**Expected:** Overlay should close
**Actual:** Overlay remains active

**Error Message:**
[Paste full error here]
```

## 💡 Feature Requests

When requesting features, please include:

- **Problem Statement**: What problem does this solve?
- **Proposed Solution**: How should it work?
- **Alternatives Considered**: Other approaches you thought about
- **Additional Context**: Screenshots, mockups, research papers, etc.

## 🔧 Development Setup

### 1. Fork and Clone

```bash
# Fork the repository on GitHub
# Then clone your fork
git clone https://github.com/YOUR_USERNAME/Master-Implementation-Directive-Neuro-Learning-Hub-Python-Version-.git
cd Master-Implementation-Directive-Neuro-Learning-Hub-Python-Version-
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
cd neuro_hub
pip install -r requirements.txt
```

### 4. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/bug-description
```

## 📝 Coding Guidelines

### Python Style

- **PEP 8**: Follow Python's PEP 8 style guide
- **Type Hints**: Use type hints where appropriate
- **Docstrings**: Document classes and functions
- **Comments**: Explain complex logic

### Example:

```python
def calculate_difficulty(success_rate: float, history_size: int) -> float:
    """
    Calculate adaptive difficulty based on recent success rate.

    Args:
        success_rate: Current success rate (0.0-1.0)
        history_size: Number of attempts in history

    Returns:
        Adjusted time limit in seconds
    """
    # Implementation here
    pass
```

### Code Organization

- **Modularity**: Keep functions small and focused
- **DRY**: Don't Repeat Yourself
- **SOLID**: Follow SOLID principles
- **Separation of Concerns**: UI logic separate from business logic

### File Structure

```
neuro_hub/
├── core/           # Business logic, no UI dependencies
├── ui/             # UI components, can use core modules
│   └── widgets/    # Reusable UI components
└── main.py         # Application entry point
```

## 🧪 Testing

### Manual Testing

Before submitting, test:

1. **All Features**: Ensure nothing breaks
2. **Different OS**: Test on Windows/macOS/Linux if possible
3. **Edge Cases**: Try unusual inputs
4. **Performance**: Check for slowdowns

### Module Testing

Test individual modules:

```bash
cd neuro_hub

# Test audio engine
python -m core.audio_engine

# Test overlay
python -m core.overlay_manager

# Test learning algorithm
python -m core.learning_algo
```

### Future: Automated Testing

We plan to add:
- Unit tests (pytest)
- Integration tests
- UI tests (pytest-qt)

## 📥 Pull Request Process

### 1. Ensure Code Quality

- Code follows style guidelines
- No unnecessary comments or debug code
- Docstrings are complete
- No merge conflicts

### 2. Update Documentation

- Update README.md if needed
- Update relevant docstrings
- Add comments for complex logic

### 3. Commit Messages

Use clear, descriptive commit messages:

```bash
# Good
git commit -m "Add alpha wave preset to audio engine"
git commit -m "Fix overlay not closing on ESC key"
git commit -m "Improve drill widget performance"

# Bad
git commit -m "fix bug"
git commit -m "update code"
git commit -m "asdfasdf"
```

### 4. Submit Pull Request

- **Title**: Clear, descriptive title
- **Description**: What does this PR do? Why?
- **Screenshots**: If UI changes, include screenshots
- **Testing**: Describe how you tested

### PR Template:

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Code refactoring

## How Has This Been Tested?
Describe testing process

## Screenshots (if applicable)
[Add screenshots here]

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-reviewed code
- [ ] Commented complex code
- [ ] Updated documentation
- [ ] No new warnings
- [ ] Tested on multiple platforms (if possible)
```

## 🌟 Areas for Contribution

### High Priority

1. **More Question Types**
   - Logic puzzles
   - Language learning
   - Memory games
   - Custom flashcards

2. **Spaced Repetition**
   - Algorithm implementation
   - Database schema
   - UI integration

3. **Analytics Dashboard**
   - Progress graphs (PyQtGraph)
   - Statistics visualizations
   - Export functionality

4. **Multi-language Support**
   - Translation system
   - Language files
   - UI adjustments

### Medium Priority

1. **Audio Enhancements**
   - More presets
   - Custom frequency input
   - Isochronic tones
   - White/pink noise

2. **Focus Lens Improvements**
   - Multi-monitor support
   - Custom shapes (square, rectangle)
   - Keyboard-controlled spotlight
   - Gradient fading

3. **Database Enhancements**
   - Data export (CSV, JSON)
   - Backup/restore
   - Cloud sync (optional)
   - Migration tools

### Low Priority / Nice to Have

1. **Themes**
   - Light theme
   - Custom color schemes
   - Theme editor

2. **Plugins System**
   - Plugin architecture
   - Third-party extensions
   - Plugin marketplace

3. **Advanced Features**
   - EEG integration
   - Pomodoro timer
   - Study session planning
   - Mobile app companion

## 🔬 Research Contributions

If you have expertise in:
- Neuroscience
- Cognitive psychology
- Learning theory
- Educational technology

Please share:
- Research papers
- Study findings
- Best practices
- Improvement suggestions

## 📚 Documentation Contributions

Help improve:
- User guides
- API documentation
- Video tutorials
- Translations
- FAQ sections

## 🎨 Design Contributions

We welcome:
- UI/UX improvements
- Icon designs
- Color scheme suggestions
- Accessibility enhancements
- Mockups for new features

## ⚖️ Code of Conduct

### Our Standards

- **Respectful**: Be kind and respectful
- **Inclusive**: Welcome diverse perspectives
- **Constructive**: Provide helpful feedback
- **Professional**: Maintain professionalism

### Unacceptable Behavior

- Harassment or discrimination
- Trolling or insulting comments
- Personal or political attacks
- Publishing others' private information

## 📞 Contact

- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions
- **Email**: [If applicable]

## 🏆 Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Credited in release notes
- Acknowledged in documentation

## 📖 Resources

### PyQt6 Documentation
- [PyQt6 Documentation](https://www.riverbankcomputing.com/static/Docs/PyQt6/)
- [Qt Documentation](https://doc.qt.io/)

### Python Best Practices
- [PEP 8 Style Guide](https://pep8.org/)
- [Python Typing](https://docs.python.org/3/library/typing.html)

### Neuroscience Resources
- [Neuroscience journals]
- [Cognitive psychology research]
- [Learning optimization studies]

## 🙏 Thank You!

Thank you for contributing to Neuro-Learning Hub! Together, we can help people optimize their learning and break through perceived limits.

---

*"The limits you perceive are trainable neural patterns."*

**Questions?** Open an issue or start a discussion!
