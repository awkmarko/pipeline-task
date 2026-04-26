import time
import random
import threading
from datetime import datetime
from .message import Message


class MessageSource:
    def __init__(self, manager):
        self.manager = manager
        self._thread = None

    def start(self, count=20):
        self._thread = threading.Thread(target=self._run, args=(count,), daemon=True)
        self._thread.start()

    def join(self):
        if self._thread:
            self._thread.join()

    def _run(self, count):
        for i in range(count):
            msg = Message(
                payload=f"message-{i}",
                timestamp=datetime.utcnow()
            )
            self.manager.on_message(msg)

            # Poisson ~10 messages per minute
            time.sleep(random.expovariate(1 / 6))
