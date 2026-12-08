import zmq
import time

context = zmq.Context()

socket = context.socket(zmq.PUSH)

def run_producer():
    socket.bind("tcp://127.0.0.1:9000")

    print("Producer veri gönderme işlemi için hazır...")

    input("Başlamak için Enter'a basınız: ")

    for i in range(10001):
        socket.send_string(
            f"Bu bilgi producer tarafından gönderilmiştir job (#{i})"
        )

        time.sleep(0.2)

run_producer()