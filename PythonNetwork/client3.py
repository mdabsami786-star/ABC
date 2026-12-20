import socket

host_name=socket.gethostbyname()
port=12345
client_socket=socket.socket()
client_socket.connect((host_name,port))
reply=client_socket.recv(1024)
print(reply.decode())