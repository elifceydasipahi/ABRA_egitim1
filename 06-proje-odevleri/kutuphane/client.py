import zmq


class KutuphaneIstemci:

    def __init__(self):
        self.context = zmq.Context()
        self.socket = self.context.socket(zmq.REQ)

        self.socket.setsockopt(zmq.SNDTIMEO, 2000)
        self.socket.setsockopt(zmq.RCVTIMEO, 2000)
        self.socket.setsockopt(zmq.LINGER, 0)
        self.socket.setsockopt(zmq.IMMEDIATE, 1)

        self.socket.connect("tcp://127.0.0.1:5555")

    def istek_gonder(self, istek):
        self.socket.send_json(istek)
        return self.socket.recv_json()

    def kapat(self):
        self.socket.close()
        self.context.term()
        