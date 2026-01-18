"""
Drill/Flashcard Widget
Implements "Hyper Deep Practice" with adaptive difficulty.
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QLineEdit, QProgressBar, QTextEdit
)
from PyQt6.QtCore import Qt, QTimer, pyqtSignal
from PyQt6.QtGui import QFont
from ...core.learning_algo import AdaptiveDifficultyEngine
import random


class DrillWidget(QWidget):
    """
    Flashcard/drill practice widget with adaptive time limits.
    Maintains 70% success rate for optimal learning.
    """

    result_recorded = pyqtSignal(bool, float)  # success, time_taken

    def __init__(self, parent=None):
        super().__init__(parent)
        self.difficulty_engine = AdaptiveDifficultyEngine()
        self.current_question = None
        self.start_time = 0
        self.time_remaining = 0

        self._setup_ui()

    def _setup_ui(self):
        """Setup the drill UI."""
        layout = QVBoxLayout(self)
        layout.setSpacing(15)

        # Header
        header_layout = QHBoxLayout()

        self.status_label = QLabel("Ready to Practice")
        self.status_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        header_layout.addWidget(self.status_label)

        header_layout.addStretch()

        self.difficulty_label = QLabel("Difficulty: Adaptive")
        self.difficulty_label.setStyleSheet("color: #00aaff;")
        header_layout.addWidget(self.difficulty_label)

        layout.addLayout(header_layout)

        # Progress bar (timer)
        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimum(0)
        self.progress_bar.setMaximum(100)
        self.progress_bar.setValue(100)
        self.progress_bar.setTextVisible(True)
        self.progress_bar.setFormat("Time: %v%")
        layout.addWidget(self.progress_bar)

        # Question display
        self.question_label = QTextEdit()
        self.question_label.setReadOnly(True)
        self.question_label.setMaximumHeight(150)
        self.question_label.setFont(QFont("Arial", 14))
        self.question_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.question_label.setText("Click 'New Question' to begin")
        layout.addWidget(self.question_label)

        # Answer input
        self.answer_input = QLineEdit()
        self.answer_input.setPlaceholderText("Enter your answer here...")
        self.answer_input.setFont(QFont("Arial", 12))
        self.answer_input.returnPressed.connect(self._submit_answer)
        layout.addWidget(self.answer_input)

        # Control buttons
        button_layout = QHBoxLayout()

        self.new_question_btn = QPushButton("📝 New Question")
        self.new_question_btn.clicked.connect(self._new_question)
        button_layout.addWidget(self.new_question_btn)

        self.submit_btn = QPushButton("✓ Submit")
        self.submit_btn.clicked.connect(self._submit_answer)
        self.submit_btn.setEnabled(False)
        button_layout.addWidget(self.submit_btn)

        self.skip_btn = QPushButton("⏭ Skip")
        self.skip_btn.clicked.connect(self._skip_question)
        self.skip_btn.setEnabled(False)
        button_layout.addWidget(self.skip_btn)

        layout.addLayout(button_layout)

        # Feedback area
        self.feedback_label = QLabel("")
        self.feedback_label.setFont(QFont("Arial", 11))
        self.feedback_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.feedback_label.setMinimumHeight(40)
        layout.addWidget(self.feedback_label)

        # Statistics
        stats_layout = QHBoxLayout()

        self.attempts_label = QLabel("Attempts: 0")
        stats_layout.addWidget(self.attempts_label)

        self.success_rate_label = QLabel("Success: 0%")
        stats_layout.addWidget(self.success_rate_label)

        self.time_limit_label = QLabel("Time Limit: 15.0s")
        stats_layout.addWidget(self.time_limit_label)

        layout.addLayout(stats_layout)

        # Timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._update_timer)

    def _new_question(self):
        """Generate a new practice question."""
        # Simple math question generator (can be extended)
        a = random.randint(10, 50)
        b = random.randint(10, 50)
        operation = random.choice(['+', '-', '*'])

        if operation == '+':
            question = f"{a} + {b} = ?"
            answer = a + b
        elif operation == '-':
            question = f"{a} - {b} = ?"
            answer = a - b
        else:  # multiplication
            a = random.randint(2, 12)
            b = random.randint(2, 12)
            question = f"{a} × {b} = ?"
            answer = a * b

        self.current_question = {
            "question": question,
            "answer": str(answer)
        }

        # Setup UI for new question
        self.question_label.setText(question)
        self.answer_input.clear()
        self.answer_input.setEnabled(True)
        self.answer_input.setFocus()
        self.submit_btn.setEnabled(True)
        self.skip_btn.setEnabled(True)
        self.new_question_btn.setEnabled(False)
        self.feedback_label.setText("")

        # Start timer
        time_limit = self.difficulty_engine.get_current_time_limit()
        self.time_remaining = int(time_limit * 10)  # Convert to deciseconds
        self.progress_bar.setValue(100)
        self.timer.start(100)  # Update every 100ms

        import time
        self.start_time = time.time()

    def _update_timer(self):
        """Update the countdown timer."""
        self.time_remaining -= 1

        if self.time_remaining <= 0:
            self.timer.stop()
            self._submit_answer(timeout=True)
            return

        # Update progress bar
        time_limit = self.difficulty_engine.get_current_time_limit()
        progress = int((self.time_remaining / (time_limit * 10)) * 100)
        self.progress_bar.setValue(progress)

        # Change color based on remaining time
        if progress < 30:
            self.progress_bar.setStyleSheet("QProgressBar::chunk { background-color: #ff4444; }")
        elif progress < 60:
            self.progress_bar.setStyleSheet("QProgressBar::chunk { background-color: #ffaa00; }")
        else:
            self.progress_bar.setStyleSheet("QProgressBar::chunk { background-color: #44ff44; }")

    def _submit_answer(self, timeout=False):
        """Submit and check the answer."""
        self.timer.stop()

        if self.current_question is None:
            return

        import time
        time_taken = time.time() - self.start_time

        if timeout:
            success = False
            self.feedback_label.setText("⏰ Time's up!")
            self.feedback_label.setStyleSheet("color: #ff4444; font-weight: bold;")
        else:
            user_answer = self.answer_input.text().strip()
            correct_answer = self.current_question["answer"]

            success = (user_answer == correct_answer)

            if success:
                self.feedback_label.setText(f"✓ Correct! ({time_taken:.1f}s)")
                self.feedback_label.setStyleSheet("color: #44ff44; font-weight: bold;")
            else:
                self.feedback_label.setText(f"✗ Wrong! Correct answer: {correct_answer}")
                self.feedback_label.setStyleSheet("color: #ff4444; font-weight: bold;")

        # Record result
        self.difficulty_engine.record_result(success, time_taken)
        self.result_recorded.emit(success, time_taken)

        # Update statistics
        self._update_stats()

        # Reset UI
        self.answer_input.setEnabled(False)
        self.submit_btn.setEnabled(False)
        self.skip_btn.setEnabled(False)
        self.new_question_btn.setEnabled(True)
        self.current_question = None

    def _skip_question(self):
        """Skip the current question (counts as failure)."""
        self.timer.stop()
        self.difficulty_engine.record_result(False)
        self.result_recorded.emit(False, 0)

        self.feedback_label.setText("⏭ Skipped")
        self.feedback_label.setStyleSheet("color: #ffaa00;")

        self._update_stats()

        # Reset UI
        self.answer_input.setEnabled(False)
        self.submit_btn.setEnabled(False)
        self.skip_btn.setEnabled(False)
        self.new_question_btn.setEnabled(True)
        self.current_question = None

    def _update_stats(self):
        """Update the statistics display."""
        status = self.difficulty_engine.get_difficulty_status()

        self.attempts_label.setText(f"Attempts: {status['total_attempts']}")
        self.success_rate_label.setText(
            f"Success: {status['recent_success_rate']:.0%}"
        )
        self.time_limit_label.setText(
            f"Time Limit: {status['current_time_limit']:.1f}s"
        )

        # Update difficulty label based on status
        difficulty_colors = {
            "TOO_EASY": "#44ff44",
            "SLIGHTLY_EASY": "#88ff88",
            "OPTIMAL": "#00aaff",
            "SLIGHTLY_HARD": "#ffaa00",
            "TOO_HARD": "#ff4444"
        }

        color = difficulty_colors.get(status['status'], "#00aaff")
        self.difficulty_label.setText(f"Difficulty: {status['status']}")
        self.difficulty_label.setStyleSheet(f"color: {color}; font-weight: bold;")
