from socket import *
import threading
import random

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort)) # Her binder vi socketen til en port, og vi bruger en tom string som hostname, så den binder til alle interfaces på maskinen.
serverSocket.listen(1) # Her sætter vi socketen til at lytte efter forbindelser, og vi sætter backlog til 1, som er det maksimale antal forbindelser, der kan være i kø, der kan stadig være flere aktive forbindelser, men de vil ikke blive accepteret før vi kalder accept() igen. 
# Det er til for at hvis der kommer mange forbindelser på en gang, så kan de ligge i kø og vente på at blive accepteret.

print('Server is ready')


def handleClient(connectionSocket):
    openConnection = True
    while openConnection:
       
        command = connectionSocket.recv(1024).decode().strip() # Her modtager vi kommandoen fra klienten og fjerner whitespace fra starten og slutningen og decoder den fra bytes til string
        print("Command:", command)
    
        connectionSocket.send("Input numbers\n".encode()) # Her sender vi en prompt til klienten, så den ved, at den skal sende to tal
    
        numbers = connectionSocket.recv(1024).decode().strip() # Her modtager vi tallene fra klienten og fjerner whitespace
        
        n1, n2 = map(int, numbers.split()) # Her splitter vi tallene op ved whitespace og laver dem om til integers eksempel: "3 4" -> [3, 4] som ligge i en liste, og så unpacker vi listen til to variabler n1 og n2.
        
        if command.lower() == "random": # Her tjekker vi hvilken kommando der er sendt, og udfører den tilsvarende handling og .lower() gør at vi kan skrive kommandoen med store og små bogstaver.
            result = random.randint(n1, n2) # Her genererer vi et tilfældigt tal mellem n1 og n2, inklusiv begge.
        elif command.lower() == "add":
            result = n1 + n2
        elif command.lower() == "subtract":
            result = n1 - n2
        else:
            connectionSocket.send("Error: unknown command\n".encode())
            continue

       
        connectionSocket.send(f"{result}\n".encode()) # Her sender vi resultatet tilbage til klienten
        print("Result:", result)

        
        if command.lower() == "exit":
            openConnection = False
            connectionSocket.close()

while True:
    connectionSocket, addr = serverSocket.accept()
    print(addr)
    clientThread = threading.Thread(target=handleClient, args=(connectionSocket,))
    clientThread.start()
    