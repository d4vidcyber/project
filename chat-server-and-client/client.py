#!/usr/bin/env python3

import socket
import threading

# global local_ip, local_port
recv_messages = []

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client2 = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

def receive_messages(): 
    while True:
        try:
            message = client.recv(1024).decode()

            if not message:
                break

            recv_messages.append(message)

        except Exception as e:
            print(e)
            break


def receive_udp():
    while True:
        try:
            message, address = client2.recvfrom(1024)
            message = message.decode()

            recv_messages.append(message)

        except Exception as e:
            print(e)
            break

"""
while True:
    message = input("You: ")

    if message.lower() == "exit":
        break

    client.send(message.encode())
    #TODO: make this be under broadcasting
"""

def connect():

    global local_ip, local_port

    ip_addr = input("Server IP Address: ")
    port_num = int(input("Port Number: "))
    client.connect((ip_addr, port_num))

    local_ip, local_port = client.getsockname()[:2]
    client2.bind((local_ip, local_port))


    thread = threading.Thread(target=receive_messages)
    thread2 = threading.Thread(target=receive_udp)

    thread.start()
    thread2.start()

    print("Connected to chat server.")
    print(local_ip, local_port)
    cli()

def broadcast():
    usr_bmsg = input("You: ")
    client.send(usr_bmsg.encode())
    cli()


def p3rsonal():
    client_ip = input("Client IP Address: ")
    client_port = int(input("Client Port: "))

    usr_msg = input("You: ")

    message = f"(PRIVATE) {local_ip}:{local_port} : {usr_msg}"

    client2.sendto(message.encode(), (client_ip, client_port))
    print(f"Message sent to {client_ip}:{client_port}")
    cli()

def send():
    print("""
    [1] Broadcast Message
    [2] Private Message
    [3] Previous Menu
    """)

    msg_opt = int(input("Enter option: "))

    if msg_opt == 1:
        broadcast()
    elif msg_opt == 2:
        p3rsonal()
    elif msg_opt == 3:
        cli()

def cli():
    print("""
    [1] Connect to Server
    [2] Check Messages
    [3] Send Message
    [4] Disconnect
    [0] Exit
    """)

    user_in = int(input("Enter option: "))

    if user_in == 0:
        exit()
    elif user_in == 1:
        connect()
    elif user_in == 2:
        for msg in recv_messages:
            print(msg)
        cli()
        # for msg in recv_messages:
            # print(msg)
    elif user_in == 3:
        send()
    elif user_in == 4:
        client.close()
        client2.close()
        print("Disconnected Successfully")
        exit()
    else:
        print("Chose from the options by entering corresponding number (eg. 1): ")
        cli()

cli()



# NOTE: Bind udp port to Whatever port was given to the tcp client
## USE below to get the port number client was assigned to
# local_ip, local_port = client.getsockname()[:2]
"""
client.getpeername()
NOTE: USE TO VERIFY CLIENT IS CONNECTED TO SOME SERVER
    client2.bind(local_ip, local_port) #NOTE: Bind to sock stream generated port
"""
