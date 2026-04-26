import threading
from datetime import datetime
from src.messaging.batch_manager import MiniBatchManager
from src.messaging.message import Message
from src.workers.worker_pool import WorkerPool
import time


def test_batch_is_closed():
    pool = WorkerPool()
    manager = MiniBatchManager(1, pool)

    manager.on_message(Message("a", datetime.utcnow()))
    time.sleep(1.5)

    assert manager.current_batch is None
    pool.shutdown()


def test_concurrent_messages_are_thread_safe():
    pool = WorkerPool()
    manager = MiniBatchManager(2, pool)

    errors = []

    def send_messages(n):
        try:
            for i in range(n):
                manager.on_message(Message(f"msg-{i}", datetime.utcnow()))
        except Exception as e:
            errors.append(e)

    threads = [threading.Thread(target=send_messages, args=(10,)) for _ in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    assert not errors, f"Thread safety errors: {errors}"

    time.sleep(2.5)
    assert manager.current_batch is None
    pool.shutdown()
