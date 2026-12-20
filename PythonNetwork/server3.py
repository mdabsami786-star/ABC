import socket

server_socket=socket.socket()
server_socket.bind(("127.0.0.1",45000))
server_socket.listen()
conn, addr=server_socket.accept()

while True:
    data=conn.recv(1024)
    if not data:
        break
    reply=data.decode()
    print(reply)
    mssg="Server Ready"
    conn.send(mssg.encode())

conn.close()
server_socket.close()