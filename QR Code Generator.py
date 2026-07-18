import customtkinter as ctk
from tkinter import filedialog
import qrcode
from PIL import Image
import threading
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")
class QRGeneratorApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("QR Code Generator Pro")
        self.geometry("450x600")
        self.resizable(False, False)
        self.current_qr_image = None    
        ctk.CTkLabel(self, text="QR Code Generator", font=ctk.CTkFont(size=22, weight="bold")).pack(pady=20)
        self.entry = ctk.CTkEntry(self, placeholder_text="Masukkan teks atau URL di sini...", width=380, height=40)
        self.entry.pack(pady=10)      
        self.btn_generate = ctk.CTkButton(self, text="Generate QR", width=200, command=self.generate_qr_thread)
        self.btn_generate.pack(pady=10)
        self.qr_display = ctk.CTkLabel(self, text="QR akan muncul di sini", width=250, height=250, fg_color="gray20", corner_radius=10)
        self.qr_display.pack(pady=20)
        self.btn_save = ctk.CTkButton(self, text="Simpan ke PNG", fg_color="green", hover_color="#278027", command=self.save_qr)
        self.btn_save.pack(pady=10)
    def generate_qr_thread(self):
        threading.Thread(target=self.generate_qr, daemon=True).start()
    def generate_qr(self):
        data = self.entry.get()
        if not data: 
            return
        qr = qrcode.QRCode(version=1, box_size=10, border=4)
        qr.add_data(data)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")   
        pil_img = img.get_image()
        self.current_qr_image = pil_img
        img_display = ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=(250, 250))
        self.qr_display.configure(image=img_display, text="")
    def save_qr(self):
        if self.current_qr_image:
            file_path = filedialog.asksaveasfilename(
                defaultextension=".png", 
                filetypes=[("PNG files", "*.png"), ("All files", "*.*")]
            )
            if file_path:
                self.current_qr_image.save(file_path)
        else:
            print("Tidak ada QR Code untuk disimpan.")
if __name__ == "__main__":
    app = QRGeneratorApp()
    app.mainloop()