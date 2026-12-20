import socket
users = {"ali": "1234", "sara": "abcd"}

host_name=socket.gethostname()
port=12345
server2_socket=socket.socket()
server2_socket.bind((host_name,port))
conn, addr=server2_socket.accept()
print("the connection was established with: ",str(addr))

while True:
    data=conn.recv(1024)
    if not data:
        break
    for i in range(3):
        username,passwd=data.split(",")
        for name,password in users.items():
            if username=="name" and passwd=="password":
                reply="ACCESS GRANTED"
                break
            else:
                reply="ACCESS DENIED"
                print("ATTEMPTS LEFT: ",2-i)
    conn.send(reply.encode())
    print("Login attempt from :", addr,port)
    
    