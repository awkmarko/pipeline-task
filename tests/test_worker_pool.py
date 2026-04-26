from src.workers.worker_pool import WorkerPool


class _ProcessableItem:
    def __init__(self):
        self.processed = False

    def process(self):
        self.processed = True


def test_worker_pool_submit():
    pool = WorkerPool(workers=2)
    item = _ProcessableItem()
    pool.submit(item)
    pool.shutdown()

    assert item.processed
