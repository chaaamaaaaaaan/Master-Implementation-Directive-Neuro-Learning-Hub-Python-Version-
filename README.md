# 🧠 Neuro-Learning Hub - Limit Breakthrough System

A neuroscience-based learning efficiency desktop application built with Python and PyQt6. Implements 5 brain-optimization strategies to maximize learning effectiveness.

![Python Version](https://img.shields.io/badge/python-3.10%2B-blue)
![PyQt6](https://img.shields.io/badge/PyQt6-6.4%2B-green)
![License](https://img.shields.io/badge/license-Educational-orange)
![Status](https://img.shields.io/badge/status-Production%20Ready-brightgreen)

## 🎯 Overview

This application leverages cutting-edge neuroscience research to create optimal learning conditions by targeting specific brain mechanisms:

1. **Neuro-Trigger Protocol** - 40Hz Gamma Wave stimulation (Salience Network)
2. **Focus Lens Method** - Visual distraction masking (Acetylcholine)
3. **Hyper Deep Practice** - Adaptive difficulty targeting (Myelination)
4. **Pre-Test & Error Hack** - Controlled attention triggering (Locus Coeruleus)
5. **Sleep Consolidation** - Memory optimization review (Delta Waves)

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd Master-Implementation-Directive-Neuro-Learning-Hub-Python-Version-

# Navigate to the application directory
cd neuro_hub

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

### Using the Launcher Scripts

**Linux/macOS**:
```bash
cd neuro_hub
chmod +x run.sh
./run.sh
```

**Windows**:
```cmd
cd neuro_hub
run.bat
```

## 📋 Requirements

- Python 3.10 or higher
- PyQt6
- NumPy
- SoundDevice
- PyQtGraph (optional)

## ✨ Features

### 1️⃣ Neuro-Trigger Protocol (40Hz Gamma Waves)
- Real-time binaural beat generation for instant concentration
- Multiple brain state presets (Gamma, Beta, Alpha, Theta, Delta)
- Adjustable volume and frequency
- Non-blocking audio playback

### 2️⃣ Focus Lens Method (Visual Focus Enhancement)
- Fullscreen overlay with adaptive spotlight effect
- Mouse-tracking transparency
- Adjustable spotlight size and dimming
- Press ESC to exit

### 3️⃣ Hyper Deep Practice (Adaptive Learning)
- Automatic difficulty adjustment targeting 70% success rate
- Real-time performance tracking
- Dynamic time limits based on performance
- SQLite database for progress persistence

### 4️⃣ Pre-Test & Error Hack (Attention Priming)
- Mandatory pre-test before content access
- Controlled failure to trigger norepinephrine spike
- Blocking dialog - cannot close without attempting
- Multiple question types (math, patterns, word problems)

### 5️⃣ Sleep Consolidation (Memory Optimization)
- High-error item review system
- Session statistics and analytics
- Pre-sleep memory consolidation
- Database-backed progress tracking

## 🎮 Usage Guide

### 1. Neuro-Trigger Tab 🎵
```
1. Select a preset (Focus/40Hz Gamma recommended)
2. Adjust volume (use headphones for best effect)
3. Click "Start" to begin binaural beat playback
4. Feel your concentration activate within seconds
```

### 2. Focus Lens Tab 🔦
```
1. Click "Activate Focus Lens"
2. Your screen will dim except around mouse cursor
3. Move mouse to reveal content
4. Press ESC to exit focus mode
5. Adjust spotlight size and opacity as needed
```

### 3. Practice Tab 🎯
```
1. Click "New Question" to start adaptive drill
2. Answer within the time limit
3. System automatically adjusts difficulty
4. Maintains optimal 70% success rate
5. Track your progress in real-time
```

### 4. Pre-Test Tab ⚡
```
1. Click "Launch Pre-Test Challenge"
2. Attempt the challenging question
3. Dialog blocks until you try
4. Wrong answer = Perfect! (brain is now primed)
5. Use before studying difficult topics
```

### 5. Review Tab 💤
```
1. Visit 30 minutes before sleep
2. Review high-error items from today
3. Check session statistics
4. Don't practice - just review
5. Optimize sleep consolidation
```

## 🏗️ Project Structure

```
Master-Implementation-Directive-Neuro-Learning-Hub-Python-Version-/
│
├── README.md                    # This file
│
└── neuro_hub/                   # Main application directory
    ├── main.py                  # Entry point
    ├── requirements.txt         # Dependencies
    ├── README.md               # Detailed documentation
    ├── IMPLEMENTATION_SUMMARY.md # Technical details
    ├── setup.py                # Package setup
    ├── run.sh / run.bat        # Launcher scripts
    │
    ├── core/                   # Core engine modules
    │   ├── audio_engine.py     # Binaural beat generator
    │   ├── overlay_manager.py  # Focus lens overlay
    │   └── learning_algo.py    # Adaptive difficulty engine
    │
    ├── ui/                     # User interface
    │   ├── styles.qss          # Dark cyber theme
    │   └── widgets/            # UI components
    │       ├── audio_control.py
    │       ├── drill_widget.py
    │       └── pretest_dialog.py
    │
    └── assets/                 # Static resources
```

## 🔬 Scientific Background

### Why These 5 Strategies?

1. **40Hz Gamma Waves**: Enhances cognitive binding and attention (Salience Network activation)
2. **70% Success Rate**: Optimal for myelination and skill development (Desirable Difficulty Theory)
3. **Pre-Test Effect**: Triggers norepinephrine release, priming memory encoding
4. **Visual Focus**: Boosts acetylcholine for enhanced attention precision
5. **Sleep Consolidation**: Leverages Delta wave processing for memory optimization

## 🎨 Screenshots

The application features a modern **Dark/Cyber theme** with:
- Cyan blue accents (#00aaff)
- High-contrast interface
- Color-coded feedback (green/yellow/red)
- Smooth animations
- Responsive design

## 🧪 Testing Individual Modules

Each core module can be tested independently:

```bash
cd neuro_hub

# Test audio engine (5-second demo)
python -m core.audio_engine

# Test focus overlay (10-second demo)
python -m core.overlay_manager

# Test learning algorithm (simulation)
python -m core.learning_algo
```

## 📊 Data Storage

Learning progress is stored locally in `learning_data.db` (SQLite):
- Attempt history
- Error tracking
- Session statistics
- No personal information
- No network connections

## 🔧 Customization

### Change Theme Colors
Edit `neuro_hub/ui/styles.qss`:
```css
/* Primary accent color */
border-color: #00aaff;  /* Change to your preference */
```

### Add Custom Audio Presets
Edit `neuro_hub/core/audio_engine.py`:
```python
PRESETS = {
    "custom": {"left": 440.0, "right": 450.0, "name": "Custom 10Hz"},
}
```

### Create Custom Practice Questions
Extend `DrillWidget._new_question()` in `neuro_hub/ui/widgets/drill_widget.py`

## ⚠️ Important Notes

- **Use headphones** for binaural beats (stereo separation required)
- **Start with low volume** and adjust gradually
- **Press ESC** to exit focus overlay if needed
- **Data is stored locally** - no cloud sync

## 🚧 Future Enhancements

- [ ] Spaced repetition integration
- [ ] Custom flashcard import (CSV, Anki)
- [ ] Progress visualization graphs
- [ ] Multiple user profiles
- [ ] Cloud backup (optional, encrypted)
- [ ] Mobile companion app
- [ ] EEG biofeedback integration
- [ ] VR focus environment

## 📚 Documentation

- **README.md** (this file) - Quick start and overview
- **neuro_hub/README.md** - Detailed user guide
- **neuro_hub/IMPLEMENTATION_SUMMARY.md** - Technical documentation

## 🤝 Contributing

Contributions welcome! Areas of interest:
- Additional brain state presets
- New practice drill types
- UI/UX improvements
- Performance optimizations
- Translation support

## 📝 License

This project is for educational and personal use.

## 📧 Support

For issues, questions, or feedback:
- Create an issue in the repository
- Refer to the detailed documentation in `neuro_hub/`

## 🏆 Credits

- **Architecture**: Based on neuroscience research
- **Framework**: PyQt6 (Python Qt Bindings)
- **Audio**: SoundDevice library
- **Inspiration**: Cognitive science and learning optimization research

---

## 🎓 How It Works

### The Science Behind Each Strategy

**Strategy 1: 40Hz Gamma Waves**
- Binaural beats create perceived frequency difference
- Left ear: 440Hz, Right ear: 480Hz = 40Hz perceived beat
- Gamma waves enhance attention and cognitive binding
- Activates the Salience Network for hyper-focus

**Strategy 2: Focus Lens**
- Reduces visual distractions in peripheral vision
- Acetylcholine enhancement through directed attention
- Creates a "tunnel vision" effect digitally
- Improves sustained concentration

**Strategy 3: Hyper Deep Practice**
- Targets 70% success rate (sweet spot for learning)
- Too easy (>85%) = boredom, no growth
- Too hard (<55%) = frustration, giving up
- 70% = optimal challenge for myelination

**Strategy 4: Pre-Test Effect**
- Attempting questions before learning primes memory
- Failure triggers norepinephrine (attention hormone)
- Creates "prediction error" in the brain
- Enhances encoding of correct information later

**Strategy 5: Sleep Consolidation**
- Reviews high-error items before sleep
- Brain replays these during slow-wave sleep
- Memory consolidation happens in Delta wave phase
- Weak memories get pruned, strong ones reinforced

---

## 🚀 Get Started Now!

```bash
cd neuro_hub
pip install -r requirements.txt
python main.py
```

**Ready to break through your learning limits?** 🧠⚡

---

*"The limits you perceive are trainable neural patterns."*

**Version**: 1.0.0
**Status**: Production Ready
**Last Updated**: 2026-01-18
