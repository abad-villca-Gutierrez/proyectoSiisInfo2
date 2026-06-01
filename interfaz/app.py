import tkinter as tk
from tkinter import ttk, messagebox
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from repositorio.repositorio_revision import RepositorioRevision
from servicio.registro_revision_servicio import RegistroRevisionServicio
from servicio.revision_servicio import RevisionServicio

# ─── Paleta ───────────────────────────────────────────────────────────────────
BG       = "#0d1117"
PANEL    = "#161b22"
CARD     = "#21262d"
ACCENT   = "#58a6ff"
SUCCESS  = "#3fb950"
DANGER   = "#f85149"
WARNING  = "#d29922"
TEXT     = "#e6edf3"
MUTED    = "#8b949e"
BORDER   = "#30363d"
FH       = ("Consolas", 12, "bold")
FB       = ("Consolas", 10)
FM       = ("Consolas", 9)

# ─── Helpers de estilo ────────────────────────────────────────────────────────
def entry_style():
    return dict(font=FB, bg=CARD, fg=TEXT, insertbackground=TEXT,
                relief="flat", bd=8, highlightthickness=1,
                highlightbackground=BORDER, highlightcolor=ACCENT)

def btn(parent, text, color, cmd):
    return tk.Button(parent, text=text, font=FH,
                     bg=color, fg="white", activebackground=color,
                     relief="flat", cursor="hand2", padx=14, pady=8,
                     command=cmd)

# ══════════════════════════════════════════════════════════════════════════════
# FORMULARIO REVISIÓN  (US1)
# ══════════════════════════════════════════════════════════════════════════════
class FormularioRevision(tk.Frame):
    """Captura título y descripción, valida y registra. (CRC US1)"""

    def __init__(self, parent, servicio, on_cambio):
        super().__init__(parent, bg=BG)
        self.servicio  = servicio
        self.on_cambio = on_cambio
        self._build()

    def _build(self):
        # ── Cabecera
        hdr = tk.Frame(self, bg=PANEL)
        hdr.pack(fill="x", padx=20, pady=(18, 10))
        tk.Label(hdr, text="◈  NUEVA REVISIÓN", font=FH,
                 bg=PANEL, fg=ACCENT, pady=12).pack(side="left", padx=14)

        # ── Título
        form = tk.Frame(self, bg=BG)
        form.pack(fill="x", padx=20)
        tk.Label(form, text="Título *", font=FB, bg=BG, fg=MUTED).pack(anchor="w")
        self.e_titulo = tk.Entry(form, **entry_style(), width=70)
        self.e_titulo.pack(fill="x", pady=(2, 0))
        self.lbl_err_titulo = tk.Label(form, text="", font=FM, bg=BG, fg=DANGER)
        self.lbl_err_titulo.pack(anchor="w")

        # ── Descripción
        tk.Label(form, text="Descripción *", font=FB, bg=BG, fg=MUTED).pack(anchor="w", pady=(10,0))
        self.e_desc = tk.Text(form, font=FB, bg=CARD, fg=TEXT, insertbackground=TEXT,
                              relief="flat", bd=8, height=4, wrap="word",
                              highlightthickness=1, highlightbackground=BORDER,
                              highlightcolor=ACCENT)
        self.e_desc.pack(fill="x", pady=(2, 0))
        self.lbl_err_desc = tk.Label(form, text="", font=FM, bg=BG, fg=DANGER)
        self.lbl_err_desc.pack(anchor="w")

        # ── Botón
        bf = tk.Frame(self, bg=BG)
        bf.pack(anchor="w", padx=20, pady=(10, 16))
        btn(bf, "  + REGISTRAR REVISIÓN  ", ACCENT, self._registrar).pack(side="left")

        # ── Listado
        tk.Label(self, text="REVISIONES REGISTRADAS", font=FH,
                 bg=BG, fg=MUTED).pack(anchor="w", padx=20, pady=(4, 4))
        self.tree = self._make_tree(("titulo", "descripcion", "estado"),
                                    ("Título", "Descripción", "Estado"),
                                    (220, 390, 130))
        self.tree.pack(fill="both", expand=True, padx=20, pady=(0,16))

    def _registrar(self):
        titulo = self.e_titulo.get().strip()
        desc   = self.e_desc.get("1.0", "end").strip()
        ok = True
        if not titulo:
            self.lbl_err_titulo.config(text="⚠ El título no puede estar vacío.")
            ok = False
        else:
            self.lbl_err_titulo.config(text="")
        if not desc:
            self.lbl_err_desc.config(text="⚠ La descripción no puede estar vacía.")
            ok = False
        else:
            self.lbl_err_desc.config(text="")
        if not ok:
            return
        try:
            self.servicio.registrar(titulo, desc)
            self.e_titulo.delete(0, "end")
            self.e_desc.delete("1.0", "end")
            self.on_cambio()
            messagebox.showinfo("Registro exitoso", "✅ Revisión registrada con estado 'Pendiente'.")
        except ValueError as e:
            messagebox.showerror("Error de validación", str(e))

    def refrescar(self, revisiones):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for r in revisiones:
            self.tree.insert("", "end",
                             values=(r.titulo, r.descripcion, r.estado),
                             tags=(r.estado.lower(),))
        _colorear(self.tree)

    def _make_tree(self, cols, headers, widths):
        t = ttk.Treeview(self, columns=cols, show="headings", height=8)
        _estilo_tree()
        for col, hdr, w in zip(cols, headers, widths):
            t.heading(col, text=hdr)
            t.column(col, width=w, anchor="w")
        return t


# ══════════════════════════════════════════════════════════════════════════════
# FORMULARIO GESTIÓN REVISIÓN  (US2)
# ══════════════════════════════════════════════════════════════════════════════
class FormularioGestionRevision(tk.Frame):
    """Muestra revisiones, permite aprobar o rechazar. (CRC US2)"""

    def __init__(self, parent, servicio, on_cambio):
        super().__init__(parent, bg=BG)
        self.servicio  = servicio
        self.on_cambio = on_cambio
        self._build()

    def _build(self):
        # ── Cabecera
        hdr = tk.Frame(self, bg=PANEL)
        hdr.pack(fill="x", padx=20, pady=(18, 10))
        tk.Label(hdr, text="◈  GESTIÓN DE REVISIONES", font=FH,
                 bg=PANEL, fg=ACCENT, pady=12).pack(side="left", padx=14)

        # ── Listado
        tk.Label(self, text="SELECCIONA UNA REVISIÓN", font=FH,
                 bg=BG, fg=MUTED).pack(anchor="w", padx=20, pady=(4,4))

        cols    = ("_id", "titulo", "descripcion", "estado")
        headers = ("ID",  "Título", "Descripción", "Estado")
        widths  = (0,     220,      370,            130)
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=10)
        _estilo_tree()
        for col, hdr_txt, w in zip(cols, headers, widths):
            self.tree.heading(col, text=hdr_txt)
            self.tree.column(col, width=w, anchor="w", stretch=(col != "_id"))
        self.tree.column("_id", width=0, stretch=False, minwidth=0)
        self.tree.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        # ── Botones
        bf = tk.Frame(self, bg=BG)
        bf.pack(anchor="w", padx=20, pady=(0, 20))
        btn(bf, "  ✔  APROBAR  ",  SUCCESS, self._aprobar ).pack(side="left", padx=(0,10))
        btn(bf, "  ✖  RECHAZAR  ", DANGER,  self._rechazar).pack(side="left")

    def _aprobar(self):
        self._procesar("aprobar")

    def _rechazar(self):
        self._procesar("rechazar")

    def _procesar(self, accion):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Atención", "Selecciona una revisión de la lista.")
            return
        id_rev = self.tree.item(sel[0])["values"][0]
        try:
            if accion == "aprobar":
                self.servicio.aprobar(id_rev)
                messagebox.showinfo("Éxito", "✅ Revisión aprobada.")
            else:
                self.servicio.rechazar(id_rev)
                messagebox.showinfo("Éxito", "❌ Revisión rechazada.")
            self.on_cambio()
        except Exception as e:
            messagebox.showerror("No permitido", str(e))

    def refrescar(self, revisiones):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for r in revisiones:
            self.tree.insert("", "end",
                             values=(r.id, r.titulo, r.descripcion, r.estado),
                             tags=(r.estado.lower(),))
        _colorear(self.tree)


# ══════════════════════════════════════════════════════════════════════════════
# APP PRINCIPAL
# ══════════════════════════════════════════════════════════════════════════════
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Revisión de Código — TDD + XP")
        self.geometry("820x640")
        self.configure(bg=BG)
        self.resizable(False, False)

        repo = RepositorioRevision()
        self.svc_registro = RegistroRevisionServicio(repo)
        self.svc_gestion  = RevisionServicio(repo)
        self.repo         = repo

        self._build_header()
        self._build_tabs()
        self._refrescar()

    def _build_header(self):
        hdr = tk.Frame(self, bg=ACCENT, height=46)
        hdr.pack(fill="x")
        tk.Label(hdr, text="  ◈  CODE REVIEW SYSTEM",
                 font=("Consolas", 13, "bold"),
                 bg=ACCENT, fg=BG, pady=10).pack(side="left", padx=10)
        tk.Label(hdr, text="TDD · XP · Python  ",
                 font=FM, bg=ACCENT, fg=BG).pack(side="right")

    def _build_tabs(self):
        s = ttk.Style(self)
        s.theme_use("clam")
        s.configure("TNotebook",       background=BG,    borderwidth=0)
        s.configure("TNotebook.Tab",   background=PANEL, foreground=MUTED,
                    font=FB, padding=[16, 8])
        s.map("TNotebook.Tab",
              background=[("selected", CARD)],
              foreground=[("selected", ACCENT)])

        nb = ttk.Notebook(self)
        nb.pack(fill="both", expand=True)
        nb.bind("<<NotebookTabChanged>>", lambda _: self._refrescar())

        self.form_registro = FormularioRevision(nb, self.svc_registro, self._refrescar)
        self.form_gestion  = FormularioGestionRevision(nb, self.svc_gestion, self._refrescar)

        nb.add(self.form_registro, text="  📝  Registrar Revisión  ")
        nb.add(self.form_gestion,  text="  ✅  Aprobar / Rechazar  ")

    def _refrescar(self):
        revisiones = self.repo.obtener_todas()
        self.form_registro.refrescar(revisiones)
        self.form_gestion.refrescar(revisiones)


# ─── Helpers globales ─────────────────────────────────────────────────────────
def _estilo_tree():
    s = ttk.Style()
    s.configure("Treeview",
                background=CARD, fieldbackground=CARD,
                foreground=TEXT, font=FM, rowheight=26, borderwidth=0)
    s.configure("Treeview.Heading",
                background=PANEL, foreground=ACCENT, font=FB, relief="flat")
    s.map("Treeview", background=[("selected", BORDER)])

def _colorear(tree):
    tree.tag_configure("pendiente", foreground=WARNING)
    tree.tag_configure("aprobada",  foreground=SUCCESS)
    tree.tag_configure("rechazada", foreground=DANGER)


if __name__ == "__main__":
    App().mainloop()
