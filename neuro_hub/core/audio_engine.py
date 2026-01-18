"""
Binaural Beat Audio Engine
Generates 40Hz Gamma Waves for concentration enhancement
Left: 440Hz, Right: 480Hz → 40Hz binaural beat
"""

import numpy as np
import sounddevice as sd
from typing import Optional


class BinauralBeatEngine:
    """
    Real-time binaural beat generator using sounddevice.
    Runs in a separate thread to prevent UI blocking.
    """

    def __init__(
        self,
        left_freq: float = 440.0,
        right_freq: float = 480.0,
        sample_rate: int = 44100,
        amplitude: float = 0.3
    ):
        """
        Initialize the binaural beat engine.

        Args:
            left_freq: Frequency for left channel (Hz)
            right_freq: Frequency for right channel (Hz)
            sample_rate: Audio sample rate
            amplitude: Volume level (0.0 to 1.0)
        """
        self.left_freq = left_freq
        self.right_freq = right_freq
        self.sample_rate = sample_rate
        self.amplitude = amplitude
        self.stream: Optional[sd.OutputStream] = None
        self.is_playing = False
        self.phase = 0.0  # Phase accumulator for continuous playback

    def _generate_audio_callback(self, outdata, frames, time_info, status):
        """
        Callback function for sounddevice stream.
        Generates audio data on-the-fly.
        """
        if status:
            print(f"Audio callback status: {status}")

        # Generate time array for this chunk
        t = (np.arange(frames) + self.phase) / self.sample_rate

        # Generate sine waves for left and right channels
        left_channel = self.amplitude * np.sin(2 * np.pi * self.left_freq * t)
        right_channel = self.amplitude * np.sin(2 * np.pi * self.right_freq * t)

        # Combine into stereo output
        outdata[:, 0] = left_channel
        outdata[:, 1] = right_channel

        # Update phase for continuity
        self.phase += frames

    def start(self):
        """Start playing the binaural beat."""
        if self.is_playing:
            return

        try:
            self.stream = sd.OutputStream(
                samplerate=self.sample_rate,
                channels=2,
                callback=self._generate_audio_callback,
                blocksize=2048
            )
            self.stream.start()
            self.is_playing = True
            print(f"🎵 Binaural beat started: {self.left_freq}Hz (L) | {self.right_freq}Hz (R) → {self.right_freq - self.left_freq}Hz beat")
        except Exception as e:
            print(f"Error starting audio stream: {e}")
            self.is_playing = False

    def stop(self):
        """Stop playing the binaural beat."""
        if not self.is_playing or self.stream is None:
            return

        try:
            self.stream.stop()
            self.stream.close()
            self.stream = None
            self.is_playing = False
            self.phase = 0.0  # Reset phase
            print("🔇 Binaural beat stopped")
        except Exception as e:
            print(f"Error stopping audio stream: {e}")

    def set_amplitude(self, amplitude: float):
        """
        Adjust the volume.

        Args:
            amplitude: Volume level (0.0 to 1.0)
        """
        self.amplitude = max(0.0, min(1.0, amplitude))

    def set_frequencies(self, left_freq: float, right_freq: float):
        """
        Change the binaural beat frequencies.

        Args:
            left_freq: New frequency for left channel
            right_freq: New frequency for right channel
        """
        self.left_freq = left_freq
        self.right_freq = right_freq

        if self.is_playing:
            print(f"🔄 Frequencies updated: {left_freq}Hz (L) | {right_freq}Hz (R) → {right_freq - left_freq}Hz beat")

    def __del__(self):
        """Cleanup when object is destroyed."""
        self.stop()


# Preset configurations for different brain states
PRESETS = {
    "gamma_40hz": {"left": 440.0, "right": 480.0, "name": "Focus (40Hz Gamma)"},
    "beta_20hz": {"left": 440.0, "right": 460.0, "name": "Active Thinking (20Hz Beta)"},
    "alpha_10hz": {"left": 440.0, "right": 450.0, "name": "Relaxed Focus (10Hz Alpha)"},
    "theta_6hz": {"left": 440.0, "right": 446.0, "name": "Deep Learning (6Hz Theta)"},
    "delta_3hz": {"left": 440.0, "right": 443.0, "name": "Sleep Aid (3Hz Delta)"},
}


if __name__ == "__main__":
    # Test the engine
    import time

    print("Testing Binaural Beat Engine...")
    engine = BinauralBeatEngine()

    engine.start()
    print("Playing 40Hz gamma wave for 5 seconds...")
    time.sleep(5)

    engine.stop()
    print("Test complete!")
