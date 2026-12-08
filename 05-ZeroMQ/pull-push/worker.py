import zmq

context = zmq.Context()

socket = context.socket(zmq.PULL)

def run_worker():
    socket.connect("tcp://127.0.0.1:9000")

    print("Producer'a bağlanma başlatıldı...")

    while True:
        mesaj = socket.recv_string()
        print(f"Gelen Mesaj: {mesaj}")

run_worker()