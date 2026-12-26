#Імпортуємо бібліотеку сокет
from socket import*

#########################
#   СТВОРЕННЯ СЕРВЕРА   #
#########################

server_socket = socket(AF_INET,SOCK_STREAM)

#Створення хоста
server_socket.bind(('localhost', 19099))

#Очікуваннч на 2 користувачів
server_socket.listen(2)

################################
#   ПІДКЛЮЧЕННЯ КОРИСТУВАЧІВ   #
################################

#Підклюсення юзера 1
print("Очікування на користувача 1")

conn1, addr1 = server_socket.accept()

user1 = conn1.recv(256).decode()

print(f"Користувач {user1} приєднався!")

conn1.send("Вітаємо на сервері. Тип розмови: рація між 2 користувачами.".encode())

#Підклюсення юзера 2
print("Очікування на користувача 2")

conn2, addr2 = server_socket.accept()

user2 = conn2.recv(256).decode()

print(f"Користувач {user2} приєднався!")

conn2.send("Вітаємо на сервері. Тип розмови: рація між 2 користувачами.".encode())

#######################
#   ПОЧАТОК РОЗМОВИ   #
#######################

conn1.send(user2.encode())
conn2.send(user1.encode())

while True:
    try:
        conn2.send(f'{user1}: {conn1.recv(1024).decode()}'.encode())
        conn1.send(f'{user2}: {conn2.recv(1024).decode()}'.encode())
    except Exception as e:
        print(f"Виникли проблеми з сервером! {e}")
        break