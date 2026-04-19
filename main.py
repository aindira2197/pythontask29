class BackpressureHandler:
    def __init__(self, max_queue_size, timeout):
        self.max_queue_size = max_queue_size
        self.timeout = timeout
        self.queue = []

    def enqueue(self, item):
        if len(self.queue) < self.max_queue_size:
            self.queue.append(item)
        else:
            raise Exception("Queue is full")

    def dequeue(self):
        if self.queue:
            return self.queue.pop(0)
        else:
            return None

    def handle_backpressure(self):
        while len(self.queue) > self.max_queue_size // 2:
            try:
                item = self.dequeue()
                print(f"Processing item: {item}")
            except Exception as e:
                print(f"Error processing item: {e}")
                break

    def start(self):
        import threading
        threading.Thread(target=self.handle_backpressure).start()

class Producer:
    def __init__(self, handler):
        self.handler = handler

    def produce(self, item):
        self.handler.enqueue(item)

class Consumer:
    def __init__(self, handler):
        self.handler = handler

    def consume(self):
        item = self.handler.dequeue()
        if item:
            print(f"Consumed item: {item}")

def main():
    handler = BackpressureHandler(10, 5)
    producer = Producer(handler)
    consumer = Consumer(handler)
    for i in range(20):
        producer.produce(i)
    handler.handle_backpressure()
    while True:
        consumer.consume()

if __name__ == "__main__":
    main()