"""
Adaptive Learning Algorithm
Implements "Hyper Deep Practice" targeting 70% success rate
for optimal myelination and skill development.
"""

from collections import deque
from typing import Optional, Dict, Any
import json
import sqlite3
from datetime import datetime
from pathlib import Path


class AdaptiveDifficultyEngine:
    """
    Maintains optimal learning difficulty by tracking performance
    and adjusting time limits or question complexity.
    """

    def __init__(
        self,
        target_success_rate: float = 0.70,
        history_size: int = 10,
        min_time_limit: float = 3.0,
        max_time_limit: float = 30.0
    ):
        """
        Initialize the adaptive difficulty engine.

        Args:
            target_success_rate: Optimal success rate (default 70%)
            history_size: Number of recent attempts to track
            min_time_limit: Minimum time limit in seconds
            max_time_limit: Maximum time limit in seconds
        """
        self.target_success_rate = target_success_rate
        self.history = deque(maxlen=history_size)
        self.min_time_limit = min_time_limit
        self.max_time_limit = max_time_limit
        self.current_time_limit = (min_time_limit + max_time_limit) / 2
        self.total_attempts = 0
        self.total_correct = 0

    def record_result(self, success: bool, time_taken: Optional[float] = None):
        """
        Record a learning attempt result.

        Args:
            success: Whether the attempt was successful
            time_taken: Time taken for the attempt (optional)
        """
        self.history.append(success)
        self.total_attempts += 1
        if success:
            self.total_correct += 1

        # Adjust difficulty based on recent performance
        self._adjust_difficulty()

    def _adjust_difficulty(self):
        """
        Adjust time limit based on recent success rate.
        If success rate > target: make harder (reduce time)
        If success rate < target: make easier (increase time)
        """
        if len(self.history) < 3:  # Need minimum data
            return

        current_rate = self.get_recent_success_rate()
        adjustment_factor = 1.0

        # Calculate adjustment based on deviation from target
        deviation = current_rate - self.target_success_rate

        if deviation > 0.15:  # Too easy (>85% success)
            adjustment_factor = 0.85  # Reduce time by 15%
        elif deviation > 0.05:  # Slightly too easy (>75%)
            adjustment_factor = 0.95  # Reduce time by 5%
        elif deviation < -0.15:  # Too hard (<55% success)
            adjustment_factor = 1.20  # Increase time by 20%
        elif deviation < -0.05:  # Slightly too hard (<65%)
            adjustment_factor = 1.10  # Increase time by 10%

        # Apply adjustment
        self.current_time_limit *= adjustment_factor
        self.current_time_limit = max(
            self.min_time_limit,
            min(self.max_time_limit, self.current_time_limit)
        )

    def get_recent_success_rate(self) -> float:
        """
        Calculate success rate from recent history.

        Returns:
            Success rate as a float (0.0-1.0)
        """
        if not self.history:
            return 0.5  # Default to 50% if no data

        return sum(self.history) / len(self.history)

    def get_overall_success_rate(self) -> float:
        """
        Calculate overall success rate.

        Returns:
            Overall success rate as a float (0.0-1.0)
        """
        if self.total_attempts == 0:
            return 0.0

        return self.total_correct / self.total_attempts

    def get_current_time_limit(self) -> float:
        """
        Get the current recommended time limit.

        Returns:
            Time limit in seconds
        """
        return self.current_time_limit

    def get_difficulty_status(self) -> Dict[str, Any]:
        """
        Get a comprehensive status report.

        Returns:
            Dictionary with difficulty metrics
        """
        recent_rate = self.get_recent_success_rate()
        overall_rate = self.get_overall_success_rate()

        # Determine status
        if recent_rate > self.target_success_rate + 0.15:
            status = "TOO_EASY"
        elif recent_rate > self.target_success_rate + 0.05:
            status = "SLIGHTLY_EASY"
        elif recent_rate < self.target_success_rate - 0.15:
            status = "TOO_HARD"
        elif recent_rate < self.target_success_rate - 0.05:
            status = "SLIGHTLY_HARD"
        else:
            status = "OPTIMAL"

        return {
            "status": status,
            "recent_success_rate": recent_rate,
            "overall_success_rate": overall_rate,
            "current_time_limit": self.current_time_limit,
            "total_attempts": self.total_attempts,
            "recent_history": list(self.history)
        }

    def reset(self):
        """Reset all statistics and history."""
        self.history.clear()
        self.total_attempts = 0
        self.total_correct = 0
        self.current_time_limit = (self.min_time_limit + self.max_time_limit) / 2


class LearningSessionDB:
    """
    SQLite database for storing learning session data.
    Tracks errors and performance over time.
    """

    def __init__(self, db_path: str = "learning_data.db"):
        """
        Initialize the database connection.

        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = Path(db_path)
        self.conn = sqlite3.connect(str(self.db_path))
        self._create_tables()

    def _create_tables(self):
        """Create necessary database tables."""
        cursor = self.conn.cursor()

        # Session attempts table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                question_id TEXT NOT NULL,
                success INTEGER NOT NULL,
                time_taken REAL,
                difficulty_level REAL,
                date TEXT NOT NULL
            )
        """)

        # Error tracking table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS errors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                question_id TEXT NOT NULL,
                error_count INTEGER DEFAULT 1,
                last_seen TEXT NOT NULL,
                date TEXT NOT NULL
            )
        """)

        self.conn.commit()

    def log_attempt(
        self,
        question_id: str,
        success: bool,
        time_taken: Optional[float] = None,
        difficulty_level: Optional[float] = None
    ):
        """
        Log a learning attempt.

        Args:
            question_id: Identifier for the question/drill
            success: Whether the attempt was successful
            time_taken: Time taken in seconds
            difficulty_level: Current difficulty level
        """
        cursor = self.conn.cursor()
        now = datetime.now()
        timestamp = now.isoformat()
        date = now.strftime("%Y-%m-%d")

        cursor.execute("""
            INSERT INTO attempts (timestamp, question_id, success, time_taken, difficulty_level, date)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (timestamp, question_id, int(success), time_taken, difficulty_level, date))

        # If failed, update error tracking
        if not success:
            cursor.execute("""
                INSERT INTO errors (timestamp, question_id, error_count, last_seen, date)
                VALUES (?, ?, 1, ?, ?)
                ON CONFLICT(question_id) DO UPDATE SET
                    error_count = error_count + 1,
                    last_seen = excluded.last_seen
            """, (timestamp, question_id, timestamp, date))

        self.conn.commit()

    def get_high_error_items(self, limit: int = 5) -> list:
        """
        Get items with the highest error count for review.

        Args:
            limit: Maximum number of items to return

        Returns:
            List of (question_id, error_count) tuples
        """
        cursor = self.conn.cursor()
        today = datetime.now().strftime("%Y-%m-%d")

        cursor.execute("""
            SELECT question_id, error_count
            FROM errors
            WHERE date = ?
            ORDER BY error_count DESC
            LIMIT ?
        """, (today, limit))

        return cursor.fetchall()

    def get_today_stats(self) -> Dict[str, Any]:
        """
        Get statistics for today's session.

        Returns:
            Dictionary with session statistics
        """
        cursor = self.conn.cursor()
        today = datetime.now().strftime("%Y-%m-%d")

        cursor.execute("""
            SELECT
                COUNT(*) as total,
                SUM(success) as correct,
                AVG(time_taken) as avg_time
            FROM attempts
            WHERE date = ?
        """, (today,))

        row = cursor.fetchone()
        total, correct, avg_time = row if row else (0, 0, 0.0)

        return {
            "total_attempts": total or 0,
            "correct_attempts": correct or 0,
            "success_rate": (correct / total) if total > 0 else 0.0,
            "average_time": avg_time or 0.0
        }

    def close(self):
        """Close the database connection."""
        self.conn.close()


if __name__ == "__main__":
    # Demo the adaptive difficulty engine
    print("=== Adaptive Difficulty Engine Demo ===\n")

    engine = AdaptiveDifficultyEngine()

    # Simulate learning session
    test_results = [True, False, True, True, False, True, True, True, True, True]

    for i, result in enumerate(test_results, 1):
        engine.record_result(result)
        status = engine.get_difficulty_status()

        print(f"Attempt {i}: {'✓' if result else '✗'}")
        print(f"  Recent Success Rate: {status['recent_success_rate']:.1%}")
        print(f"  Current Time Limit: {status['current_time_limit']:.1f}s")
        print(f"  Status: {status['status']}")
        print()

    print("=== Final Status ===")
    final_status = engine.get_difficulty_status()
    for key, value in final_status.items():
        if key != 'recent_history':
            print(f"{key}: {value}")
