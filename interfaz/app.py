import tkinter as tk
from tkinter import ttk, messagebox
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from repositorio.repositorio_revisiones import RepositorioRevisiones
from servicio.registro_revision_servicio import RegistroRevisionServicio
from servicio.gestor_de_revisiones import GestorDeRevisiones

# ─── Colores y fuentes ──────────────────────────────────────────────────────
BG        = "#0f0f1a"
PANEL     = "#1a1a2e"
CARD      = "#16213e"
ACCENT    = "#e94560"
SUCCESS   = "#0f9b58"
WARNING   = "#f5a623"
TEXT      = "#eaeaea"
MUTED     = "#7a7a9d"
BORDER    = "#2a2a4a"
FONT_HEAD = ("Courier New", 13, "bold")
FONT_BODY = ("Courier New", 10)
FONT_MONO = ("Courier New", 9)

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Revisión de Código")
        self.geometry("900x640")
        self.configure(bg=BG)
        self.resizable(False, False)

        self.repositorio = RepositorioRevisiones()
        self.servicio    = RegistroRevisionServicio(self.repositorio)
        self.gestor      = GestorDeRevisiones(self.repositorio)

        self._build_header()
        self._build_tabs()

    # ── Header ────────────────────────────────────────────────────────────────
    def _build_header(self):
        hdr = tk.Frame(self, bg=ACCENT, height=48)
        hdr.pack(fill="x")
        tk.Label(hdr, text="◈  CODE REVIEW SYSTEM",
                 font=("Courier New", 14, "bold"),
                 bg=ACCENT, fg="white", pady=10).pack(side="left", padx=20)
        tk.Label(hdr, text="TDD · XP · Python",
                 font=FONT_MONO, bg=ACCENT, fg="white").pack(side="right", padx=20)

    # ── Notebook / Tabs ───────────────────────────────────────────────────────
    def _build_tabs(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TNotebook",            background=BG,    borderwidth=0)
        style.configure("TNotebook.Tab",        background=PANEL, foreground=MUTED,
                        font=FONT_BODY, padding=[16, 8])
        style.map("TNotebook.Tab",
                  background=[("selected", CARD)],
                  foreground=[("selected", ACCENT)])

        nb = ttk.Notebook(self)
        nb.pack(fill="both", expand=True, padx=0, pady=0)

        self.tab_registro = tk.Frame(nb, bg=BG)
        self.tab_revisor  = tk.Frame(nb, bg=BG)
        nb.add(self.tab_registro, text="  📝  Registrar Revisión  ")
        nb.add(self.tab_revisor,  text="  ✅  Aprobar / Rechazar  ")

        nb.bind("<<NotebookTabChanged>>", lambda e: self._refrescar_listado())

        self._build_tab_registro()
        self._build_tab_revisor()

    # ══════════════════════════════════════════════════════════════════════════
    # TAB 1 — Registrar
    # ══════════════════════════════════════════════════════════════════════════
    def _build_tab_registro(self):
        p = self.tab_registro

        # Formulario
        form = tk.Frame(p, bg=CARD, bd=0)
        form.pack(fill="x", padx=24, pady=(20, 10))

        tk.Label(form, text="NUEVA REVISIÓN", font=FONT_HEAD,
                 bg=CARD, fg=ACCENT).grid(row=0, column=0, columnspan=2,
                                          sticky="w", padx=16, pady=(14, 6))

        # Título
        tk.Label(form, text="Título *", font=FONT_BODY,
                 bg=CARD, fg=MUTED).grid(row=1, column=0, sticky="w", padx=16, pady=(4,0))
        self.entry_titulo = tk.Entry(form, font=FONT_BODY,
                                     bg=PANEL, fg=TEXT, insertbackground=TEXT,
                                     relief="flat", bd=6, width=60)
        self.entry_titulo.grid(row=2, column=0, padx=16, pady=(2,6), sticky="ew")
        self.lbl_err_titulo = tk.Label(form, text="", font=FONT_MONO,
                                       bg=CARD, fg=ACCENT)
        self.lbl_err_titulo.grid(row=3, column=0, sticky="w", padx=16)

        # Descripción
        tk.Label(form, text="Descripción *", font=FONT_BODY,
                 bg=CARD, fg=MUTED).grid(row=4, column=0, sticky="w", padx=16, pady=(8,0))
        self.entry_desc = tk.Text(form, font=FONT_BODY,
                                   bg=PANEL, fg=TEXT, insertbackground=TEXT,
                                   relief="flat", bd=6, width=60, height=4,
                                   wrap="word")
        self.entry_desc.grid(row=5, column=0, padx=16, pady=(2,6), sticky="ew")
        self.lbl_err_desc = tk.Label(form, text="", font=FONT_MONO,
                                     bg=CARD, fg=ACCENT)
        self.lbl_err_desc.grid(row=6, column=0, sticky="w", padx=16)

        form.columnconfigure(0, weight=1)

        # Botón
        btn_frame = tk.Frame(p, bg=BG)
        btn_frame.pack(fill="x", padx=24, pady=(0, 10))
        tk.Button(btn_frame, text="  REGISTRAR REVISIÓN  ",
                  font=FONT_HEAD, bg=ACCENT, fg="white",
                  activebackground="#c73652", activeforeground="white",
                  relief="flat", cursor="hand2", pady=8,
                  command=self._registrar).pack(side="left")

        # Listado
        tk.Label(p, text="REVISIONES REGISTRADAS",
                 font=FONT_HEAD, bg=BG, fg=MUTED).pack(anchor="w", padx=24, pady=(10, 4))

        cols = ("titulo", "descripcion", "estado")
        self.tree_reg = ttk.Treeview(p, columns=cols, show="headings", height=8)
        self._estilo_tree(self.tree_reg)
        self.tree_reg.heading("titulo",      text="Título")
        self.tree_reg.heading("descripcion", text="Descripción")
        self.tree_reg.heading("estado",      text="Estado")
        self.tree_reg.column("titulo",      width=200)
        self.tree_reg.column("descripcion", width=430)
        self.tree_reg.column("estado",      width=120, anchor="center")
        self.tree_reg.pack(fill="x", padx=24, pady=(0, 12))

        self._refrescar_listado()

    def _registrar(self):
        titulo = self.entry_titulo.get().strip()
        desc   = self.entry_desc.get("1.0", "end").strip()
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
            self.entry_titulo.delete(0, "end")
            self.entry_desc.delete("1.0", "end")
            self._refrescar_listado()
            messagebox.showinfo("Éxito", "✅ Revisión registrada con estado 'Pendiente'.")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    # ══════════════════════════════════════════════════════════════════════════
    # TAB 2 — Aprobar / Rechazar
    # ══════════════════════════════════════════════════════════════════════════
    def _build_tab_revisor(self):
        p = self.tab_revisor

        # Campo revisor
        top = tk.Frame(p, bg=CARD)
        top.pack(fill="x", padx=24, pady=(20, 8))
        tk.Label(top, text="Tu nombre (revisor):", font=FONT_BODY,
                 bg=CARD, fg=MUTED).pack(side="left", padx=12, pady=10)
        self.entry_revisor = tk.Entry(top, font=FONT_BODY,
                                      bg=PANEL, fg=TEXT, insertbackground=TEXT,
                                      relief="flat", bd=6, width=30)
        self.entry_revisor.pack(side="left", padx=8, pady=10)

        # Listado
        tk.Label(p, text="REVISIONES PENDIENTES",
                 font=FONT_HEAD, bg=BG, fg=MUTED).pack(anchor="w", padx=24, pady=(8, 4))

        cols = ("id", "titulo", "descripcion", "estado")
        self.tree_rev = ttk.Treeview(p, columns=cols, show="headings", height=10)
        self._estilo_tree(self.tree_rev)
        self.tree_rev.heading("id",          text="ID")
        self.tree_rev.heading("titulo",      text="Título")
        self.tree_rev.heading("descripcion", text="Descripción")
        self.tree_rev.heading("estado",      text="Estado")
        self.tree_rev.column("id",          width=0, stretch=False)   # oculto
        self.tree_rev.column("titulo",      width=220)
        self.tree_rev.column("descripcion", width=370)
        self.tree_rev.column("estado",      width=110, anchor="center")
        self.tree_rev.pack(fill="x", padx=24, pady=(0, 10))

        # Botones
        btn_f = tk.Frame(p, bg=BG)
        btn_f.pack(padx=24, pady=4, anchor="w")
        tk.Button(btn_f, text="  ✔  APROBAR  ",
                  font=FONT_HEAD, bg=SUCCESS, fg="white",
                  activebackground="#0a7a45", relief="flat",
                  cursor="hand2", pady=8,
                  command=self._aprobar).pack(side="left", padx=(0, 10))
        tk.Button(btn_f, text="  ✖  RECHAZAR  ",
                  font=FONT_HEAD, bg=WARNING, fg="white",
                  activebackground="#c47d0a", relief="flat",
                  cursor="hand2", pady=8,
                  command=self._rechazar).pack(side="left")

        self._refrescar_listado()

    def _aprobar(self):
        self._procesar("aprobar")

    def _rechazar(self):
        self._procesar("rechazar")

    def _procesar(self, accion):
        seleccion = self.tree_rev.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Selecciona una revisión de la lista.")
            return
        revisor = self.entry_revisor.get().strip()
        if not revisor:
            messagebox.showwarning("Atención", "Ingresa tu nombre como revisor.")
            return
        id_rev = self.tree_rev.item(seleccion[0])["values"][0]
        try:
            if accion == "aprobar":
                self.gestor.aprobar(id_rev, revisor)
                messagebox.showinfo("Éxito", "✅ Revisión aprobada.")
            else:
                self.gestor.rechazar(id_rev, revisor)
                messagebox.showinfo("Éxito", "❌ Revisión rechazada.")
            self._refrescar_listado()
        except Exception as e:
            messagebox.showerror("No permitido", str(e))

    # ── Helpers ───────────────────────────────────────────────────────────────
    def _refrescar_listado(self):
        revisiones = self.repositorio.obtener_todas()

        # Tab 1
        for i in self.tree_reg.get_children():
            self.tree_reg.delete(i)
        for r in revisiones:
            tag = r.estado.lower()
            self.tree_reg.insert("", "end",
                                 values=(r.titulo, r.descripcion, r.estado),
                                 tags=(tag,))

        # Tab 2
        for i in self.tree_rev.get_children():
            self.tree_rev.delete(i)
        for r in revisiones:
            tag = r.estado.lower()
            self.tree_rev.insert("", "end",
                                 values=(r.id, r.titulo, r.descripcion, r.estado),
                                 tags=(tag,))

        # Colores por estado
        for tree in (self.tree_reg, self.tree_rev):
            tree.tag_configure("pendiente", foreground="#f5a623")
            tree.tag_configure("aprobada",  foreground="#0f9b58")
            tree.tag_configure("rechazada", foreground="#e94560")

    def _estilo_tree(self, tree):
        style = ttk.Style()
        style.configure("Treeview",
                        background=CARD, fieldbackground=CARD,
                        foreground=TEXT, font=FONT_MONO,
                        rowheight=26, borderwidth=0)
        style.configure("Treeview.Heading",
                        background=PANEL, foreground=ACCENT,
                        font=FONT_BODY, relief="flat")
        style.map("Treeview", background=[("selected", BORDER)])


if __name__ == "__main__":
    app = App()
    app.mainloop()
