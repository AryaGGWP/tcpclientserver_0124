import socket

def start_client():
    # Menentukan host dan port server yang akan dituju
    host = '127.0.0.1'
    port = 12345

    # Membuat objek socket TCP
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # Menghubungkan ke server
        client_socket.connect((host, port))
        print(f"[+] Berhasil terhubung ke server {host}:{port}")

        # Pesan yang ingin dikirim
        pesan = "Halo Server! Ini adalah tugas Keamanan Cyber saya."
        print(f"[*] Mengirim pesan: '{pesan}'")
        
        # Mengirim pesan yang sudah di-encode menjadi bytes
        client_socket.sendall(pesan.encode('utf-8'))

        # Menerima balasan dari server
        balasan = client_socket.recv(1024).decode('utf-8')
        print(f"[*] Balasan dari server: {balasan}")

    except ConnectionRefusedError:
        print("[-] Koneksi ditolak. Pastikan server sudah berjalan terlebih dahulu!")
    finally:
        # Menutup koneksi
        client_socket.close()
        print("[-] Koneksi ditutup.")

if __name__ == '__main__':
    start_client()