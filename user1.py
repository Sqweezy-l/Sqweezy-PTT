#Імпортуємо бібліотеку сокет
from socket import*

#Роль користувача
print("Ви користувач 1")

#########################
#   СТВОРЕННЯ КЛІЄНТА   #
#########################

client_socket = socket(AF_INET,SOCK_STREAM)

#Підключення до хоста
client_socket.connect(('localhost', 19099))

#Ім'я користувача 1
name = input("Введіть своє Ім'я: ")

#Надішлення імені користувача 1 на сервер
client_socket.send(name.encode())

#Прийняття смс від сервера
print(client_socket.recv(256).decode())

#Прийняття імені користувача 2
user2 = client_socket.recv(256).decode()

#######################
#   ПОЧАТОК РОЗМОВИ   #
#######################

while True:
    try:
        message = input(f"Введіть повідомлення користувачу {user2}: ")
        client_socket.send(message.encode())

        print(client_socket.recv(1024).decode())
    except Exception as e:
        print(f"Виникла проблема: {e}")
        break