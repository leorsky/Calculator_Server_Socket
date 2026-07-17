import re
import socket

HOST = 'localhost'
PORT = 8000

def calculator(op: str, a: int | float, b: int | float) -> str:
    match op:
        case '+':
            return str(a+b)
        case '-':
            return str(a-b)
        case '*':
            return str(a*b)
        case '/':
            if b == 0:
                return "Division by zero"
            else:
                return str(a/b)
        case _:
            return 'Unknown operation'

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print(f'The server has started: {HOST}:{PORT}')

while True:
    client_socket, addr = server.accept()

    print(f'Client connected: {addr}')

    while True:
        try:
            request = client_socket.recv(1024).decode()

            if not request:
                print('Client disconnected')
                break

            if re.match(r'^.\s*\d+\s*\d+$', request):
                op, a, b = request.split()

                client_socket.sendall(calculator(op, float(a), float(b)).encode())

            elif request == 'bye':
                client_socket.sendall(b'Goodbye!')
                break
            else:
                client_socket.sendall(b'Unknown operation')
        except ConnectionResetError:
            print('Client disconnected')
            break

    client_socket.close()

