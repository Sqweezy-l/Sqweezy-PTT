#Імпортуємо бібліотеку сокет
from socket import*

#Роль користувача
print("Ви користувач 2")

#########################
#   СТВОРЕННЯ КЛІЄНТА   #
#########################

client_socket = socket(AF_INET,SOCK_STREAM)

#Підключення до хоста
client_socket.connect(('localhost', 19099))

#Ім'я користувача 2
name = input("Введіть своє Ім'я: ")

#Надішлення імені користувача 2 на сервер
client_socket.send(name.encode())

#Прийняття смс від сервера
print(client_socket.recv(256).decode())

#Прийняття імені користувача 1
user1 = client_socket.recv(512).decode()

#######################
#   ПОЧАТОК РОЗМОВИ   #
#######################

while True:
    try:
        print(client_socket.recv(1024).decode())

        message = input(f"Введіть повідомлення користувачу {user1}: ")
        client_socket.send(message.encode())
    except Exception as e:
        print(f"Виникла проблема: {e}")
        break