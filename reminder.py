"""
Reminder System Module

Handles setting reminders that trigger after a specified duration.
Uses threading to run reminders in the background without blocking.
"""

import threading
import time
import logging
from datetime import datetime, timedelta
from typing import Dict, Optional, Callable
from dataclasses import dataclass
from config import (
    MAX_REMINDERS,
    DEBUG_MODE,
    ENABLE_LOGGING,
    ENABLE_REMINDERS
)

# Configure logging
if ENABLE_LOGGING:
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
logger = logging.getLogger(__name__)


@dataclass
class Reminder:
    """Data class representing a reminder."""
    reminder_id: int
    message: str
    trigger_time: datetime
    callback: Optional[Callable] = None
    active: bool = True


class ReminderSystem:
    """Manages background reminders with threading."""

    def __init__(self, callback: Optional[Callable] = None):
        """
        Initialize the reminder system.

        Args:
            callback (Optional[Callable]): Function to call when reminder triggers
        """
        self.reminders: Dict[int, Reminder] = {}
        self.reminder_threads: Dict[int, threading.Thread] = {}
        self.callback = callback
        self.next_id = 1
        self.lock = threading.Lock()

        if DEBUG_MODE:
            logger.info("Reminder System initialized")

    def set_reminder(
        self,
        message: str,
        seconds: int,
        callback: Optional[Callable] = None
    ) -> Optional[int]:
        """
        Set a reminder to trigger after N seconds.

        Args:
            message (str): The reminder message
            seconds (int): Seconds until reminder triggers
            callback (Optional[Callable]): Optional callback function

        Returns:
            Optional[int]: Reminder ID, or None if max reminders reached
        """
        if not ENABLE_REMINDERS:
            logger.warning("Reminders feature is disabled")
            return None

        with self.lock:
            # Check max reminders limit
            if len(self.reminders) >= MAX_REMINDERS:
                logger.warning(f"Maximum reminders ({MAX_REMINDERS}) reached")
                return None

            # Create reminder
            reminder_id = self.next_id
            self.next_id += 1

            trigger_time = datetime.now() + timedelta(seconds=seconds)
            reminder = Reminder(
                reminder_id=reminder_id,
                message=message,
                trigger_time=trigger_time,
                callback=callback or self.callback
            )

            self.reminders[reminder_id] = reminder

            # Start background thread for reminder
            thread = threading.Thread(
                target=self._reminder_thread,
                args=(reminder_id, seconds),
                daemon=True
            )
            self.reminder_threads[reminder_id] = thread
            thread.start()

            logger.info(
                f"Reminder {reminder_id} set for {seconds}s: '{message}'"
            )
            return reminder_id

    def _reminder_thread(self, reminder_id: int, seconds: int) -> None:
        """
        Background thread that triggers a reminder after N seconds.

        Args:
            reminder_id (int): ID of the reminder
            seconds (int): Seconds to wait
        """
        try:
            # Wait for the specified duration
            time.sleep(seconds)

            with self.lock:
                if reminder_id not in self.reminders:
                    return

                reminder = self.reminders[reminder_id]

                if reminder.active:
                    # Trigger the reminder
                    if reminder.callback:
                        reminder.callback(reminder.message)
                    else:
                        logger.info(f"REMINDER: {reminder.message}")

                    # Clean up
                    del self.reminders[reminder_id]
                    if reminder_id in self.reminder_threads:
                        del self.reminder_threads[reminder_id]

        except Exception as e:
            logger.error(f"Error in reminder thread: {e}")

    def cancel_reminder(self, reminder_id: int) -> bool:
        """
        Cancel an active reminder.

        Args:
            reminder_id (int): ID of reminder to cancel

        Returns:
            bool: True if cancelled, False if not found
        """
        with self.lock:
            if reminder_id in self.reminders:
                self.reminders[reminder_id].active = False
                del self.reminders[reminder_id]
                logger.info(f"Reminder {reminder_id} cancelled")
                return True

        return False

    def get_active_reminders(self) -> list:
        """
        Get list of all active reminders.

        Returns:
            list: List of active reminder objects
        """
        with self.lock:
            return list(self.reminders.values())

    def get_reminder_info(self, reminder_id: int) -> Optional[Dict]:
        """
        Get information about a specific reminder.

        Args:
            reminder_id (int): ID of the reminder

        Returns:
            Optional[Dict]: Reminder info or None if not found
        """
        with self.lock:
            if reminder_id in self.reminders:
                reminder = self.reminders[reminder_id]
                time_left = (reminder.trigger_time - datetime.now()).total_seconds()
                return {
                    'id': reminder.reminder_id,
                    'message': reminder.message,
                    'trigger_time': reminder.trigger_time.isoformat(),
                    'seconds_remaining': max(0, int(time_left))
                }

        return None

    def cancel_all_reminders(self) -> int:
        """
        Cancel all active reminders.

        Returns:
            int: Number of reminders cancelled
        """
        with self.lock:
            count = len(self.reminders)
            for reminder_id in list(self.reminders.keys()):
                self.reminders[reminder_id].active = False
                del self.reminders[reminder_id]

            logger.info(f"Cancelled all {count} active reminders")
            return count

    def set_default_callback(self, callback: Callable) -> None:
        """
        Set the default callback function for reminders.

        Args:
            callback (Callable): Function to call when reminder triggers
        """
        self.callback = callback
        logger.info("Default reminder callback set")


def create_reminder_system(callback: Optional[Callable] = None) -> ReminderSystem:
    """
    Factory function to create a reminder system instance.

    Args:
        callback (Optional[Callable]): Default callback function

    Returns:
        ReminderSystem: Configured reminder system instance
    """
    return ReminderSystem(callback)
