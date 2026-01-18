"""
Audio Control Widget
Compact control bar for binaural beat control with pulse animation.
"""

from PyQt6.QtWidgets import (
    QWidget, QHBoxLayout, QPushButton, QLabel,
    QSlider, QComboBox, QVBoxLayout
)
from PyQt6.QtCore import Qt, QTimer, QPropertyAnimation, QRect, pyqtSignal
from PyQt6.QtGui import QFont
from ...core.audio_engine import BinauralBeatEngine, PRESETS


class AudioControlWidget(QWidget):
    """
    Compact control bar for binaural beat audio.
    Features: Toggle, Volume, Preset selection, Pulse animation
    """

    audio_state_changed = pyqtSignal(bool)  # Emits True when playing, False when stopped

    def __init__(self, parent=None):
        super().__init__(parent)
        self.audio_engine = BinauralBeatEngine()
        self.is_playing = False

        self._setup_ui()
        self._setup_animations()

    def _setup_ui(self):
        """Initialize the UI components."""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 5, 10, 5)
        layout.setSpacing(10)

        # Title label
        title_label = QLabel("🧠 Neuro-Trigger")
        title_label.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        layout.addWidget(title_label)

        # Toggle button
        self.toggle_btn = QPushButton("▶ Start")
        self.toggle_btn.setMinimumWidth(100)
        self.toggle_btn.setCheckable(True)
        self.toggle_btn.clicked.connect(self._toggle_audio)
        layout.addWidget(self.toggle_btn)

        # Preset selector
        self.preset_combo = QComboBox()
        for key, preset in PRESETS.items():
            self.preset_combo.addItem(preset["name"], key)
        self.preset_combo.currentIndexChanged.connect(self._change_preset)
        layout.addWidget(self.preset_combo)

        # Volume slider
        volume_label = QLabel("🔊")
        layout.addWidget(volume_label)

        self.volume_slider = QSlider(Qt.Orientation.Horizontal)
        self.volume_slider.setMinimum(0)
        self.volume_slider.setMaximum(100)
        self.volume_slider.setValue(30)
        self.volume_slider.setMaximumWidth(100)
        self.volume_slider.valueChanged.connect(self._change_volume)
        layout.addWidget(self.volume_slider)

        # Status indicator
        self.status_label = QLabel("⚫ Inactive")
        self.status_label.setStyleSheet("color: #666;")
        layout.addWidget(self.status_label)

        layout.addStretch()

    def _setup_animations(self):
        """Setup pulse animation for the toggle button."""
        self.pulse_animation = QPropertyAnimation(self.toggle_btn, b"geometry")
        self.pulse_animation.setDuration(1000)
        self.pulse_animation.setLoopCount(-1)  # Infinite loop

    def _toggle_audio(self):
        """Toggle binaural beat playback."""
        if self.is_playing:
            self.audio_engine.stop()
            self.is_playing = False
            self.toggle_btn.setText("▶ Start")
            self.status_label.setText("⚫ Inactive")
            self.status_label.setStyleSheet("color: #666;")
            self.audio_state_changed.emit(False)
        else:
            self.audio_engine.start()
            self.is_playing = True
            self.toggle_btn.setText("⏸ Stop")
            self.status_label.setText("🟢 Active")
            self.status_label.setStyleSheet("color: #00ff00; font-weight: bold;")
            self.audio_state_changed.emit(True)

    def _change_preset(self):
        """Change the binaural beat preset."""
        preset_key = self.preset_combo.currentData()
        preset = PRESETS[preset_key]

        self.audio_engine.set_frequencies(preset["left"], preset["right"])

        if self.is_playing:
            beat_freq = preset["right"] - preset["left"]
            self.status_label.setText(f"🟢 {beat_freq}Hz")

    def _change_volume(self, value):
        """Change the audio volume."""
        amplitude = value / 100.0
        self.audio_engine.set_amplitude(amplitude)

    def cleanup(self):
        """Cleanup audio resources."""
        if self.is_playing:
            self.audio_engine.stop()


class CompactAudioControl(QWidget):
    """
    Minimal compact version for always-on-top bar.
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.audio_engine = BinauralBeatEngine()
        self.is_playing = False

        self._setup_ui()

    def _setup_ui(self):
        """Setup minimal UI."""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(5, 3, 5, 3)

        # Status indicator
        self.status_dot = QLabel("⚫")
        self.status_dot.setStyleSheet("font-size: 16px;")
        layout.addWidget(self.status_dot)

        # Toggle button
        self.toggle_btn = QPushButton("🧠")
        self.toggle_btn.setMaximumWidth(40)
        self.toggle_btn.setCheckable(True)
        self.toggle_btn.clicked.connect(self._toggle)
        layout.addWidget(self.toggle_btn)

    def _toggle(self):
        """Toggle audio."""
        if self.is_playing:
            self.audio_engine.stop()
            self.is_playing = False
            self.status_dot.setText("⚫")
        else:
            self.audio_engine.start()
            self.is_playing = True
            self.status_dot.setText("🟢")

    def cleanup(self):
        """Cleanup resources."""
        if self.is_playing:
            self.audio_engine.stop()
