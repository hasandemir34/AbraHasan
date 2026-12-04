import zmq
import signal
import json

signal.signal(signal.SIGINT,signal.SIG_DFL)#kapama için

context=zmq.Context()
socket=context.socket(zmq.REP)
socket.bind("tcp://127.0.0.1:5555")
print("sunucu hazır")


while True:
    gelen=socket.recv_json()

    islem=gelen["islem"]

    if islem=="odunc_al":
        print("ödğnç al isteği geldi")
    socket.send_string("al cano")

