import socket

host_name=socket.gethostname()
port=12345
client1_socket=socket.socket()
client1_socket.connect((host_name,port))
num1=input("Enter first number: ")
num2=input("Enter second number: ")
operator=input("Enter operator (+,-,*,/): ")
msg=num1 + " " +operator+ " " + num2
client1_socket.send(msg.encode())

reply=client1_socket.recv(1024)
print("The result is ",reply.decode())

client1_socket.close