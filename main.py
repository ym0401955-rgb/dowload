import socket
import cv2
import pickle
import struct
import threading
from kivy.app import App
from kivy.uix.label import Label

class PhoneServer(App):

    def build(self):
        # نبدأ السيرفر في Thread باش الواجهة ما تتجمّدش
        threading.Thread(target=self.start_server, daemon=True).start()
        return Label(text="Server Running on Phone")

    def start_server(self):
        host = "0.0.0.0"   # أي IP
        port = 5000        # نفس البورت في الـ Client

        server_socket = socket.socket()
        server_socket.bind((host, port))
        server_socket.listen(1)

        print("Waiting for connection...")
        conn, addr = server_socket.accept()
        print("Connected:", addr)

        cap = cv2.VideoCapture(0)  # تستخدم كاميرا الهاتف (لو موجودة، في بعض الأجهزة قد تحتاج تعديل)

        while True:
            ret, frame = cap.read()
            if not ret:
                continue

            # ضغط الصورة لتقليل حجم البيانات
            _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 70])
            data = pickle.dumps(buffer)
            message = struct.pack("Q", len(data)) + data

            try:
                conn.sendall(message)
            except:
                print("Client disconnected")
                conn.close()
                break

        cap.release()

if __name__ == "__main__":
    PhoneServer().run()