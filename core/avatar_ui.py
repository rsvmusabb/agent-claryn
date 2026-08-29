import os
import time
import threading
import tkinter as tk
from PIL import Image, ImageEnhance, ImageTk

# Path Assets
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
IMG_PATH = os.path.join(ASSETS_DIR, "claryn.png")

class ClarynPureAvatarWidget:
    def __init__(self, caption_text: str = "Halo Bos kuh, Claryn disini, siap ngebantu apapun yang lo mau~ ✨", on_submit=None):
        self.caption_text = caption_text
        self.on_submit = on_submit
        self.root = None
        self.canvas = None
        self.img_bright_tk = None
        self.img_dim_tk = None
        self.avatar_item = None
        self.text_item = None
        self.bubble_bg = None
        self.bubble_tail = None
        self.current_typed_text = ""
        self._drag_data = {"x": 0, "y": 0}
        self._typing_job = None

    def _prepare_images(self, target_height=320):
        if not os.path.exists(IMG_PATH):
            return None, None
            
        img_raw = Image.open(IMG_PATH).convert("RGBA")
        
        # Hitung rasio resize proporsional
        w_percent = (target_height / float(img_raw.size[1]))
        target_width = int((float(img_raw.size[0]) * float(w_percent)))
        img_resized = img_raw.resize((target_width, target_height), Image.Resampling.LANCZOS)
        
        # 1. Versi Terang / Bersinar (Saat Bicara)
        enhancer_bright = ImageEnhance.Brightness(img_resized)
        img_bright = enhancer_bright.enhance(1.2)
        
        # 2. Versi Redup / Tenang (Saat Diam)
        enhancer_dim = ImageEnhance.Brightness(img_resized)
        img_dim = enhancer_dim.enhance(0.55)
        
        return img_bright, img_dim

    def draw_round_bubble(self, x1, y1, x2, y2, radius=22, **kwargs):
        """Menggambar balon percakapan bulat yang halus (Speech Bubble)."""
        points = [
            x1 + radius, y1,
            x2 - radius, y1,
            x2, y1,
            x2, y1 + radius,
            x2, y2 - radius,
            x2, y2,
            x2 - radius, y2,
            x1 + radius, y2,
            x1, y2,
            x1, y2 - radius,
            x1, y1 + radius,
            x1, y1
        ]
        return self.canvas.create_polygon(points, **kwargs, smooth=True)

    def set_speaking_state(self, speaking: bool):
        """Efek lampu: Karakter menyala saat bicara, meredup saat diam."""
        if not self.root or not self.canvas:
            return
            
        def _update():
            if speaking:
                if self.img_bright_tk and self.avatar_item:
                    self.canvas.itemconfig(self.avatar_item, image=self.img_bright_tk)
            else:
                if self.img_dim_tk and self.avatar_item:
                    self.canvas.itemconfig(self.avatar_item, image=self.img_dim_tk)
                    
        self.root.after(0, _update)

    def _animate_typing(self, text, index=0):
        """Efek teks mengetik otomatis di dalam balon kata."""
        if not self.root or not self.canvas or not self.text_item:
            return
        if index <= len(text):
            self.canvas.itemconfig(self.text_item, text=text[:index])
            self._typing_job = self.root.after(35, self._animate_typing, text, index + 1)

    def update_caption(self, new_text):
        """Update teks balon chat secara dinamis dengan animasi."""
        def _do_update():
            if self._typing_job:
                self.root.after_cancel(self._typing_job)
                self._typing_job = None
            self.caption_text = new_text
            self.draw_dynamic_bubble(new_text)
            self.set_speaking_state(True)
            self._animate_typing(new_text, index=0)
            
            # Matikan lampu setelah estimasi waktu baca (contoh: 2 detik + panjang teks)
            # Karena ini bukan voice, kita set waktu baca manual
            read_time = 2000 + (len(new_text) * 50) 
            self.root.after(read_time, lambda: self.set_speaking_state(False))

        if self.root:
            self.root.after(0, _do_update)

    def _handle_return(self, event):
        """Saat user menekan Enter di kolom chat."""
        if not self.on_submit:
            return
        text = self.chat_var.get().strip()
        if not text: return
        self.chat_var.set("") # Clear input
        self.update_caption("*(Lagi mikir bentar ya Bos manis...)*")
        threading.Thread(target=self.on_submit, args=(text,), daemon=True).start()
    def start_drag(self, event):
        """Catat posisi awal kursor saat klik ditahan."""
        self._drag_data["x"] = event.x
        self._drag_data["y"] = event.y

    def do_drag(self, event):
        """Pindahkan window sesuai pergerakan kursor."""
        x = self.root.winfo_x() - self._drag_data["x"] + event.x
        y = self.root.winfo_y() - self._drag_data["y"] + event.y
        self.root.geometry(f"+{x}+{y}")

    def draw_dynamic_bubble(self, text):
        """Menggambar ulang balon chat dengan tinggi yang menyesuaikan teks."""
        if not self.canvas: return
        self.canvas.delete("bubble")
        
        # Hitung perkiraan tinggi teks
        lines = text.split('\n')
        total_lines = 0
        for line in lines:
            total_lines += (len(line) // 35) + 1
            
        text_pixel_height = max(40, total_lines * 22)
        
        bubble_x1 = 200
        bubble_y1 = 30
        bubble_x2 = 520
        # Sesuaikan batas bawah balon secara dinamis
        bubble_y2 = bubble_y1 + 55 + text_pixel_height + 20 
        
        # Bayangan Balon Utama
        self.draw_round_bubble(bubble_x1 + 4, bubble_y1 + 5, bubble_x2 + 4, bubble_y2 + 5, radius=35, fill="#0b0811", outline="", tags="bubble")
        
        # Balon Utama
        self.bubble_bg = self.draw_round_bubble(
            bubble_x1, bubble_y1, bubble_x2, bubble_y2, 
            radius=35, fill="#271b36", outline="#5a4175", width=2, tags="bubble"
        )
        
        # Tiga gelembung kecil (Dreamy thought-bubble)
        self.canvas.create_oval(152, 162, 162, 172, fill="#0b0811", outline="", tags="bubble")
        self.canvas.create_oval(150, 160, 160, 170, fill="#271b36", outline="#5a4175", width=1.5, tags="bubble")
        self.canvas.create_oval(168, 137, 182, 151, fill="#0b0811", outline="", tags="bubble")
        self.canvas.create_oval(166, 135, 180, 149, fill="#271b36", outline="#5a4175", width=1.5, tags="bubble")
        self.canvas.create_oval(186, 107, 206, 127, fill="#0b0811", outline="", tags="bubble")
        self.canvas.create_oval(184, 105, 204, 125, fill="#271b36", outline="#5a4175", width=1.5, tags="bubble")

        # Header Nama Kecil
        self.canvas.create_text(
            bubble_x1 + 35, bubble_y1 + 30, text="🌸 Claryn",
            font=("Segoe UI", 11, "bold", "italic"), fill="#f5c2e7", anchor="w", tags="bubble"
        )

        # Objek Teks Dialog (kosong saat digambar, diisi oleh animator)
        self.text_item = self.canvas.create_text(
            bubble_x1 + 35, bubble_y1 + 55, text="",
            font=("Segoe UI", 11), fill="#faddf0", anchor="nw", width=260, tags="bubble"
        )
        
        # Kembalikan ke paling belakang agar tidak menutupi Entry box
        self.canvas.tag_lower("bubble")

    def run(self):
        self.root = tk.Tk()
        self.root.title("Claryn")
        self.root.overrideredirect(True) # Hilangkan border window
        self.root.attributes("-topmost", True) # Selalu di atas
        
        # Transparent background color key
        TRANSPARENT_COLOR = "#010101"
        self.root.configure(bg=TRANSPARENT_COLOR)
        self.root.attributes("-transparentcolor", TRANSPARENT_COLOR)
        
        # Ukuran & Posisi di pojok kanan bawah desktop
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        canvas_w = 540
        canvas_h = 420
        pos_x = screen_w - canvas_w - 20
        pos_y = screen_h - canvas_h - 40
        self.root.geometry(f"{canvas_w}x{canvas_h}+{pos_x}+{pos_y}")
        
        # Canvas Transparan
        self.canvas = tk.Canvas(
            self.root, 
            width=canvas_w, 
            height=canvas_h, 
            bg=TRANSPARENT_COLOR, 
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # 1. Gambar Balon Percakapan (Dinamis sesuai teks pertama)
        self.draw_dynamic_bubble(self.caption_text)

        # 2. Gambar Karakter Avatar 2D di sebelah kiri
        img_b, img_d = self._prepare_images(target_height=320)
        if img_b and img_d:
            self.img_bright_tk = ImageTk.PhotoImage(img_b)
            self.img_dim_tk = ImageTk.PhotoImage(img_d)
            
            # Pasang gambar menyala pertama kali
            self.avatar_item = self.canvas.create_image(
                10, 20, 
                anchor="nw", 
                image=self.img_bright_tk
            )

        # 3. Input Kolom Chat (Entry) di bawah balon teks
        self.chat_var = tk.StringVar()
        self.chat_entry = tk.Entry(
            self.root, 
            textvariable=self.chat_var,
            font=("Segoe UI", 10),
            bg="#1e1329", # Lebih gelap dari balon
            fg="#faddf0", 
            insertbackground="#faddf0", # Warna kursor ketik
            relief="flat",
            highlightthickness=1,
            highlightbackground="#5a4175",
            highlightcolor="#f5c2e7"
        )
        self.chat_entry.place(x=200, y=305, width=320, height=30)
        self.chat_entry.bind("<Return>", self._handle_return)

        # BINDING MOUSE: Kiri ditahan untuk menggeser, Kanan diklik untuk menutup paksa (jika mau)
        self.canvas.bind("<ButtonPress-1>", self.start_drag)
        self.canvas.bind("<B1-Motion>", self.do_drag)
        self.canvas.bind("<Button-3>", lambda e: self.root.destroy())

        # Mulai animasi ketik teks
        self._animate_typing(self.caption_text)

        # Putar Audio Sambutan & Sinkronisasi Nyala Lampu
        audio_path = os.path.join(ASSETS_DIR, "welcome.mp3")
        duration = 7.6 # Durasi presisi welcome.mp3
        
        try:
            from mutagen.mp3 import MP3
            if os.path.exists(audio_path):
                audio = MP3(audio_path)
                duration = audio.info.length
        except Exception:
            pass
        
        # Putar audio langsung saat window muncul
        try:
            from core.voice import putar_welcome_audio
            self.root.after(50, putar_welcome_audio)
        except Exception:
            pass
        
        # Karakter meredup persis saat audio habis
        self.root.after(int(duration * 1000), lambda: self.set_speaking_state(False))

        self.root.mainloop()

def munculkan_avatar_sambutan(caption: str = "Halo Bos kuh, Claryn disini, siap ngebantu apapun yang lo mau~ ✨", on_submit=None, blocking: bool = False):
    """Fungsi pembuka widget murni Avatar + Bubble."""
    widget_ref = []
    def _run():
        widget = ClarynPureAvatarWidget(caption_text=caption, on_submit=on_submit)
        widget_ref.append(widget)
        widget.run()
        
    if blocking:
        _run()
        return widget_ref[0] if widget_ref else None
    else:
        t = threading.Thread(target=_run, daemon=True)
        t.start()
        time.sleep(0.5)
        return widget_ref[0] if widget_ref else None
