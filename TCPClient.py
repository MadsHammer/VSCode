from socket import *

serverName = 'localhost'
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_STREAM) ## Her opretter vi en TCP socket, da vi bruger SOCK_STREAM og ikke SOCK_DGRAM, og vi bruger IPv4, da vi bruger AF_INET. Og ikke ipv6, som ville være AF_INET6.
clientSocket.connect((serverName, serverPort)) # Her forbinder vi til serveren, der bliver lavet en address tuple med servernavn og portnummer.


print("Connected") ## Jeg ved godt det ikke er en del af protokollen, men den er rar at have ;-)

openConnection = True
while openConnection: # Vi laver en løkke, så vi kan sende flere kommandoer til serveren, man kunne lave en exit kommando, som lukker forbindelsen ned.
   
   # Spørg om command input fra bruger 

    command = input().strip() # Her fjerner vi whitespace fra starten og slutningen af inputtet
    clientSocket.send((command + "\n").encode()) #Her sender vi kommandoen til serveren, vi tilføjer et newline tegn, så serveren ved, hvor kommandoen slutter, og vi encoder den fra string til bytes

  

    response = clientSocket.recv(1024).decode().strip() # Her modtager vi prompten fra serveren og fjerner whitespace fra starten og slutningen og decoder den fra bytes til string
    print(response)

    # Her spørger vi brugeren om to tal, fra forhenværende prompt

    numbers = input("").strip() 
    clientSocket.send((numbers + "\n").encode()) # Her sender vi tallene til serveren, vi tilføjer et newline tegn, så serveren ved, hvor tallene slutter, og vi encoder den fra string til bytes

    # Her modtager vi resultatet fra serveren

    result = clientSocket.recv(1024).decode().strip()
    print(result, "\n")
