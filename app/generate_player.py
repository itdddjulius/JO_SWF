import os
import shutil
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox

PROJECT_TITLE = "Responsive SWF Player"
AUTHOR_NAME = "Julius Olatokunbo"
AUTHOR_URL = "https://raiiarcomio.com"
CONTACT_URL = "https://raiiarcomio.com/contact2"


def build_html(swf_filename: str) -> str:
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{PROJECT_TITLE}</title>

  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet" />
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css" />

  <style>
    html, body {{
      height: 100%;
      margin: 0;
      background: #000 !important;
      color: #fff !important;
      font-family: "Segoe UI", Arial, sans-serif;
    }}
    body {{
      display: flex;
      flex-direction: column;
      min-height: 100vh;
    }}
    main {{ flex: 1 0 auto; }}
    .navbar {{ background: #000 !important; border-bottom: 2px solid #28a745; }}
    .nav-link, .navbar-brand {{ color: #fff !important; }}
    .nav-link:hover, .navbar-brand:hover {{ color: #28a745 !important; }}
    .btn-green {{ background: #28a745; color: #000; font-weight: 700; border: none; }}
    .btn-green:hover {{ background: #218838; color: #fff; }}
    .btn-outline-green {{ border: 1px solid #28a745; color: #28a745; background: transparent; }}
    .btn-outline-green:hover {{ background: #28a745; color: #000; }}
    .card, .modal-content {{ background: #111 !important; color: #fff !important; border-color: #28a745 !important; }}
    .hero-box {{ border: 1px solid #28a745; border-radius: 18px; background: #0f0f0f; padding: 1.25rem; box-shadow: 0 0 18px rgba(40, 167, 69, 0.15); }}
    .player-shell {{ border: 2px solid #28a745; border-radius: 18px; background: #050505; min-height: 300px; display: flex; align-items: center; justify-content: center; padding: 1rem; overflow: hidden; }}
    #ruffle-container {{ width: 100%; min-height: 260px; display: flex; align-items: center; justify-content: center; }}
    #ruffle-container ruffle-player,
    #ruffle-container embed,
    #ruffle-container object,
    #ruffle-container canvas {{ width: 100% !important; max-width: 100%; height: auto !important; min-height: 260px; aspect-ratio: 4 / 3; border-radius: 12px; }}
    .footer-link {{ color: #28a745 !important; text-decoration: none; }}
    .footer-link:hover {{ text-decoration: underline; }}
    footer {{ background: #000; border-top: 2px solid #28a745; margin-top: 2rem; padding: 1.25rem 0; }}
    .always-visible-menu {{ display: flex; flex-wrap: wrap; gap: 0.75rem 1rem; align-items: center; justify-content: flex-end; }}
    .hamburger-panel {{ display: none; background: #0b0b0b; border-top: 1px solid #28a745; border-bottom: 1px solid #28a745; }}
    .hamburger-panel.open {{ display: block; }}
    .status-chip {{ display: inline-block; border: 1px solid #28a745; border-radius: 999px; padding: 0.35rem 0.8rem; color: #28a745; margin-right: 0.5rem; margin-bottom: 0.5rem; }}
    @media (max-width: 768px) {{
      .nav-row {{ flex-direction: column; align-items: flex-start !important; gap: 0.8rem; }}
      .always-visible-menu {{ justify-content: flex-start; }}
    }}
  </style>
</head>
<body>
  <nav class="navbar sticky-top py-3">
    <div class="container">
      <div class="d-flex w-100 justify-content-between align-items-center nav-row">
        <a class="navbar-brand fw-bold" href="#">
          <i class="fa-solid fa-film text-success me-2"></i>{PROJECT_TITLE}
        </a>
        <div class="always-visible-menu">
          <a href="#" class="nav-link" id="navHome">Home</a>
          <a href="#" class="nav-link" id="navPlayer">Player</a>
          <a href="#" class="nav-link" id="navAbout">About</a>
          <a href="#" class="nav-link" id="navContact">Contact</a>
          <button class="btn btn-outline-green btn-sm" id="menuToggleBtn" type="button">
            <i class="fa-solid fa-bars"></i>
          </button>
        </div>
      </div>
    </div>
  </nav>

  <div id="hamburgerPanel" class="hamburger-panel">
    <div class="container py-3">
      <div class="row g-3">
        <div class="col-md-4"><div class="card border-success h-100"><div class="card-body"><h5 class="text-success"><i class="fa-solid fa-circle-info me-2"></i>Menu Panel</h5><p class="mb-0">The navbar links stay visible at all times. Clicking the three lines opens this extra panel instead of hiding the menu items.</p></div></div></div>
        <div class="col-md-4"><div class="card border-success h-100"><div class="card-body"><h5 class="text-success"><i class="fa-solid fa-mobile-screen me-2"></i>Responsive</h5><p class="mb-0">Bootstrap, Tailwind, and Font Awesome are included for responsive layout and icons.</p></div></div></div>
        <div class="col-md-4"><div class="card border-success h-100"><div class="card-body"><h5 class="text-success"><i class="fa-solid fa-bolt me-2"></i>SWF Loader</h5><p class="mb-0">Ruffle loads the SWF into the player container using JavaScript after page load.</p></div></div></div>
      </div>
    </div>
  </div>

  <main class="container my-4">
    <div class="row g-4">
      <div class="col-12">
        <div class="hero-box">
          <h1 class="h3 text-success mb-3"><i class="fa-solid fa-play me-2"></i>SWF Playback with Ruffle</h1>
          <p class="mb-3">This generated page uses a modern HTML shell around a SWF file and loads it through Ruffle.</p>
          <div class="mb-2">
            <span class="status-chip">BLACK background</span>
            <span class="status-chip">WHITE text</span>
            <span class="status-chip">GREEN buttons</span>
            <span class="status-chip">Responsive layout</span>
          </div>
        </div>
      </div>
      <div class="col-12">
        <div class="player-shell"><div id="ruffle-container"><p class="text-white-50 mb-0">Loading SWF player...</p></div></div>
      </div>
      <div class="col-12">
        <div class="d-flex flex-wrap gap-2">
          <button class="btn btn-green" id="reloadBtn"><i class="fa-solid fa-rotate-right me-2"></i>Reload SWF</button>
          <button class="btn btn-outline-green" id="contactBtn"><i class="fa-solid fa-envelope me-2"></i>Contact</button>
        </div>
      </div>
    </div>
  </main>

  <footer>
    <div class="container">
      <div class="row align-items-center text-center text-md-start">
        <div class="col-md-6 mb-2 mb-md-0">
          <a href="#" class="footer-link me-3" id="footerHome">Home</a>
          <a href="#" class="footer-link me-3" id="footerPlayer">Player</a>
          <a href="#" class="footer-link me-3" id="footerAbout">About</a>
          <a href="#" class="footer-link" id="footerContact">CONTACT</a>
        </div>
        <div class="col-md-6 text-md-end">
          <span>Another Website by <a href="{AUTHOR_URL}" target="_blank" class="footer-link fw-bold">{AUTHOR_NAME}</a></span>
        </div>
      </div>
    </div>
  </footer>

  <div class="modal fade" id="contactModal" tabindex="-1" aria-hidden="true">
    <div class="modal-dialog modal-dialog-scrollable">
      <div class="modal-content">
        <div class="modal-header border-success">
          <h5 class="modal-title text-success"><i class="fa-solid fa-envelope-open-text me-2"></i>Contact</h5>
          <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
        </div>
        <div class="modal-body">
          <p>Open the contact page in a new tab.</p>
          <a href="{CONTACT_URL}" target="_blank" class="btn btn-green w-100"><i class="fa-solid fa-up-right-from-square me-2"></i>Open Contact Page</a>
        </div>
        <div class="modal-footer border-success"><button type="button" class="btn btn-outline-green" data-bs-dismiss="modal">Close</button></div>
      </div>
    </div>
  </div>

  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
  <script>
    const contactModal = new bootstrap.Modal(document.getElementById("contactModal"));
    const hamburgerPanel = document.getElementById("hamburgerPanel");
    const swfPath = "./{swf_filename}";

    function openContactModal(event) {{ if (event) event.preventDefault(); contactModal.show(); }}
    function scrollTopSafe(event) {{ if (event) event.preventDefault(); window.scrollTo({{ top: 0, behavior: "smooth" }}); }}

    function initRufflePlayer() {{
      const container = document.getElementById("ruffle-container");
      container.innerHTML = '<p class="text-white-50 mb-0">Preparing player...</p>';
      window.RufflePlayer = window.RufflePlayer || {{}};
      const start = () => {{
        const latest = window.RufflePlayer.newest();
        const player = latest.createPlayer();
        player.style.width = "100%";
        player.style.maxWidth = "100%";
        player.style.height = "auto";
        container.innerHTML = "";
        container.appendChild(player);
        player.ruffle().load(swfPath);
      }};
      if (window.RufflePlayer && typeof window.RufflePlayer.newest === "function") start();
      else setTimeout(start, 600);
    }}

    document.getElementById("menuToggleBtn").addEventListener("click", () => hamburgerPanel.classList.toggle("open"));
    document.getElementById("reloadBtn").addEventListener("click", initRufflePlayer);
    document.getElementById("contactBtn").addEventListener("click", openContactModal);
    document.getElementById("navContact").addEventListener("click", openContactModal);
    document.getElementById("footerContact").addEventListener("click", openContactModal);
    document.getElementById("navHome").addEventListener("click", scrollTopSafe);
    document.getElementById("navPlayer").addEventListener("click", scrollTopSafe);
    document.getElementById("navAbout").addEventListener("click", scrollTopSafe);
    document.getElementById("footerHome").addEventListener("click", scrollTopSafe);
    document.getElementById("footerPlayer").addEventListener("click", scrollTopSafe);
    document.getElementById("footerAbout").addEventListener("click", scrollTopSafe);
    window.addEventListener("DOMContentLoaded", initRufflePlayer);
  </script>
  <script src="https://unpkg.com/@ruffle-rs/ruffle"></script>
</body>
</html>
'''


def generate_html_with_ruffle(source_swf: str, destination_dir: str) -> Path:
    source_path = Path(source_swf).expanduser().resolve()
    if not source_path.exists():
        raise FileNotFoundError(f"SWF file not found: {source_path}")
    if source_path.suffix.lower() != ".swf":
        raise ValueError("FIELD1 must point to a .swf file")

    destination_path = Path(destination_dir).expanduser().resolve()
    destination_path.mkdir(parents=True, exist_ok=True)

    copied_swf_path = destination_path / source_path.name
    shutil.copy2(source_path, copied_swf_path)

    output_html = destination_path / "index.html"
    output_html.write_text(build_html(source_path.name), encoding="utf-8")
    return output_html


class GeneratorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("SWF to HTML5 Generator")
        self.root.geometry("840x340")
        self.root.minsize(760, 300)
        self.root.configure(bg="#0b0b0b")

        self.field1_var = tk.StringVar()
        self.field2_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Ready. Select a local SWF file in FIELD1 and a local directory in FIELD2, then click GENERATE.")

        self._build_ui()

    def _build_ui(self) -> None:
        outer = tk.Frame(self.root, bg="#0b0b0b", padx=18, pady=18)
        outer.pack(fill="both", expand=True)

        tk.Label(outer, text="SWF to HTML5 Generator", fg="#28a745", bg="#0b0b0b", font=("Segoe UI", 18, "bold")).pack(anchor="w", pady=(0, 12))
        tk.Label(outer, text="FIELD1 = select a local SWF file | FIELD2 = select a local destination directory | GENERATE = create index.html + copy the SWF", fg="#ffffff", bg="#0b0b0b", font=("Segoe UI", 10), wraplength=780, justify="left").pack(anchor="w", pady=(0, 16))

        field1_row = tk.Frame(outer, bg="#0b0b0b")
        field1_row.pack(fill="x", pady=(0, 10))
        tk.Label(field1_row, text="FIELD1", fg="#28a745", bg="#0b0b0b", width=10, anchor="w", font=("Segoe UI", 11, "bold")).pack(side="left")
        tk.Entry(field1_row, textvariable=self.field1_var, bg="#111111", fg="#ffffff", insertbackground="#ffffff", relief="solid", width=70).pack(side="left", fill="x", expand=True, padx=(0, 8))
        tk.Button(field1_row, text="Select Local File", command=self.browse_file, bg="#28a745", fg="#000000", activebackground="#218838", activeforeground="#ffffff", relief="flat", padx=14, pady=6).pack(side="left")

        field2_row = tk.Frame(outer, bg="#0b0b0b")
        field2_row.pack(fill="x", pady=(0, 18))
        tk.Label(field2_row, text="FIELD2", fg="#28a745", bg="#0b0b0b", width=10, anchor="w", font=("Segoe UI", 11, "bold")).pack(side="left")
        tk.Entry(field2_row, textvariable=self.field2_var, bg="#111111", fg="#ffffff", insertbackground="#ffffff", relief="solid", width=70).pack(side="left", fill="x", expand=True, padx=(0, 8))
        tk.Button(field2_row, text="Select Local Dir", command=self.browse_dir, bg="#28a745", fg="#000000", activebackground="#218838", activeforeground="#ffffff", relief="flat", padx=14, pady=6).pack(side="left")

        actions = tk.Frame(outer, bg="#0b0b0b")
        actions.pack(fill="x", pady=(0, 14))
        tk.Button(actions, text="GENERATE", command=self.generate, bg="#28a745", fg="#000000", activebackground="#218838", activeforeground="#ffffff", relief="flat", padx=22, pady=10, font=("Segoe UI", 11, "bold")).pack(side="left")

        tk.Label(outer, textvariable=self.status_var, fg="#ffffff", bg="#0b0b0b", justify="left", wraplength=790, font=("Segoe UI", 10)).pack(anchor="w")

    def browse_file(self) -> None:
        selected = filedialog.askopenfilename(title="Select SWF file", filetypes=[("SWF files", "*.swf"), ("All files", "*.*")])
        if selected:
            self.field1_var.set(selected)
            self.status_var.set(f"Selected local SWF file:\n{selected}")

    def browse_dir(self) -> None:
        selected = filedialog.askdirectory(title="Select destination directory")
        if selected:
            self.field2_var.set(selected)
            self.status_var.set(f"Selected local destination directory:\n{selected}")

    def generate(self) -> None:
        source = self.field1_var.get().strip()
        dest = self.field2_var.get().strip()

        if not source:
            messagebox.showerror("Missing FIELD1", "Please select a local SWF file in FIELD1.")
            return
        if not dest:
            messagebox.showerror("Missing FIELD2", "Please select a local destination directory in FIELD2.")
            return

        try:
            output_html = generate_html_with_ruffle(source, dest)
            self.status_var.set(f"Success. Generated HTML at:\n{output_html}\n\nThe selected SWF file was copied into the same destination directory.")
            messagebox.showinfo("Generated", f"index.html created successfully:\n{output_html}")
        except Exception as exc:
            self.status_var.set(f"Error: {exc}")
            messagebox.showerror("Generation failed", str(exc))


def run_gui() -> None:
    root = tk.Tk()
    GeneratorApp(root)
    root.mainloop()


def run_headless_from_env() -> None:
    source = os.getenv("SWF_PATH", "").strip()
    destination = os.getenv("OUTPUT_DIR", "").strip()
    if not source or not destination:
        raise ValueError("SWF_PATH and OUTPUT_DIR environment variables are required for headless mode")
    output_html = generate_html_with_ruffle(source, destination)
    print(f"Generated HTML at: {output_html}")


if __name__ == "__main__":
    use_headless = os.getenv("HEADLESS_MODE", "0").strip() == "1"
    if use_headless:
        run_headless_from_env()
    else:
        run_gui()
