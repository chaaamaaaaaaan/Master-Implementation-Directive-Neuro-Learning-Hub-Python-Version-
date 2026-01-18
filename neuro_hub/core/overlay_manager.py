"""
Focus Lens Overlay Manager
Creates a fullscreen semi-transparent overlay with a "flashlight" effect
that follows the mouse cursor, masking distractions.
"""

from PyQt6.QtWidgets import QWidget, QApplication
from PyQt6.QtCore import Qt, QPoint, QTimer
from PyQt6.QtGui import QPainter, QBrush, QColor, QRegion, QPainterPath
import sys


class FocusLensOverlay(QWidget):
    """
    Fullscreen transparent overlay with a circular "flashlight" effect
    that follows the mouse cursor, dimming everything else.
    """

    def __init__(self, spotlight_radius: int = 200, opacity: float = 0.7):
        """
        Initialize the focus lens overlay.

        Args:
            spotlight_radius: Radius of the transparent spotlight circle
            opacity: Opacity of the dimming overlay (0.0-1.0)
        """
        super().__init__()
        self.spotlight_radius = spotlight_radius
        self.overlay_opacity = int(opacity * 255)
        self.mouse_pos = QPoint(0, 0)
        self.is_active = False

        self._setup_window()

    def _setup_window(self):
        """Configure the overlay window properties."""
        # Make window frameless and always on top
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool  # Prevents taskbar icon
        )

        # Enable transparency
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        # Make sure the window doesn't steal focus
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)

        # Set window to fullscreen
        screen = QApplication.primaryScreen().geometry()
        self.setGeometry(screen)

        # Enable mouse tracking
        self.setMouseTracking(True)

    def paintEvent(self, event):
        """Paint the overlay with a transparent spotlight at mouse position."""
        if not self.is_active:
            return

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Create semi-transparent black overlay
        overlay_color = QColor(0, 0, 0, self.overlay_opacity)
        painter.fillRect(self.rect(), overlay_color)

        # Create transparent spotlight hole at mouse position
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Clear)
        painter.setBrush(QBrush(Qt.GlobalColor.transparent))
        painter.setPen(Qt.PenStyle.NoPen)

        # Draw circular spotlight
        painter.drawEllipse(
            self.mouse_pos,
            self.spotlight_radius,
            self.spotlight_radius
        )

    def mouseMoveEvent(self, event):
        """Update spotlight position when mouse moves."""
        self.mouse_pos = event.pos()
        self.update()  # Trigger repaint

    def keyPressEvent(self, event):
        """Allow ESC key to deactivate overlay."""
        if event.key() == Qt.Key.Key_Escape:
            self.deactivate()

    def activate(self):
        """Show and activate the focus lens overlay."""
        self.is_active = True
        self.showFullScreen()
        self.raise_()
        print("🔦 Focus Lens activated (Press ESC to exit)")

    def deactivate(self):
        """Hide and deactivate the focus lens overlay."""
        self.is_active = False
        self.hide()
        print("💡 Focus Lens deactivated")

    def toggle(self):
        """Toggle the overlay on/off."""
        if self.is_active:
            self.deactivate()
        else:
            self.activate()

    def set_spotlight_radius(self, radius: int):
        """
        Change the spotlight radius.

        Args:
            radius: New radius in pixels
        """
        self.spotlight_radius = max(50, min(1000, radius))
        if self.is_active:
            self.update()

    def set_opacity(self, opacity: float):
        """
        Change the overlay opacity.

        Args:
            opacity: Opacity value (0.0-1.0)
        """
        self.overlay_opacity = int(max(0.0, min(1.0, opacity)) * 255)
        if self.is_active:
            self.update()


class AdaptiveFocusOverlay(FocusLensOverlay):
    """
    Enhanced overlay with adaptive spotlight that pulses subtly
    to maintain attention without being distracting.
    """

    def __init__(self, spotlight_radius: int = 200, opacity: float = 0.7):
        super().__init__(spotlight_radius, opacity)
        self.base_radius = spotlight_radius
        self.pulse_offset = 0
        self.pulse_direction = 1

        # Setup pulse timer
        self.pulse_timer = QTimer(self)
        self.pulse_timer.timeout.connect(self._pulse_update)

    def activate(self):
        """Activate with pulsing effect."""
        super().activate()
        self.pulse_timer.start(50)  # Update every 50ms

    def deactivate(self):
        """Deactivate and stop pulsing."""
        self.pulse_timer.stop()
        self.pulse_offset = 0
        super().deactivate()

    def _pulse_update(self):
        """Subtle pulsing animation for the spotlight."""
        # Pulse between -10 and +10 pixels
        self.pulse_offset += self.pulse_direction * 0.5

        if self.pulse_offset > 10:
            self.pulse_direction = -1
        elif self.pulse_offset < -10:
            self.pulse_direction = 1

        self.spotlight_radius = int(self.base_radius + self.pulse_offset)
        self.update()


def demo():
    """Demo the focus lens overlay."""
    app = QApplication(sys.argv)

    # Create overlay
    overlay = AdaptiveFocusOverlay(spotlight_radius=250, opacity=0.8)

    # Activate after a short delay
    QTimer.singleShot(500, overlay.activate)

    # Auto-exit after 10 seconds for demo
    QTimer.singleShot(10000, app.quit)

    print("Focus Lens Demo - Move your mouse around!")
    print("Press ESC to exit early")

    sys.exit(app.exec())


if __name__ == "__main__":
    demo()
