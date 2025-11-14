import tkinter as tk
import random
import math
from typing import Dict, List, Optional, Tuple, Callable


class RenkPaleti:
    def __init__(self):
        self.colors = {
            "bg_main": "#F8FAFC",
            "bg_secondary": "#FFFFFF",
            "bg_card": "#FFFFFF",
            "bg_button": "#6B7280",
            "bg_button_active": "#10B981",
            "bg_button_hover": "#9CA3AF",
            "text_primary": "#1F2937",
            "text_secondary": "#6B7280",
            "border": "#E5E7EB",
            "shadow": "#D1D5DB",
        }
        
        self.button_colors = {
            "start": {"bg": "#10B981", "hover": "#059669", "fg": "white"},
            "stop": {"bg": "#EF4444", "hover": "#DC2626", "fg": "white"},
            "reset": {"bg": "#F59E0B", "hover": "#D97706", "fg": "white"},
            "speed": {"bg": "#3B82F6", "hover": "#2563EB", "fg": "white"},
            "size": {"bg": "#6B7280", "hover": "#4B5563", "fg": "white", "active": "#10B981"},
            "color_red": {"bg": "#EF4444", "hover": "#DC2626", "fg": "white"},
            "color_green": {"bg": "#10B981", "hover": "#059669", "fg": "white"},
            "color_blue": {"bg": "#3B82F6", "hover": "#2563EB", "fg": "white"},
        }
        
        self.ball_colors = {
            "red": "#EF4444",
            "green": "#10B981",
            "blue": "#3B82F6"
        }
    
    def renk_al(self, key: str) -> str:
        return self.colors.get(key, "#000000")
    
    def buton_rengi_al(self, button_type: str) -> Dict:
        return self.button_colors.get(button_type, {})
    
    def top_rengi_al(self, color_name: str) -> str:
        return self.ball_colors.get(color_name, "#000000")


class ArayuzYapilandirma:
    def __init__(self):
        self.font_family = "Segoe UI"
        self.font_normal = (self.font_family, 10)
        self.font_bold = (self.font_family, 10, "bold")
        self.font_title = (self.font_family, 11, "bold")
        
        self.window_width = 1000
        self.window_height = 750
        self.canvas_default_width = 800
        self.canvas_default_height = 500
        
        self.size_options = {
            "small": 15,
            "medium": 25,
            "large": 35
        }
        
        self.size_labels = {
            "small": "Küçük",
            "medium": "Orta",
            "large": "Büyük"
        }
        
        self.color_labels = {
            "red": "Kırmızı",
            "green": "Yeşil",
            "blue": "Mavi"
        }
    
    def boyut_yaricap_al(self, size: str) -> int:
        return self.size_options.get(size, 25)
    
    def boyut_etiketi_al(self, size: str) -> str:
        return self.size_labels.get(size, size)
    
    def renk_etiketi_al(self, color: str) -> str:
        return self.color_labels.get(color, color)


class Top:
    def __init__(self, canvas: tk.Canvas, x: float, y: float, radius: int, 
                 color: str, speed_multiplier: float = 1.0):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.speed_multiplier = speed_multiplier
        
        angle = random.uniform(0, 2 * math.pi)
        base_speed = 3
        self.dx = math.cos(angle) * base_speed * speed_multiplier
        self.dy = math.sin(angle) * base_speed * speed_multiplier
        
        self.id = canvas.create_oval(
            x - radius, y - radius,
            x + radius, y + radius,
            fill=color, outline="#1F2937", width=1.5
        )
    
    def guncelle(self) -> None:
        new_x = self.x + self.dx
        new_y = self.y + self.dy
        
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if new_x - self.radius <= 0 or new_x + self.radius >= canvas_width:
            self.dx = -self.dx
            new_x = self.x + self.dx
        
        if new_y - self.radius <= 0 or new_y + self.radius >= canvas_height:
            self.dy = -self.dy
            new_y = self.y + self.dy
        
        self.x = new_x
        self.y = new_y
        
        self.canvas.coords(
            self.id,
            self.x - self.radius, self.y - self.radius,
            self.x + self.radius, self.y + self.radius
        )
    
    def hiz_arttir(self, factor: float) -> None:
        self.dx *= factor
        self.dy *= factor
        self.speed_multiplier *= factor
    
    def sil(self) -> None:
        self.canvas.delete(self.id)


class TopYoneticisi:
    def __init__(self, canvas: tk.Canvas, color_palette: RenkPaleti, ui_config: ArayuzYapilandirma):
        self.canvas = canvas
        self.color_palette = color_palette
        self.ui_config = ui_config
        self.balls: List[Top] = []
        self.speed_multiplier = 1.0
    
    def top_ekle(self, x: Optional[float] = None, y: Optional[float] = None, 
                 size: str = "medium", color: str = "red") -> bool:
        try:
            canvas_width = self.canvas.winfo_width()
            canvas_height = self.canvas.winfo_height()
            
            if canvas_width <= 1:
                canvas_width = self.ui_config.canvas_default_width
            if canvas_height <= 1:
                canvas_height = self.ui_config.canvas_default_height
            
            radius = self.ui_config.boyut_yaricap_al(size)
            
            if x is None:
                x = random.randint(radius, canvas_width - radius)
            if y is None:
                y = random.randint(radius, canvas_height - radius)
            
            x = max(radius, min(x, canvas_width - radius))
            y = max(radius, min(y, canvas_height - radius))
            
            color_hex = self.color_palette.top_rengi_al(color)
            
            ball = Top(self.canvas, x, y, radius, color_hex, self.speed_multiplier)
            self.balls.append(ball)
            return True
            
        except Exception as e:
            print(f"Top eklenirken hata oluştu: {e}")
            return False
    
    def tum_toplari_sil(self) -> None:
        for ball in self.balls:
            try:
                ball.sil()
            except:
                pass
        self.balls = []
        self.speed_multiplier = 1.0
        self.canvas.delete("all")
    
    def hiz_arttir(self, factor: float = 1.2) -> None:
        self.speed_multiplier *= factor
        for ball in self.balls:
            try:
                ball.hiz_arttir(factor)
            except:
                pass
    
    def tumunu_guncelle(self) -> None:
        balls_to_remove = []
        for ball in self.balls:
            try:
                ball.guncelle()
            except Exception as e:
                print(f"Top güncellenirken hata: {e}")
                balls_to_remove.append(ball)
        
        for ball in balls_to_remove:
            try:
                ball.sil()
            except:
                pass
            if ball in self.balls:
                self.balls.remove(ball)
    
    def top_sayisi_al(self) -> int:
        return len(self.balls)


class SecimYoneticisi:
    def __init__(self, ui_config: ArayuzYapilandirma):
        self.ui_config = ui_config
        self.current_color = "red"
        self.current_size = "medium"
    
    def renk_sec(self, color: str) -> None:
        if color in self.ui_config.color_labels:
            self.current_color = color
    
    def boyut_sec(self, size: str) -> None:
        if size in self.ui_config.size_options:
            self.current_size = size
    
    def renk_al(self) -> str:
        return self.current_color
    
    def boyut_al(self) -> str:
        return self.current_size


class ButonFabrikasi:
    def __init__(self, color_palette: RenkPaleti, ui_config: ArayuzYapilandirma):
        self.color_palette = color_palette
        self.ui_config = ui_config
    
    def buton_olustur(self, parent: tk.Widget, text: str, command: Callable, 
                     button_type: str, width: int = 12, is_selected: bool = False) -> tk.Button:
        colors = self.color_palette.buton_rengi_al(button_type)
        if button_type == "size" and is_selected:
            initial_bg = colors.get("active", colors["bg"])
        else:
            initial_bg = colors["bg"]
        
        btn = tk.Button(
            parent,
            text=text,
            width=width,
            height=2,
            command=command,
            bg=initial_bg,
            fg=colors["fg"],
            font=self.ui_config.font_bold,
            relief=tk.RAISED,
            bd=0,
            cursor="hand2",
            activebackground=colors["hover"],
            activeforeground=colors["fg"],
            padx=10,
            pady=5
        )
        
        self._hover_efektleri_ekle(btn, colors, initial_bg, button_type)
        
        btn.button_type = button_type
        btn.initial_bg = initial_bg
        btn.colors = colors
        
        return btn
    
    def _hover_efektleri_ekle(self, btn: tk.Button, colors: Dict, initial_bg: str, button_type: str) -> None:
        def fare_girdi(e):
            if btn.cget("state") != "disabled":
                current_relief = btn.cget("relief")
                if current_relief == tk.SUNKEN:
                    btn.config(bg=colors["hover"])
                else:
                    btn.config(bg=colors["hover"], relief=tk.RAISED, bd=1)
        
        def fare_cikti(e):
            if btn.cget("state") != "disabled":
                if hasattr(btn, 'initial_bg'):
                    original_bg = btn.initial_bg
                else:
                    original_bg = initial_bg
                
                current_relief = btn.cget("relief")
                if current_relief == tk.SUNKEN:
                    btn.config(bg=original_bg)
                else:
                    btn.config(bg=original_bg, relief=tk.RAISED, bd=0)
        
        btn.bind("<Enter>", fare_girdi)
        btn.bind("<Leave>", fare_cikti)


class ButonYoneticisi:
    def __init__(self, parent: tk.Widget, button_factory: ButonFabrikasi, 
                 color_palette: RenkPaleti, ui_config: ArayuzYapilandirma,
                 selection_manager: SecimYoneticisi,
                 size_callback: Optional[Callable[[str], None]] = None,
                 color_callback: Optional[Callable[[str], None]] = None):
        self.parent = parent
        self.button_factory = button_factory
        self.color_palette = color_palette
        self.ui_config = ui_config
        self.selection_manager = selection_manager
        self.size_callback = size_callback
        self.color_callback = color_callback
        
        self.size_buttons: Dict[str, tk.Button] = {}
        self.color_buttons: Dict[str, tk.Button] = {}
        self.control_buttons: Dict[str, tk.Button] = {}
    
    def boyut_butonlari_olustur(self, parent: tk.Widget) -> Dict[str, tk.Button]:
        for size in ["small", "medium", "large"]:
            label = self.ui_config.boyut_etiketi_al(size)
            def boyut_callback_uretici(s):
                def geri_cagri():
                    self.selection_manager.boyut_sec(s)
                    self.boyut_secimini_guncelle(s)
                    if self.size_callback:
                        self.size_callback(s)
                return geri_cagri
            
            btn = self.button_factory.buton_olustur(
                parent,
                label,
                boyut_callback_uretici(size),
                "size",
                width=10,
                is_selected=(size == "medium")
            )
            btn.pack(side=tk.LEFT, padx=3)
            self.size_buttons[size] = btn
        return self.size_buttons
    
    def renk_butonlari_olustur(self, parent: tk.Widget) -> Dict[str, tk.Button]:
        for color_name in ["red", "green", "blue"]:
            label = self.ui_config.renk_etiketi_al(color_name)
            def renk_callback_uretici(c):
                def geri_cagri():
                    self.selection_manager.renk_sec(c)
                    self.renk_secimini_guncelle(c)
                    if self.color_callback:
                        self.color_callback(c)
                return geri_cagri
            
            btn = self.button_factory.buton_olustur(
                parent,
                label,
                renk_callback_uretici(color_name),
                f"color_{color_name}",
                width=10
            )
            btn.pack(side=tk.LEFT, padx=3)
            self.color_buttons[color_name] = btn
        return self.color_buttons
    
    def kontrol_butonlari_olustur(self, parent: tk.Widget, 
                                  start_cmd: Callable[[], None], stop_cmd: Callable[[], None],
                                  reset_cmd: Callable[[], None], speed_cmd: Callable[[], None]) -> Dict[str, tk.Button]:
        buttons = {
            "start": ("▶ Start", start_cmd, "start"),
            "stop": ("■ Stop", stop_cmd, "stop"),
            "reset": ("↻ Reset", reset_cmd, "reset"),
            "speed": ("⚡ Hız Artır", speed_cmd, "speed")
        }
        
        for key, (text, command, button_type) in buttons.items():
            btn = self.button_factory.buton_olustur(
                parent, text, command, button_type, width=10
            )
            btn.pack(side=tk.LEFT, padx=3)
            self.control_buttons[key] = btn
        
        return self.control_buttons
    
    def boyut_secimini_guncelle(self, selected_size: str) -> None:
        colors = self.color_palette.buton_rengi_al("size")
        for size, btn in self.size_buttons.items():
            if size == selected_size:
                btn.config(
                    bg=colors["active"],
                    fg="white",
                    relief=tk.SUNKEN,
                    bd=2
                )
                btn.initial_bg = colors["active"]
            else:
                btn.config(
                    bg=colors["bg"],
                    fg=colors["fg"],
                    relief=tk.RAISED,
                    bd=0
                )
                btn.initial_bg = colors["bg"]
    
    def renk_secimini_guncelle(self, selected_color: str) -> None:
        for color, btn in self.color_buttons.items():
            colors = btn.colors
            if color == selected_color:
                btn.config(
                    relief=tk.SUNKEN,
                    bd=3,
                    highlightthickness=2,
                    highlightbackground=self.color_palette.renk_al("text_primary")
                )
                btn.initial_bg = colors["bg"]
            else:
                btn.config(
                    relief=tk.RAISED,
                    bd=0,
                    highlightthickness=0
                )
                btn.initial_bg = colors["bg"]


class KanvasYoneticisi:
    def __init__(self, parent: tk.Widget, color_palette: RenkPaleti, ui_config: ArayuzYapilandirma):
        self.parent = parent
        self.color_palette = color_palette
        self.ui_config = ui_config
        self.canvas: Optional[tk.Canvas] = None
        self.canvas_container: Optional[tk.Frame] = None
    
    def kanvas_olustur(self) -> tk.Canvas:
        self.canvas_container = tk.Frame(
            self.parent,
            bg=self.color_palette.renk_al("bg_card"),
            relief=tk.FLAT,
            bd=0
        )
        self.canvas_container.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        self.canvas_container.config(
            highlightbackground=self.color_palette.renk_al("border"),
            highlightthickness=1
        )
        
        canvas_inner = tk.Frame(
            self.canvas_container,
            bg=self.color_palette.renk_al("bg_card")
        )
        canvas_inner.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.canvas = tk.Canvas(
            canvas_inner,
            bg="#FFFFFF",
            width=self.ui_config.canvas_default_width,
            height=self.ui_config.canvas_default_height,
            relief=tk.FLAT,
            bd=0,
            highlightthickness=1,
            highlightbackground=self.color_palette.renk_al("border")
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.config(cursor="crosshair")
        
        return self.canvas
    
    def tiklama_olayini_bagla(self, callback: Callable) -> None:
        if self.canvas:
            self.canvas.bind("<Button-1>", callback)
    
    def kanvas_al(self) -> Optional[tk.Canvas]:
        return self.canvas


class AnimasyonKontrolcusu:
    
    def __init__(self, root: tk.Tk, ball_manager: TopYoneticisi):
        self.root = root
        self.ball_manager = ball_manager
        self.is_animating = False
        self.frame_delay = 16  
    
    def baslat(self) -> None:
        
        if not self.is_animating:
            self.is_animating = True
            self.animasyonu_calistir()
    
    def durdur(self) -> None:
        
        self.is_animating = False
    
    def sifirla(self) -> None:
        
        self.durdur()
        self.ball_manager.tum_toplari_sil()
    
    def animasyonu_calistir(self) -> None:
        
        if self.is_animating:
            try:
                self.ball_manager.tumunu_guncelle()
                self.root.after(self.frame_delay, self.animasyonu_calistir)
            except Exception as e:
                print(f"Animasyon hatası: {e}")
                self.is_animating = False
    
    def calisiyor_mu(self) -> bool:
        
        return self.is_animating


class ArayuzFabrikasi:
    
    def __init__(self, color_palette: RenkPaleti, ui_config: ArayuzYapilandirma):
        self.color_palette = color_palette
        self.ui_config = ui_config
    
    def ana_cerceve_olustur(self, parent: tk.Widget) -> tk.Frame:
        
        main_frame = tk.Frame(parent, bg=self.color_palette.renk_al("bg_main"))
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        return main_frame
    
    def kontrol_paneli_olustur(self, parent: tk.Widget) -> tk.Frame:
        
        control_panel = tk.Frame(
            parent,
            bg=self.color_palette.renk_al("bg_card"),
            relief=tk.FLAT,
            bd=0
        )
        control_panel.pack(side=tk.TOP, fill=tk.X, pady=(0, 15))
        control_panel.config(
            highlightbackground=self.color_palette.renk_al("border"),
            highlightthickness=1
        )
        
        content_frame = tk.Frame(
            control_panel,
            bg=self.color_palette.renk_al("bg_card")
        )
        content_frame.pack(fill=tk.BOTH, padx=15, pady=15)
        
        return content_frame
    
    def etiket_cercevesi_olustur(self, parent: tk.Widget, text: str) -> tk.LabelFrame:
        
        frame = tk.LabelFrame(
            parent,
            text=f"  {text}  ",
            bg=self.color_palette.renk_al("bg_card"),
            fg=self.color_palette.renk_al("text_primary"),
            font=self.ui_config.font_title,
            relief=tk.FLAT,
            bd=0
        )
        frame.pack(side=tk.LEFT, padx=(0, 15))
        frame.config(
            highlightbackground=self.color_palette.renk_al("border"),
            highlightthickness=1
        )
        return frame


class AnimasyonUygulamasi:
    
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Animasyonlu Çizim Ekranı")
        
        
        self.renk_paleti = RenkPaleti()
        self.arayuz_yapilandirma = ArayuzYapilandirma()
        self.secim_yoneticisi = SecimYoneticisi(self.arayuz_yapilandirma)
        
        
        self.root.geometry(f"{self.arayuz_yapilandirma.window_width}x{self.arayuz_yapilandirma.window_height}")
        self.root.resizable(True, True)
        self.root.config(bg=self.renk_paleti.renk_al("bg_main"))
        
        
        self.arayuz_fabrikasi = ArayuzFabrikasi(self.renk_paleti, self.arayuz_yapilandirma)
        self.buton_fabrikasi = ButonFabrikasi(self.renk_paleti, self.arayuz_yapilandirma)
        
        
        self.ana_frame = None
        self.kanvas_yoneticisi = None
        self.buton_yoneticisi = None
        self.top_yoneticisi = None
        self.animasyon_kontrolcusu = None
        
        
        self.arayuz_olustur()
        
        
        if self.kanvas_yoneticisi and self.kanvas_yoneticisi.canvas:
            self.kanvas_yoneticisi.canvas.update_idletasks()
    
    def arayuz_olustur(self) -> None:
        
        
        self.ana_frame = self.arayuz_fabrikasi.ana_cerceve_olustur(self.root)
        
        
        control_content = self.arayuz_fabrikasi.kontrol_paneli_olustur(self.ana_frame)
        
        
        size_frame = self.arayuz_fabrikasi.etiket_cercevesi_olustur(control_content, "Boyut Seçimi")
        
        
        color_frame = self.arayuz_fabrikasi.etiket_cercevesi_olustur(control_content, "Renk Seçimi")
        
        
        control_frame = self.arayuz_fabrikasi.etiket_cercevesi_olustur(control_content, "Kontrol")
        
        
        self.kanvas_yoneticisi = KanvasYoneticisi(self.ana_frame, self.renk_paleti, self.arayuz_yapilandirma)
        canvas = self.kanvas_yoneticisi.kanvas_olustur()
        
        
        self.top_yoneticisi = TopYoneticisi(canvas, self.renk_paleti, self.arayuz_yapilandirma)
        
        
        self.animasyon_kontrolcusu = AnimasyonKontrolcusu(self.root, self.top_yoneticisi)
        
        
        self.buton_yoneticisi = ButonYoneticisi(
            control_content,
            self.buton_fabrikasi,
            self.renk_paleti,
            self.arayuz_yapilandirma,
            self.secim_yoneticisi,
            size_callback=self.boyut_secildi,
            color_callback=self.renk_secildi
        )
        
        
        self.buton_yoneticisi.boyut_butonlari_olustur(size_frame)
        self.buton_yoneticisi.renk_butonlari_olustur(color_frame)
        self.buton_yoneticisi.kontrol_butonlari_olustur(
            control_frame,
            self.animasyonu_baslat,
            self.animasyonu_durdur,
            self.animasyonu_sifirla,
            self.hizi_arttir
        )
        
        
        self.kanvas_yoneticisi.tiklama_olayini_bagla(self.tiklama_ile_top_ekle)
        
        
        self.secim_yoneticisi.renk_sec("red")
        self.secim_yoneticisi.boyut_sec("medium")
        self.buton_yoneticisi.renk_secimini_guncelle("red")
        self.buton_yoneticisi.boyut_secimini_guncelle("medium")
    
    def tiklama_ile_top_ekle(self, event) -> None:
        
        if not self.kanvas_yoneticisi or not self.kanvas_yoneticisi.canvas:
            return
        
        canvas = self.kanvas_yoneticisi.canvas
        
        if (event.x < 0 or event.y < 0 or 
            event.x > canvas.winfo_width() or 
            event.y > canvas.winfo_height()):
            return
        
        self.top_ekle(event.x, event.y)
    
    def top_ekle(self, x: Optional[float] = None, y: Optional[float] = None) -> None:
        
        if self.top_yoneticisi:
            color = self.secim_yoneticisi.renk_al()
            size = self.secim_yoneticisi.boyut_al()
            self.top_yoneticisi.top_ekle(x, y, size, color)
    
    def animasyonu_baslat(self) -> None:
        
        if self.animasyon_kontrolcusu:
            self.animasyon_kontrolcusu.baslat()
    
    def animasyonu_durdur(self) -> None:
        
        if self.animasyon_kontrolcusu:
            self.animasyon_kontrolcusu.durdur()
    
    def animasyonu_sifirla(self) -> None:
        
        if self.animasyon_kontrolcusu:
            self.animasyon_kontrolcusu.sifirla()
        
        if self.buton_yoneticisi:
            self.buton_yoneticisi.renk_secimini_guncelle(self.secim_yoneticisi.renk_al())
            self.buton_yoneticisi.boyut_secimini_guncelle(self.secim_yoneticisi.boyut_al())
    
    def hizi_arttir(self) -> None:
        
        if self.top_yoneticisi:
            self.top_yoneticisi.hiz_arttir(1.2)
    
    def boyut_secildi(self, size: str) -> None:
        
        
        
        pass
    
    def renk_secildi(self, color: str) -> None:
        
        
        
        pass


def ana_program():
    
    root = tk.Tk()
    app = AnimasyonUygulamasi(root)
    root.mainloop()


if __name__ == "__main__":
    ana_program()
