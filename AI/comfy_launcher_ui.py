import os, sys, re, time, socket, subprocess, threading, webbrowser, py_compile
import tkinter as tk
IPC_PORT = 48188

def _notify_existing_instance():
    try:
        with socket.create_connection(("127.0.0.1", IPC_PORT), timeout=0.35) as s:
            s.sendall(b"SHOW")
            return True
    except Exception:
        return False
from tkinter.scrolledtext import ScrolledText
import pystray
from PIL import Image, ImageDraw

PYTHON_EXE = r"J:\TacticsPVP_Art\AI\venv\Scripts\python.exe"
COMFY_DIR = r"J:\TacticsPVP_Art\AI\ComfyUI"
NODES_PY = r"J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\ComfyUI-Hunyuan3D-2.1\nodes.py"
PORT = 8188
URL = f"http://127.0.0.1:{PORT}"

class ComfyLauncherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ComfyUI Server - Tactics PVP")
        self.root.geometry("820x520")
        self.root.configure(bg="#18181b")
        self.proc = None
        self.is_online = False
        self.is_busy = False
        self.light_state = "off"
        self.last_log_ts = time.time()
        self.tray_icon = None

        top = tk.Frame(root, bg="#27272a", pady=10, padx=12)
        top.pack(fill=tk.X)

        self.status_lbl = tk.Label(top, text="● OFFLINE", fg="#a1a1aa", bg="#27272a", font=("Segoe UI", 10, "bold"))
        self.status_lbl.pack(side=tk.RIGHT, padx=6)

        self._lock_until = 0.0
        btn_cfg = {"font": ("Segoe UI", 9, "bold"), "fg": "#ffffff", "relief": tk.FLAT, "padx": 14, "pady": 6, "cursor": "hand2"}
        self.action_buttons = [
            tk.Button(top, text="Iniciar", bg="#16a34a", activebackground="#15803d", command=lambda: self._run_guarded(self.cmd_iniciar), **btn_cfg),
            tk.Button(top, text="Atualizar", bg="#2563eb", activebackground="#1d4ed8", command=lambda: self._run_guarded(self.cmd_atualizar), **btn_cfg),
            tk.Button(top, text="Reiniciar", bg="#d97706", activebackground="#b45309", command=lambda: self._run_guarded(self.cmd_reiniciar), **btn_cfg),
            tk.Button(top, text="Desconectar", bg="#dc2626", activebackground="#b91c1c", command=lambda: self._run_guarded(self.cmd_desconectar), **btn_cfg),
        ]
        for b in self.action_buttons:
            b.pack(side=tk.LEFT, padx=4)
        sem = tk.Frame(top, bg="#18181b", padx=10, pady=4, highlightbackground="#3f3f46", highlightthickness=1)
        sem.pack(side=tk.LEFT, padx=10)
        self.dot_g = tk.Label(sem, text="●", fg="#3f3f46", bg="#18181b", font=("Segoe UI", 13, "bold"))
        self.dot_y = tk.Label(sem, text="●", fg="#3f3f46", bg="#18181b", font=("Segoe UI", 13, "bold"))
        self.dot_r = tk.Label(sem, text="●", fg="#3f3f46", bg="#18181b", font=("Segoe UI", 13, "bold"))
        self.dot_g.pack(side=tk.LEFT, padx=2); self.dot_y.pack(side=tk.LEFT, padx=2); self.dot_r.pack(side=tk.LEFT, padx=2)
        self.sem_lbl = tk.Label(sem, text="Servidor desligado", fg="#a1a1aa", bg="#18181b", font=("Segoe UI", 9, "bold"))
        self.sem_lbl.pack(side=tk.LEFT, padx=(6, 2))

        self.log_box = ScrolledText(root, bg="#09090b", fg="#e4e4e7", insertbackground="#ffffff", font=("Consolas", 9), relief=tk.FLAT, padx=10, pady=10)
        self.log_box.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.log_box.configure(state=tk.DISABLED)

        self._ignore_unmap_until = time.monotonic() + 1.2
        self.root.protocol("WM_DELETE_WINDOW", self.hide_to_tray)
        self.root.bind("<Unmap>", self._on_minimize)
        self._start_ipc_server()
        self._start_tray()
        if self._port_open():
            self.set_status(True)
            self.root.withdraw()
            self.log("[Launcher] Servidor ja online. Minimizado na bandeja.\n")
        else:
            self.root.deiconify()
            self.root.lift()
            self.log("[Launcher] Servidor offline. Clique em Iniciar.\n")
        self._tick()

    def _build_tray_image(self, online=False):
        img = Image.new("RGBA", (64, 64), (24, 24, 27, 255))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((2, 2, 61, 61), radius=12, fill=(24, 24, 27, 255), outline=(63, 63, 70, 255), width=2)
        d.rectangle((16, 16, 48, 23), fill=(255, 255, 255, 255))
        d.rectangle((28, 16, 36, 48), fill=(255, 255, 255, 255))
        d.ellipse((43, 43, 57, 57), fill=((34, 197, 94, 255) if online else (161, 161, 170, 255)))
        return img

    def _start_tray(self):
        menu = pystray.Menu(
            pystray.MenuItem("Abrir Painel", lambda i, it: self.root.after(0, self.show_window), default=True),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Iniciar", lambda i, it: self.root.after(0, lambda: self._run_guarded(self.cmd_iniciar))),
            pystray.MenuItem("Atualizar", lambda i, it: self.root.after(0, lambda: self._run_guarded(self.cmd_atualizar))),
            pystray.MenuItem("Reiniciar", lambda i, it: self.root.after(0, lambda: self._run_guarded(self.cmd_reiniciar))),
            pystray.MenuItem("Desconectar", lambda i, it: self.root.after(0, lambda: self._run_guarded(self.cmd_desconectar))),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Encerrar Launcher", lambda i, it: self.root.after(0, self.on_close)),
        )
        self.tray_icon = pystray.Icon("TacticsPVP_ComfyLauncher", self._build_tray_image(False), "ComfyUI Server - Tactics PVP", menu)
        threading.Thread(target=self.tray_icon.run, daemon=True).start()

    def _start_ipc_server(self):
        def _serve():
            srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                srv.bind(("127.0.0.1", IPC_PORT))
                srv.listen(5)
                while True:
                    conn, _ = srv.accept()
                    with conn:
                        msg = conn.recv(32)
                        if msg == b"SHOW":
                            self.root.after(0, self.show_window)
            except Exception:
                pass
        threading.Thread(target=_serve, daemon=True).start()

    def hide_to_tray(self):
        self.root.withdraw()

    def show_window(self):
        self._ignore_unmap_until = time.monotonic() + 1.0
        self.root.deiconify()
        self.root.state("normal")
        self.root.lift()
        self.root.focus_force()

    def _on_minimize(self, event):
        if time.monotonic() < getattr(self, "_ignore_unmap_until", 0.0):
            return
        if event.widget is self.root and self.root.state() == "iconic":
            self.root.withdraw()

    def log(self, text):
        def _append():
            self.log_box.configure(state=tk.NORMAL)
            self.log_box.insert(tk.END, text)
            self.log_box.see(tk.END)
            self.log_box.configure(state=tk.DISABLED)
        self.root.after(0, _append)

    def set_light(self, st, msg):
        self.light_state = st
        def _u():
            self.dot_g.configure(fg="#22c55e" if st=="green" else "#3f3f46")
            self.dot_y.configure(fg="#facc15" if st=="yellow" else "#3f3f46")
            self.dot_r.configure(fg="#ef4444" if st=="red" else "#3f3f46")
            self.sem_lbl.configure(text=msg, fg={"green":"#4ade80","yellow":"#fde047","red":"#f87171"}.get(st,"#a1a1aa"))
        self.root.after(0, _u)

    def _tick(self):
        if self.is_online and self.is_busy:
            d = time.time() - self.last_log_ts
            if d >= 600: self.set_light("red", f"Travado/lento ({int(d)}s)")
            elif d >= 30 and self.light_state == "green": self.set_light("yellow", f"Bake/Blender ({int(d)}s)...")
        self.root.after(2000, self._tick)

    def set_status(self, online):
        if self.tray_icon:
            try: self.tray_icon.icon = self._build_tray_image(online)
            except Exception: pass
        self.is_online = online
        if not online: self.is_busy = False; self.set_light("off", "Servidor desligado")
        elif not self.is_busy: self.set_light("green", "Livre e pronto")
        def _upd():
            if online:
                self.status_lbl.configure(text="● ONLINE (8188)", fg="#4ade80")
            else:
                self.status_lbl.configure(text="● OFFLINE", fg="#a1a1aa")
        self.root.after(0, _upd)

    def _port_open(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.4)
            return s.connect_ex(("127.0.0.1", PORT)) == 0

    def _kill_existing(self):
        if self.proc and self.proc.poll() is None:
            try:
                self.proc.terminate()
                self.proc.wait(timeout=3)
            except Exception:
                try: self.proc.kill()
                except Exception: pass
        self.proc = None
        self.is_online = False
        self.is_busy = False
        self.light_state = "off"
        self.last_log_ts = time.time()
        cmd = f'for /f "tokens=5" %a in (\'netstat -aon ^| findstr ":{PORT}" ^| findstr "LISTENING"\') do taskkill /F /T /PID %a'
        subprocess.run(cmd, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=0x08000000)
        for _ in range(25):
            if not self._port_open(): break
            time.sleep(0.2)
        self.set_status(False)

    def _stream_output(self, proc):
        try:
            for line in iter(proc.stdout.readline, ""):
                if not line:
                    break
                self.last_log_ts = time.time(); l = line.lower()
                if "got prompt" in l: self.is_busy = True; self.set_light("green", "Processando rapido")
                elif "prompt executed" in l: self.is_busy = False; self.set_light("green", "Livre e pronto")
                elif any(k in l for k in ["outofmemory","traceback","runtimeerror"]): self.is_busy = False; self.set_light("red", "Erro no log!")
                elif any(k in l for k in ["fetching","download","loading model","tacticspipeline","blender","bake","inpaint","67%"]): self.set_light("yellow", "Etapa pesada / Bake / Blender")
                self.log(re.sub(r"\x1b\[[0-9;]*m", "", line))
        except Exception:
            pass
        for _ in range(25):
            if not self._port_open(): break
            time.sleep(0.2)
        self.set_status(False)
        self.log("[Launcher] Processo do servidor encerrado.\n")

    def _start_process(self, open_tab=False):
        self._kill_existing()
        self.log("[Launcher] Iniciando ComfyUI Server...\n")
        env = os.environ.copy()
        env["PYTHONUNBUFFERED"] = "1"
        self.proc = subprocess.Popen(
            [PYTHON_EXE, "-u", "main.py", "--listen", "127.0.0.1", "--port", str(PORT)],
            cwd=COMFY_DIR,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
            creationflags=0x08000000
        )
        threading.Thread(target=self._stream_output, args=(self.proc,), daemon=True).start()
        for _ in range(45):
            if self._port_open():
                self.set_status(True)
                self.log(f"[Launcher] Servidor online em {URL}\n")
                self.root.after(0, self.hide_to_tray)
                if open_tab:
                    webbrowser.open_new_tab(URL)
                return
            time.sleep(1)
        self.log("[Launcher] Aviso: tempo limite aguardando porta 8188.\n")

    def _run_guarded(self, fn):
        now = time.monotonic()
        if now < self._lock_until:
            return
        self._lock_until = now + 3.0
        for b in self.action_buttons:
            b.configure(state=tk.DISABLED)
        self.root.after(3000, lambda: [b.configure(state=tk.NORMAL) for b in self.action_buttons])
        fn()

    def cmd_iniciar(self):
        threading.Thread(target=self._start_process, args=(True,), daemon=True).start()

    def cmd_atualizar(self):
        self.log("[Atualizar] Validando sintaxe do nodes.py...\n")
        try:
            py_compile.compile(NODES_PY, doraise=True)
            self.log("[Atualizar] OK! Codigo validado sem necessidade de reconexao.\n")
        except Exception as e:
            self.log(f"[Atualizar] ERRO de sintaxe: {e}\n")

    def cmd_reiniciar(self):
        threading.Thread(target=self._start_process, args=(False,), daemon=True).start()

    def cmd_desconectar(self):
        def _disc():
            self.log("[Desconectar] Desligando servidor e fechando aba ComfyUI...\n")
            self._kill_existing()
            ps = "$ws = New-Object -ComObject WScript.Shell; if ($ws.AppActivate('ComfyUI')) { Start-Sleep -Milliseconds 250; $ws.SendKeys('^w') }"
            subprocess.run(["powershell", "-NoProfile", "-Command", ps], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=0x08000000)
            self.log("[Desconectar] Servidor desligado.\n")
        threading.Thread(target=_disc, daemon=True).start()

    def on_close(self):
        if self.tray_icon:
            try: self.tray_icon.stop()
            except Exception: pass
        self._kill_existing()
        self.root.destroy()

if __name__ == "__main__":
    if _notify_existing_instance():
        sys.exit(0)
    root = tk.Tk()
    app = ComfyLauncherApp(root)
    root.mainloop()





