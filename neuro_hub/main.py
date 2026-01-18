"""
Neuro-Learning Hub - Main Application
Entry point and dashboard for the "Limit Breakthrough" learning system.
"""

import sys
from pathlib import Path
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QTabWidget, QLabel, QPushButton,
    QGroupBox, QMessageBox, QTextEdit
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QIcon

# Import core modules
from core.overlay_manager import AdaptiveFocusOverlay
from core.learning_algo import LearningSessionDB

# Import UI widgets
from ui.widgets import (
    AudioControlWidget,
    DrillWidget,
    show_pretest
)


class NeuroLearningHub(QMainWindow):
    """
    Main application window for Neuro-Learning Hub.
    Integrates all 5 brain-optimization strategies.
    """

    def __init__(self):
        super().__init__()
        self.setWindowTitle("🧠 Neuro-Learning Hub - Limit Breakthrough System")
        self.setMinimumSize(1000, 700)

        # Initialize core components
        self.focus_overlay = AdaptiveFocusOverlay()
        self.learning_db = LearningSessionDB()

        # Setup UI
        self._setup_ui()
        self._load_stylesheet()

        # Show welcome message
        QTimer.singleShot(500, self._show_welcome)

    def _setup_ui(self):
        """Setup the main user interface."""
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(10)

        # Header
        self._create_header(main_layout)

        # Tab widget for different modes
        self.tabs = QTabWidget()
        main_layout.addWidget(self.tabs)

        # Strategy 1: Neuro-Trigger (Audio Control)
        self._create_audio_tab()

        # Strategy 2: Focus Lens (Overlay)
        self._create_focus_tab()

        # Strategy 3: Hyper Deep Practice (Adaptive Drills)
        self._create_practice_tab()

        # Strategy 4: Pre-Test & Error Hack
        self._create_pretest_tab()

        # Strategy 5: Sleep Consolidation (Review Mode)
        self._create_review_tab()

        # Status bar
        self.statusBar().showMessage("Ready to optimize your learning...")

    def _create_header(self, layout):
        """Create the application header."""
        header = QWidget()
        header.setStyleSheet("background-color: #0a0a0a; padding: 10px;")
        header_layout = QHBoxLayout(header)

        # Title
        title = QLabel("🧠 NEURO-LEARNING HUB")
        title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        title.setStyleSheet("color: #00aaff;")
        header_layout.addWidget(title)

        header_layout.addStretch()

        # Subtitle
        subtitle = QLabel("5-Strategy Brain Optimization System")
        subtitle.setFont(QFont("Arial", 10))
        subtitle.setStyleSheet("color: #888888;")
        header_layout.addWidget(subtitle)

        layout.addWidget(header)

    def _create_audio_tab(self):
        """Strategy 1: Neuro-Trigger Protocol (40Hz Gamma)"""
        tab = QWidget()
        layout = QVBoxLayout(tab)

        # Description
        desc_box = self._create_info_box(
            "Strategy 1: Neuro-Trigger Protocol",
            "Instantly trigger concentration using 40Hz Gamma binaural beats.\n"
            "Activates the Salience Network for hyper-focus state."
        )
        layout.addWidget(desc_box)

        # Audio control widget
        self.audio_control = AudioControlWidget()
        layout.addWidget(self.audio_control)

        # Instructions
        instructions = QLabel(
            "📝 Instructions:\n"
            "1. Choose a preset (Focus/40Hz recommended)\n"
            "2. Adjust volume to comfortable level\n"
            "3. Click 'Start' to begin binaural beat playback\n"
            "4. Use headphones for best effect"
        )
        instructions.setStyleSheet("padding: 20px; background: #0f0f0f; border-radius: 5px;")
        layout.addWidget(instructions)

        layout.addStretch()

        self.tabs.addTab(tab, "🎵 Neuro-Trigger")

    def _create_focus_tab(self):
        """Strategy 2: Focus Lens Method"""
        tab = QWidget()
        layout = QVBoxLayout(tab)

        # Description
        desc_box = self._create_info_box(
            "Strategy 2: Focus Lens Method",
            "Visual distraction masking with adaptive spotlight.\n"
            "Boosts Acetylcholine for enhanced attention precision."
        )
        layout.addWidget(desc_box)

        # Controls
        control_group = QGroupBox("Focus Overlay Controls")
        control_layout = QVBoxLayout()

        # Toggle button
        self.overlay_toggle_btn = QPushButton("🔦 Activate Focus Lens")
        self.overlay_toggle_btn.setMinimumHeight(50)
        self.overlay_toggle_btn.setCheckable(True)
        self.overlay_toggle_btn.clicked.connect(self._toggle_focus_overlay)
        control_layout.addWidget(self.overlay_toggle_btn)

        # Settings buttons
        settings_layout = QHBoxLayout()

        radius_btn = QPushButton("Adjust Spotlight Size")
        radius_btn.clicked.connect(self._adjust_spotlight_radius)
        settings_layout.addWidget(radius_btn)

        opacity_btn = QPushButton("Adjust Dimming")
        opacity_btn.clicked.connect(self._adjust_overlay_opacity)
        settings_layout.addWidget(opacity_btn)

        control_layout.addLayout(settings_layout)

        control_group.setLayout(control_layout)
        layout.addWidget(control_group)

        # Instructions
        instructions = QLabel(
            "📝 Instructions:\n"
            "1. Click 'Activate Focus Lens' to enable overlay\n"
            "2. Move your mouse - only area around cursor is visible\n"
            "3. Press ESC to exit focus mode\n"
            "4. Adjust spotlight size and dimming to preference"
        )
        instructions.setStyleSheet("padding: 20px; background: #0f0f0f; border-radius: 5px;")
        layout.addWidget(instructions)

        layout.addStretch()

        self.tabs.addTab(tab, "🔦 Focus Lens")

    def _create_practice_tab(self):
        """Strategy 3: Hyper Deep Practice"""
        tab = QWidget()
        layout = QVBoxLayout(tab)

        # Description
        desc_box = self._create_info_box(
            "Strategy 3: Hyper Deep Practice",
            "Adaptive difficulty targeting 70% success rate.\n"
            "Optimizes Myelination through deliberate practice."
        )
        layout.addWidget(desc_box)

        # Drill widget
        self.drill_widget = DrillWidget()
        self.drill_widget.result_recorded.connect(self._log_drill_result)
        layout.addWidget(self.drill_widget)

        self.tabs.addTab(tab, "🎯 Practice")

    def _create_pretest_tab(self):
        """Strategy 4: Pre-Test & Error Hack"""
        tab = QWidget()
        layout = QVBoxLayout(tab)

        # Description
        desc_box = self._create_info_box(
            "Strategy 4: Pre-Test & Error Hack",
            "Controlled failure to trigger Norepinephrine spike.\n"
            "Primes the brain for enhanced information encoding."
        )
        layout.addWidget(desc_box)

        # Demo button
        demo_group = QGroupBox("Pre-Test Challenge")
        demo_layout = QVBoxLayout()

        info_label = QLabel(
            "This strategy forces you to attempt a challenging question\n"
            "BEFORE accessing learning content. Failure triggers attention!"
        )
        info_label.setWordWrap(True)
        demo_layout.addWidget(info_label)

        pretest_btn = QPushButton("⚡ Launch Pre-Test Challenge")
        pretest_btn.setMinimumHeight(50)
        pretest_btn.clicked.connect(self._launch_pretest)
        demo_layout.addWidget(pretest_btn)

        demo_group.setLayout(demo_layout)
        layout.addWidget(demo_group)

        # Instructions
        instructions = QLabel(
            "📝 How It Works:\n"
            "1. Click to start pre-test challenge\n"
            "2. Attempt the question (don't worry about being wrong!)\n"
            "3. Dialog CANNOT be closed until you attempt\n"
            "4. Wrong answer = Norepinephrine spike = Better learning!\n"
            "5. Use this before studying important topics"
        )
        instructions.setStyleSheet("padding: 20px; background: #0f0f0f; border-radius: 5px;")
        layout.addWidget(instructions)

        layout.addStretch()

        self.tabs.addTab(tab, "⚡ Pre-Test")

    def _create_review_tab(self):
        """Strategy 5: Sleep Consolidation"""
        tab = QWidget()
        layout = QVBoxLayout(tab)

        # Description
        desc_box = self._create_info_box(
            "Strategy 5: Sleep Consolidation",
            "Review high-error items before sleep.\n"
            "Optimizes memory pruning during Delta wave sleep."
        )
        layout.addWidget(desc_box)

        # Review area
        review_group = QGroupBox("Today's Review Items")
        review_layout = QVBoxLayout()

        self.review_text = QTextEdit()
        self.review_text.setReadOnly(True)
        self.review_text.setMaximumHeight(200)
        review_layout.addWidget(self.review_text)

        refresh_btn = QPushButton("🔄 Refresh Review List")
        refresh_btn.clicked.connect(self._load_review_items)
        review_layout.addWidget(refresh_btn)

        review_group.setLayout(review_layout)
        layout.addWidget(review_group)

        # Stats
        stats_group = QGroupBox("Today's Session Statistics")
        stats_layout = QVBoxLayout()

        self.stats_label = QLabel("Loading statistics...")
        stats_layout.addWidget(self.stats_label)

        stats_group.setLayout(stats_layout)
        layout.addWidget(stats_group)

        # Instructions
        instructions = QLabel(
            "📝 Best Practices:\n"
            "1. Review this tab 30 minutes before sleep\n"
            "2. Focus on high-error items (mistakes = learning opportunities)\n"
            "3. Use with red-shift screen filter (reduces blue light)\n"
            "4. Don't practice - just REVIEW for memory consolidation"
        )
        instructions.setStyleSheet("padding: 20px; background: #0f0f0f; border-radius: 5px;")
        layout.addWidget(instructions)

        layout.addStretch()

        self.tabs.addTab(tab, "💤 Review")

        # Auto-load review items
        QTimer.singleShot(1000, self._load_review_items)

    def _create_info_box(self, title, description):
        """Create an information box for strategy description."""
        group = QGroupBox(title)
        layout = QVBoxLayout()

        label = QLabel(description)
        label.setWordWrap(True)
        label.setStyleSheet("padding: 10px;")
        layout.addWidget(label)

        group.setLayout(layout)
        return group

    def _load_stylesheet(self):
        """Load the custom dark theme stylesheet."""
        style_path = Path(__file__).parent / "ui" / "styles.qss"
        if style_path.exists():
            with open(style_path, 'r') as f:
                self.setStyleSheet(f.read())

    def _show_welcome(self):
        """Show welcome message on startup."""
        msg = QMessageBox(self)
        msg.setWindowTitle("Welcome to Neuro-Learning Hub")
        msg.setText(
            "🧠 Welcome to the Limit Breakthrough System!\n\n"
            "This application implements 5 neuroscience-backed strategies:\n"
            "1. 40Hz Gamma Waves for instant focus\n"
            "2. Visual distraction masking\n"
            "3. Adaptive 70% difficulty targeting\n"
            "4. Pre-test attention triggering\n"
            "5. Sleep consolidation optimization\n\n"
            "Explore each tab to activate different brain mechanisms!"
        )
        msg.setIcon(QMessageBox.Icon.Information)
        msg.exec()

    def _toggle_focus_overlay(self, checked):
        """Toggle the focus lens overlay."""
        if checked:
            self.focus_overlay.activate()
            self.overlay_toggle_btn.setText("💡 Deactivate Focus Lens")
        else:
            self.focus_overlay.deactivate()
            self.overlay_toggle_btn.setText("🔦 Activate Focus Lens")

    def _adjust_spotlight_radius(self):
        """Adjust spotlight radius (simplified)."""
        from PyQt6.QtWidgets import QInputDialog

        current = self.focus_overlay.spotlight_radius
        radius, ok = QInputDialog.getInt(
            self, "Spotlight Radius",
            "Enter spotlight radius (50-1000 pixels):",
            current, 50, 1000, 10
        )

        if ok:
            self.focus_overlay.set_spotlight_radius(radius)
            self.statusBar().showMessage(f"Spotlight radius set to {radius}px", 3000)

    def _adjust_overlay_opacity(self):
        """Adjust overlay opacity (simplified)."""
        from PyQt6.QtWidgets import QInputDialog

        current = int(self.focus_overlay.overlay_opacity / 255 * 100)
        opacity, ok = QInputDialog.getInt(
            self, "Overlay Opacity",
            "Enter dimming opacity (0-100%):",
            current, 0, 100, 5
        )

        if ok:
            self.focus_overlay.set_opacity(opacity / 100)
            self.statusBar().showMessage(f"Overlay opacity set to {opacity}%", 3000)

    def _launch_pretest(self):
        """Launch a pre-test challenge dialog."""
        result = show_pretest(parent=self)
        if result:
            QMessageBox.information(
                self,
                "Brain Activated!",
                "✓ Pre-test completed!\n\n"
                "Your brain is now in a heightened state of alertness.\n"
                "This is the PERFECT time to study challenging material!"
            )

    def _log_drill_result(self, success, time_taken):
        """Log a drill result to the database."""
        question_id = "math_drill"  # Can be made more specific
        difficulty = self.drill_widget.difficulty_engine.get_current_time_limit()

        self.learning_db.log_attempt(
            question_id=question_id,
            success=success,
            time_taken=time_taken,
            difficulty_level=difficulty
        )

        # Update status bar
        status = "✓ Correct!" if success else "✗ Wrong"
        self.statusBar().showMessage(f"{status} - Logged to database", 3000)

    def _load_review_items(self):
        """Load today's high-error items for review."""
        high_errors = self.learning_db.get_high_error_items(limit=5)
        stats = self.learning_db.get_today_stats()

        # Update review text
        if high_errors:
            review_text = "📌 High-Error Items (Review Before Sleep):\n\n"
            for i, (question_id, error_count) in enumerate(high_errors, 1):
                review_text += f"{i}. {question_id} - {error_count} errors\n"
        else:
            review_text = "✓ No high-error items yet!\n\nComplete some practice drills first."

        self.review_text.setText(review_text)

        # Update stats
        stats_text = (
            f"📊 Today's Session:\n\n"
            f"Total Attempts: {stats['total_attempts']}\n"
            f"Correct: {stats['correct_attempts']}\n"
            f"Success Rate: {stats['success_rate']:.1%}\n"
            f"Avg Time: {stats['average_time']:.1f}s"
        )
        self.stats_label.setText(stats_text)

    def closeEvent(self, event):
        """Cleanup on application close."""
        self.audio_control.cleanup()
        self.learning_db.close()
        event.accept()


def main():
    """Main entry point for the application."""
    app = QApplication(sys.argv)

    # Set application metadata
    app.setApplicationName("Neuro-Learning Hub")
    app.setOrganizationName("Neuro-Learning Research")

    # Create and show main window
    window = NeuroLearningHub()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
