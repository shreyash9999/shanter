from queue import Queue


class ResponseManager:
    def __init__(self):
        self._queue = Queue()

    def put(self, packet):
        self._queue.put(packet)

    def wait(self):
        return self._queue.get()