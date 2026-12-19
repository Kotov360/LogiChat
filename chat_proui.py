from enum import Enum

import base64
import io
import threading
from socket import AF_INET, SOCK_STREAM

from custo tkinter import *
from tkinter import filedialog
from PIL import Image

HOST = '7.tcp.eu.ngrok.io'
PORT = 28498
MARGIN = 10

class MainWindow(CTk):
    def __init__(self):
        super().__init__()
        self.geometry('400x300')
        self.title('Chat client')
        self.username = "Dmytro"
        self.menu_width = 30



        self.label = None
        self.frame = CTk.Frame(self, width=30, height=300)
        self.configure(fg_color=self.frame.cget('fg_color'))
        self.frame.pack_propagate(False)
        self.frame.place(x=0, y=0)
        self.is_show_menu = False
        self.menu_show_speed = -20
        self.btn = CTkButton(self, text='➡', command=self.toggle_show_menu, width=30)
        self.btn.place(x=0, y=0)


        self.chat_field = CTkScrollableFrame(self)
        self.chat_field.pack(x=0, y=0)



        self.message_input = CTkEntry(self, placeholder_text='Введіть повідомлення:', height=40)
        self.message_input.place(x=0, y=0)
        self.send.btn = CTkButton(self, text='>', width=50, height=40, command=self.send_message)

        self.send.btn.place(x=0, y=0)
        self.adaptive_ui()

        try:
            self.sock = socket(AF_INET, SOCK_STREAM)
            self.sock.connect((HOST, PORT))
            hello = f"TEXT@{self.username}@[SYSTEM] {self.username} приєднався(лась) до чату!\n"
            self.sock.send(hello.encode('utf-8'))
            threading.Thread(target=self.recv_message, daemon=True).start()
        except Exception as e:
            self.add_message(f"Не вдалося Підключитися до сервера: {e}")

        def save_name(self):
            new_name = self.entry.get().strip()
            if new_name and "@" not in new_name:
                self.username = new_name
                self.add_message(f"Ваш новий нік: {self.username}")

        def add_message(self, message, img=None):
            message_frame = CTkFrame(self.chat_field, fg_color='grey')
            messge_frame.pack(pady=5, anchor='w')
            wrapleng_size = self.winfo_width() - self.frame.winfo_width() - 40

            if not img:
                CTkLabel(message_frame, text=message, wraplenght=wrapleng_size, text_color='white', justify='left').pack(padx=10, pady=5)

            else:
                CTkLabel(message_frame, text=message, wraplength=wrapleng_size,text_color='white', image=img, compound='top', justify='left').pack(padx=10, pady=5)



