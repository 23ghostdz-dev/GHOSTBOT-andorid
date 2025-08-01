import socket
import ssl
import threading

server = "irc.chaat.fr"
port = 6697
nickname = "GhostBot"
channel_list = ["#Algerie", "#accueil"]

def send_msg(irc, msg):
    irc.send((msg + "\r\n").encode())

def listen(irc):
    while True:
        resp = irc.recv(2048).decode(errors="ignore")
        print(resp)
        if resp.startswith("PING"):
            send_msg(irc, "PONG " + resp.split()[1])
        elif "001" in resp:
            for chan in channel_list:
                send_msg(irc, f"JOIN {chan}")
        elif "/tki" in resp:
            sender = resp.split("!")[0][1:]
            parts = resp.split()
            if len(parts) >= 4 and parts[3] == "/tki":
                target = parts[4] if len(parts) > 4 else sender
                send_msg(irc, f"PRIVMSG {parts[2]} :Tracking pseudo pour {target}...")

def main():
    irc = ssl.wrap_socket(socket.socket())
    irc.connect((server, port))
    send_msg(irc, f"NICK {nickname}")
    send_msg(irc, f"USER {nickname} 0 * :GhostBot")

    thread = threading.Thread(target=listen, args=(irc,))
    thread.start()

if __name__ == "__main__":
    main()
