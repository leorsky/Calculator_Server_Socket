import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
HOST = 'localhost'
PORT = 8000
client_socket.connect((HOST, PORT))

while True:
    try:
        request = input("Enter the operation and data (+, -, *, /, bye) (int | float) (int | float): ")

        client_socket.sendall(request.encode())

        response = client_socket.recv(1024).decode()

        print("Server result:", response)

        if response == "Goodbye!":
            break

    except ConnectionResetError:
        print("Connection reset error")
        break
    except Exception as e:
        print(f'Error: {e}')

client_socket.close()