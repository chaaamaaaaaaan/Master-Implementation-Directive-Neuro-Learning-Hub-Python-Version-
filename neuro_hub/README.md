# 🧠 Neuro-Learning Hub - Limit Breakthrough System

A neuroscience-based learning efficiency desktop application built with Python and PyQt6. Implements 5 brain-optimization strategies to maximize learning effectiveness.

## 🎯 Overview

This application leverages cutting-edge neuroscience research to create optimal learning conditions by targeting specific brain mechanisms:

1. **Neuro-Trigger Protocol** - 40Hz Gamma Wave stimulation
2. **Focus Lens Method** - Visual distraction masking
3. **Hyper Deep Practice** - Adaptive difficulty targeting
4. **Pre-Test & Error Hack** - Controlled attention triggering
5. **Sleep Consolidation** - Memory optimization review

## 🚀 Features

### Strategy 1: Neuro-Trigger Protocol (Salience Network)
- Real-time binaural beat generation (40Hz gamma waves)
- Multiple brain state presets (Gamma, Beta, Alpha, Theta, Delta)
- Adjustable volume and frequency
- Instant concentration activation

### Strategy 2: Focus Lens Method (Acetylcholine)
- Fullscreen overlay with adaptive spotlight
- Mouse-tracking transparency effect
- Adjustable spotlight size and dimming
- Distraction masking for deep focus

### Strategy 3: Hyper Deep Practice (Myelination)
- Adaptive difficulty algorithm targeting 70% success rate
- Real-time performance tracking
- Dynamic time limit adjustment
- Progress statistics and analytics

### Strategy 4: Pre-Test & Error Hack (Locus Coeruleus)
- Mandatory pre-test before content access
- Controlled failure to trigger norepinephrine
- Blocking dialog for attention priming
- Brain state optimization

### Strategy 5: Sleep Consolidation (Delta Waves)
- High-error item review system
- Session statistics tracking
- Pre-sleep memory consolidation
- SQLite-based progress database

## 📋 Requirements

- Python 3.10 or higher
- PyQt6
- NumPy
- SoundDevice
- PyQtGraph (optional, for advanced visualizations)

## 🔧 Installation

1. **Clone or download the project**

2. **Create a virtual environment** (recommended):
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

## 🎮 Usage

**Launch the application**:
```bash
python main.py
```

### Quick Start Guide

1. **Neuro-Trigger Tab** (🎵)
   - Select preset (Focus/40Hz recommended)
   - Adjust volume
   - Click "Start" to begin binaural beats
   - Use headphones for best effect

2. **Focus Lens Tab** (🔦)
   - Click "Activate Focus Lens"
   - Move mouse to see spotlight effect
   - Press ESC to exit
   - Adjust spotlight size and dimming as needed

3. **Practice Tab** (🎯)
   - Click "New Question" to start
   - Answer within time limit
   - System adapts difficulty to maintain ~70% success rate
   - Track your progress in real-time

4. **Pre-Test Tab** (⚡)
   - Launch pre-test challenge before studying
   - Must attempt question (cannot close dialog)
   - Wrong answers trigger attention boost
   - Use before difficult topics

5. **Review Tab** (💤)
   - View high-error items
   - Check today's statistics
   - Review 30 minutes before sleep
   - Enable red-shift mode for better sleep

## 🏗️ Project Structure

```
neuro_hub/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── README.md              # This file
│
├── core/                  # Core engine modules
│   ├── __init__.py
│   ├── audio_engine.py    # Binaural beat generator
│   ├── overlay_manager.py # Focus lens overlay
│   └── learning_algo.py   # Adaptive difficulty engine
│
├── ui/                    # User interface
│   ├── __init__.py
│   ├── styles.qss         # Dark cyber theme
│   │
│   └── widgets/           # Reusable UI components
│       ├── __init__.py
│       ├── audio_control.py    # Audio control widget
│       ├── drill_widget.py     # Practice drill widget
│       └── pretest_dialog.py   # Pre-test challenge dialog
│
└── assets/                # Static resources (icons, etc.)
```

## 🧪 Testing Individual Modules

Each core module can be tested independently:

**Test Audio Engine**:
```bash
python -m core.audio_engine
```

**Test Focus Overlay**:
```bash
python -m core.overlay_manager
```

**Test Learning Algorithm**:
```bash
python -m core.learning_algo
```

## 🧠 Scientific Background

### 40Hz Gamma Waves
- Enhances cognitive binding and attention
- Activates the Salience Network
- Optimal for concentration and focus

### 70% Success Rate (Desirable Difficulty)
- Maximizes myelination and skill development
- Maintains engagement without frustration
- Based on deliberate practice research

### Pre-Test Effect
- Triggers norepinephrine release
- Primes memory encoding
- Enhances information retention

### Sleep Consolidation
- Reviews high-error items before sleep
- Optimizes memory pruning during sleep
- Leverages Delta wave processing

## 🎨 Customization

### Changing Theme Colors
Edit `ui/styles.qss` to customize colors:
```css
/* Primary accent color */
border-color: #00aaff;  /* Change to your preferred color */
```

### Adding New Presets
Edit `core/audio_engine.py` and add to `PRESETS` dictionary:
```python
PRESETS = {
    "custom": {"left": 440.0, "right": 450.0, "name": "Custom 10Hz"},
}
```

### Custom Practice Questions
Extend `DrillWidget._new_question()` in `ui/widgets/drill_widget.py`

## 📊 Data Storage

Learning progress is stored in `learning_data.db` (SQLite database):
- Attempt history
- Error tracking
- Session statistics
- High-error items

## ⚠️ Important Notes

- **Use headphones** for binaural beats (stereo separation required)
- **Volume safety**: Start with low volume and adjust gradually
- **Focus overlay**: Press ESC to exit if needed
- **Database**: Backed up automatically, stored locally

## 🔬 Future Enhancements

- [ ] Spaced repetition integration
- [ ] Custom flashcard import
- [ ] Progress visualization graphs
- [ ] Export learning analytics
- [ ] Multiple user profiles
- [ ] Mobile companion app

## 📝 License

This project is for educational and personal use.

## 🤝 Contributing

Contributions welcome! Areas of interest:
- Additional brain state presets
- New practice drill types
- UI/UX improvements
- Performance optimizations

## 📧 Support

For issues or questions, please refer to the documentation or create an issue in the project repository.

---

**Built with neuroscience research and Python** 🧠 + 🐍

*"The limits you perceive are trainable neural patterns."*
