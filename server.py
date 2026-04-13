import socket

def start_server():
    # Menentukan host dan port
    host = '127.0.0.1'  # Localhost
    port = 12345        # Port yang digunakan (bebas, asal di atas 1024)

    # Membuat objek socket TCP (SOCK_STREAM)
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Mengikat socket ke host dan port
    server_socket.bind((host, port))
    
    # Menunggu koneksi dari klien (maksimal 1 antrean)
    server_socket.listen(1)
    print(f"[*] Server berjalan dan mendengarkan di {host}:{port}...")

    # Menerima koneksi dari klien
    conn, addr = server_socket.accept()
    print(f"[+] Terhubung dengan klien di: {addr}")

    try:
        # Menerima data dari klien (maksimal 1024 bytes)
        data = conn.recv(1024).decode('utf-8')
        if data:
            print(f"[*] Pesan diterima dari klien: {data}")
            
            # Mengirim pesan balasan ke klien
            balasan = "Halo Klien, pesan kamu sudah saya terima dengan aman!"
            conn.sendall(balasan.encode('utf-8'))
            print("[*] Pesan balasan berhasil dikirim ke klien.")
    finally:
        # Menutup koneksi
        conn.close()
        server_socket.close()
        print("[-] Koneksi ditutup.")

if __name__ == '__main__':
    start_server()