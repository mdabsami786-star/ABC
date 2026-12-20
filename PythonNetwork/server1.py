import socket

host_name=socket.gethostname()
server1_socket=socket.socket()
port=12345
server1_socket.bind((host_name,port))
server1_socket.listen()
conn, addr=server1_socket.accept()
print("connection was successfully  established on: ",str(addr))

while True:
    data=conn.recv(1024)
    if not data:
        break
    print("Received: ",data.decode())
    reply=data.decode()
    part=reply.split()

    num1=float(part[0])
    operator=part[1]
    num2 = float(part[2])
    try:
        if operator=="+":
            result=num1 + num2
        elif operator=="-":
            result=num1-num2
        elif operator=="*":
            result=num1*num2
        elif operator=="/":
            result=num1/num2
        else:
            print("Please Enter A valid operator")
    except ZeroDivisionError:
        print("ERROR: division by zero")
    msg1=str(result)        
    conn.send(msg1.encode())

    conn.close()
    server1_socket.close()
