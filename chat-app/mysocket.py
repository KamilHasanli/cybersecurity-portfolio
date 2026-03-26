import socket
import threading

def receive_messages(s):
    while True:
        try:
            message = s.recv(1024).decode()
            if not message:
                break
            print(message)
        except:
            break

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    host = 'localhost'
    port = 5000
    s.connect((host, port))
    print("Connected! You can start messaging:")

    thread = threading.Thread(target=receive_messages, args=(s,))
    thread.daemon = True
    thread.start()

    while True:
        message = input()
        if message.lower() == 'exit':
            break
        s.send(message.encode())

    s.close()

if __name__ == "__main__":
    main()