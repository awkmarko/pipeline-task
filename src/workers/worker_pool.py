from concurrent.futures import ThreadPoolExecutor


class WorkerPool:
    def __init__(self, workers=10):
        self.executor = ThreadPoolExecutor(max_workers=workers)

    def submit(self, item):
        self.executor.submit(item.process)

    def shutdown(self):
        self.executor.shutdown(wait=True)
