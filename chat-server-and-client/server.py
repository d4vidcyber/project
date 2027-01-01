#!/usr/bin/env python3

import socket, threading, time

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
options = [0, 1, 2, 3, 4, 5]

clients = []
ports = []
connected_list = []

print("""
========================================
        N E X U S   S E R V E R
========================================
    CLIENT-SERVER COMMUNICATION
        STATUS: INITIALISED
========================================
""")

def handle_client(client):
    while True:
        try:
            message = client.recv(1024).decode()

            if not message:
                break

            print(f'Port {ports[clients.index(client)]}:', message)
            # NOTE: append and save for "Broadcast messages"
            broadcast_msg = f'\n(BROADCAST) Port {ports[clients.index(client)]}: ' + message

            for connected_client in clients:
                if connected_client != client:
                    connected_client.send(broadcast_msg.encode())

        except:
            break

    clients.remove(client)
    client.close()

# PROBY THR CAUSE OF NO MESSAGE RECIEVED
def thread_clients():
    # global client, address
    while True:
        client, address = server.accept()
        print("Connected: Port", address[1])
        # NOTE: append this quietly instead of printing
        connected_list.append(address[1])

        clients.append(client)
        ports.append(address[1])

        thread = threading.Thread(
            target=handle_client,
            args=(client,)
        )
        thread.start()
        cli()
        ## NOTE: Connected but unable to accept new threads, find way to make loop and ui run concurrently - btw it also only recieves messages from the first connected client
        ## Dedicate boradcast message to seeing all messages sent and from what port number
    ## manage threading so clients are taken care of ALSO TO MAKE BROADCASTING SMOOTH

# START SERVER FUNCTION
def connect():
    ip_addr = input("Server Bind Address: ")
    port_num = int(input("Bound port: "))
    server.bind((ip_addr, port_num))
    server.listen()
    ## TODO: abuse \r when printing message
    print(f'Chat server is running on port {port_num}...') # should be inside a function for option 1
    ## starting the server
    cli()
    thread_clients()

# CLOSE SERVER FUNCTION
def close():
    server.shutdown(socket.SHUT_RDWR)
    server.close()
    print("Shutdown Successful")


def cli():
    print("""
    ====================================
    [1] Start Server
    [2] View Connected Clients
    [3] Broadcasted Messages
    [4] Server Information
    [5] Shutdown Server
    [0] Exit
    ====================================
    """)

    user_in = int(input("Enter option: "))

    if user_in == 0:
        exit()
    elif user_in == 1:
        connect()
    elif user_in == 2:
        # print("Connected Ports", ports)
        # print("Connected Clients",clients)
        print(connected_list)
        cli()
    elif user_in == 3:
        pass 
        # print contents of list containing messages sent across the network
        cli()
    elif user_in == 4:
        print("""
    @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
    @                                          @
    @ Server: NEXUS SERVER                     @
    @ Purpose: Client-server communication     @
    @ Protocol: TCP                            @
    @ Language: Python                         @
    @ Libraries: socket, threading             @
    @                                          @
    @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
        """)
        cli()
    elif user_in == 5:
        close()
        exit()
    else:
        print("Chose from the options by entering corresponding number (eg. 1): ")
        cli()

cli()

"""
# NOTE: Enable SO_REUSEADDR before binding to reuse port without waiting for reuse time
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
"""
