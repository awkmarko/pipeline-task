import time


class MiniBatch:
    def __init__(self, start_time):
        self.start_time = start_time
        self.messages = []

    def add(self, message):
        self.messages.append(message)

    def process(self):
        # Simulacija obrade minibatch-a
        time.sleep(0.2)

    def __len__(self):
        return len(self.messages)
