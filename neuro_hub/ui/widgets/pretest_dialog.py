"""
Pre-Test Dialog Widget
Implements "Pre-Test & Error Hack" - forces user to attempt
a question before accessing content, triggering norepinephrine.
"""

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QLineEdit, QTextEdit
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
import random


class PreTestDialog(QDialog):
    """
    Blocking dialog that requires user to attempt a question
    before accessing learning content. Cannot be closed until attempted.
    """

    def __init__(self, question_text=None, parent=None):
        super().__init__(parent)
        self.question_text = question_text
        self.user_attempted = False
        self.user_answer = ""

        self._setup_ui()
        self._generate_question()

        # Make dialog modal and prevent closing
        self.setModal(True)
        self.setWindowFlags(
            Qt.WindowType.Dialog |
            Qt.WindowType.CustomizeWindowHint |
            Qt.WindowType.WindowTitleHint
        )

    def _setup_ui(self):
        """Setup the pre-test UI."""
        self.setMinimumWidth(500)
        self.setMinimumHeight(350)
        self.setWindowTitle("Pre-Test Challenge")

        layout = QVBoxLayout(self)
        layout.setSpacing(20)

        # Alert header
        header = QLabel("⚡ ATTENTION TRIGGER")
        header.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        header.setStyleSheet("color: #ff4444; background: #330000; padding: 10px;")
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(header)

        # Instructions
        instructions = QLabel(
            "Before accessing this content, you MUST attempt this question.\n"
            "Don't worry about being correct - the goal is to ACTIVATE your brain!"
        )
        instructions.setWordWrap(True)
        instructions.setFont(QFont("Arial", 10))
        instructions.setStyleSheet("color: #ffaa00; padding: 10px;")
        layout.addWidget(instructions)

        # Question display
        self.question_display = QTextEdit()
        self.question_display.setReadOnly(True)
        self.question_display.setFont(QFont("Arial", 12))
        self.question_display.setMaximumHeight(120)
        self.question_display.setStyleSheet(
            "background: #1a1a1a; color: white; border: 2px solid #444; padding: 10px;"
        )
        layout.addWidget(self.question_display)

        # Answer input
        answer_label = QLabel("Your Answer:")
        answer_label.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        layout.addWidget(answer_label)

        self.answer_input = QLineEdit()
        self.answer_input.setPlaceholderText("Type your answer here...")
        self.answer_input.setFont(QFont("Arial", 12))
        self.answer_input.returnPressed.connect(self._submit_attempt)
        layout.addWidget(self.answer_input)

        # Feedback area
        self.feedback_label = QLabel("")
        self.feedback_label.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        self.feedback_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.feedback_label.setMinimumHeight(40)
        layout.addWidget(self.feedback_label)

        # Submit button
        button_layout = QHBoxLayout()
        button_layout.addStretch()

        self.submit_btn = QPushButton("🎯 Submit Attempt")
        self.submit_btn.setMinimumWidth(200)
        self.submit_btn.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        self.submit_btn.clicked.connect(self._submit_attempt)
        self.submit_btn.setStyleSheet("""
            QPushButton {
                background: #0066cc;
                color: white;
                padding: 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background: #0088ff;
            }
            QPushButton:disabled {
                background: #444;
                color: #888;
            }
        """)
        button_layout.addWidget(self.submit_btn)

        button_layout.addStretch()
        layout.addLayout(button_layout)

        layout.addStretch()

    def _generate_question(self):
        """Generate a challenging question."""
        if self.question_text:
            self.question_display.setText(self.question_text)
            return

        # Generate a challenging math/logic question
        question_types = [
            self._generate_mental_math,
            self._generate_pattern_question,
            self._generate_word_problem
        ]

        selected_generator = random.choice(question_types)
        question, answer = selected_generator()

        self.correct_answer = str(answer)
        self.question_display.setText(question)

    def _generate_mental_math(self):
        """Generate a mental math question."""
        a = random.randint(15, 95)
        b = random.randint(15, 95)
        c = random.randint(5, 15)

        question = f"Calculate quickly:\n({a} + {b}) - {c} = ?"
        answer = (a + b) - c

        return question, answer

    def _generate_pattern_question(self):
        """Generate a pattern recognition question."""
        start = random.randint(2, 10)
        step = random.randint(3, 7)

        sequence = [start + i * step for i in range(4)]
        answer = start + 4 * step

        question = f"What's the next number in this sequence?\n{', '.join(map(str, sequence))}, ?"
        return question, answer

    def _generate_word_problem(self):
        """Generate a word problem."""
        price = random.randint(50, 200)
        discount = random.choice([10, 15, 20, 25])

        question = (
            f"A product costs ${price}.\n"
            f"If there's a {discount}% discount, what's the final price?"
        )
        answer = int(price * (1 - discount / 100))

        return question, answer

    def _submit_attempt(self):
        """Process the user's attempt."""
        if self.user_attempted:
            return

        self.user_answer = self.answer_input.text().strip()

        if not self.user_answer:
            self.feedback_label.setText("⚠️ Please enter an answer!")
            self.feedback_label.setStyleSheet("color: #ffaa00;")
            return

        self.user_attempted = True

        # Check if correct
        is_correct = (self.user_answer == self.correct_answer)

        if is_correct:
            self.feedback_label.setText(
                "✓ CORRECT! Your brain is now primed for learning!"
            )
            self.feedback_label.setStyleSheet("color: #44ff44;")
        else:
            self.feedback_label.setText(
                f"✗ WRONG! (Answer: {self.correct_answer})\n"
                "But that's PERFECT! Your brain is now hyper-alert and ready to learn!"
            )
            self.feedback_label.setStyleSheet("color: #ff4444;")

        # Disable input
        self.answer_input.setEnabled(False)
        self.submit_btn.setText("✓ Continue to Content")
        self.submit_btn.clicked.disconnect()
        self.submit_btn.clicked.connect(self.accept)

    def closeEvent(self, event):
        """Prevent closing without attempting."""
        if not self.user_attempted:
            event.ignore()
            self.feedback_label.setText("⚠️ You must attempt the question first!")
            self.feedback_label.setStyleSheet("color: #ff4444;")
        else:
            event.accept()

    def exec(self):
        """Execute the dialog and return whether user attempted."""
        result = super().exec()
        return self.user_attempted


def show_pretest(question_text=None, parent=None):
    """
    Convenience function to show a pre-test dialog.

    Args:
        question_text: Custom question text (optional)
        parent: Parent widget

    Returns:
        True if user attempted, False otherwise
    """
    dialog = PreTestDialog(question_text, parent)
    return dialog.exec()
