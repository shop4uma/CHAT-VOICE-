import socket, threading, tkinter as tk, configparser, pyaudio

colors = configparser.ConfigParser()
colors.read("Skin/COLORS.INI")

messages = configparser.ConfigParser()
messages.read("Skin/MESSAGES.INI")

HOST = "127.0.0.1"
PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((HOST, PORT))

root = tk.Tk()
root.title("CasaVoice Like")

bg = colors["frmCHAT"]["DISPLAYMEMO"]
bg = "#" + bg[2:]

chat = tk.Text(root, bg=bg)
chat.pack()

entry = tk.Entry(root)
entry.pack(fill="x")

def send_msg():
    msg = entry.get()
    sock.send(msg.encode())
    entry.delete(0, tk.END)

btn = tk.Button(root, text=messages["frmChat"]["btnSendCaption"], command=send_msg)
btn.pack()

def receive():
    while True:
        try:
            data = sock.recv(4096)
            chat.insert(tk.END, data.decode()+"\n")
        except:
            break

threading.Thread(target=receive, daemon=True).start()

audio = pyaudio.PyAudio()
stream = audio.open(format=pyaudio.paInt16, channels=1, rate=16000,
                    input=True, frames_per_buffer=1024)

def send_voice():
    while True:
        data = stream.read(1024)
        sock.send(b"VOICE"+data)

threading.Thread(target=send_voice, daemon=True).start()

root.mainloop()