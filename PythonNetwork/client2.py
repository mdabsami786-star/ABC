import socket

host_name=socket.gethostname()
port=12345
client2_socket=socket.socket()
client2_socket.connect((host_name,port))
username=input("Enter your username: ")
passwd=input("Enter your password: ")
msg=username+","+passwd
client2_socket.send(msg.encode())

reply=client2_socket.recv(1024)
print(reply.decode())