
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from merger_logic import merge_files, save_table, MergeError


class ExcelMergeApp(tk.Tk):
    """
    Simple desktop app:
    - User selects two Excel/CSV files
    - App merges them on UPRN with an inner join
    - User selects where to save CSV/Excel result
    """

    def __init__(self):
        super().__init__()

        self.title("UPRN Excel Merge Tool")
        self.geometry("650x300")
        self.resizable(False, False)

        container = ttk.Frame(self, padding=15)
        container.pack(fill="both", expand=True)

        # Variables
        self.file1_var = tk.StringVar()
        self.file2_var = tk.StringVar()
        self.output_var = tk.StringVar()

        # Build UI
        self._build_file_select_section(container)
        self._build_actions_section(container)
        self._build_status_section(container)

    # ---------------- UI sections ----------------

    def _build_file_select_section(self, parent: ttk.Frame) -> None:
        group = ttk.LabelFrame(parent, text="Files", padding=10)
        group.pack(fill="x", pady=(0, 10))

        # File 1
        ttk.Label(group, text="File 1 (e.g. Address):").grid(
            row=0, column=0, sticky="w", padx=(0, 5), pady=3
        )
        ttk.Entry(group, textvariable=self.file1_var, width=60).grid(
            row=0, column=1, sticky="we", pady=3
        )
        ttk.Button(group, text="Browse…", command=self._browse_file1).grid(
            row=0, column=2, padx=(5, 0), pady=3
        )

        # File 2
        ttk.Label(group, text="File 2 (e.g. Attribute):").grid(
            row=1, column=0, sticky="w", padx=(0, 5), pady=3
        )
        ttk.Entry(group, textvariable=self.file2_var, width=60).grid(
            row=1, column=1, sticky="we", pady=3
        )
        ttk.Button(group, text="Browse…", command=self._browse_file2).grid(
            row=1, column=2, padx=(5, 0), pady=3
        )

        # Output
        ttk.Label(group, text="Output file:").grid(
            row=2, column=0, sticky="w", padx=(0, 5), pady=3
        )
        ttk.Entry(group, textvariable=self.output_var, width=60).grid(
            row=2, column=1, sticky="we", pady=3
        )
        ttk.Button(group, text="Choose…", command=self._choose_output).grid(
            row=2, column=2, padx=(5, 0), pady=3
        )

        group.columnconfigure(1, weight=1)

    def _build_actions_section(self, parent: ttk.Frame) -> None:
        frame = ttk.Frame(parent)
        frame.pack(fill="x", pady=(0, 10))

        self.merge_button = ttk.Button(frame, text="Merge", command=self._on_merge)
        self.merge_button.pack(side="left")

        ttk.Button(frame, text="Reset", command=self._on_reset).pack(
            side="left", padx=5
        )

        ttk.Button(frame, text="Exit", command=self.destroy).pack(side="right")

    def _build_status_section(self, parent: ttk.Frame) -> None:
        group = ttk.LabelFrame(parent, text="Status", padding=5)
        group.pack(fill="both", expand=True)

        self.status_text = tk.Text(
            group,
            height=7,
            wrap="word",
            state="disabled",
        )
        self.status_text.pack(fill="both", expand=True)

    # ---------------- Helper methods ----------------

    def _browse_file1(self) -> None:
        path = filedialog.askopenfilename(
            title="Select first file",
            filetypes=[
                ("Excel and CSV", "*.xlsx *.xls *.csv"),
                ("CSV", "*.csv"),
                ("Excel", "*.xlsx *.xls"),
                ("All files", "*.*"),
            ],
        )
        if path:
            self.file1_var.set(path)

    def _browse_file2(self) -> None:
        path = filedialog.askopenfilename(
            title="Select second file",
            filetypes=[
                ("Excel and CSV", "*.xlsx *.xls *.csv"),
                ("CSV", "*.csv"),
                ("Excel", "*.xlsx *.xls"),
                ("All files", "*.*"),
            ],
        )
        if path:
            self.file2_var.set(path)

    def _choose_output(self) -> None:
        path = filedialog.asksaveasfilename(
            title="Choose output file",
            defaultextension=".csv",
            filetypes=[
                ("CSV", "*.csv"),
                ("Excel Workbook", "*.xlsx"),
                ("Excel 97-2003", "*.xls"),
                ("All files", "*.*"),
            ],
        )
        if path:
            self.output_var.set(path)

    def _log(self, message: str) -> None:
        self.status_text.configure(state="normal")
        self.status_text.insert("end", message + "\n")
        self.status_text.see("end")
        self.status_text.configure(state="disabled")

    def _clear_log(self) -> None:
        self.status_text.configure(state="normal")
        self.status_text.delete("1.0", "end")
        self.status_text.configure(state="disabled")

    # ---------------- Actions ----------------

    def _on_reset(self) -> None:
        self.file1_var.set("")
        self.file2_var.set("")
        self.output_var.set("")
        self._clear_log()
        self._log("Reset completed.")

    def _on_merge(self) -> None:
        file1 = self.file1_var.get().strip()
        file2 = self.file2_var.get().strip()
        output = self.output_var.get().strip()

        if not file1 or not file2:
            messagebox.showwarning("Missing files", "Please select both input files.")
            return

        if not output:
            messagebox.showwarning("Missing output", "Please choose an output file.")
            return

        self._clear_log()
        self._log(f"File 1: {file1}")
        self._log(f"File 2: {file2}")
        self._log("Join column: UPRN")
        self._log("Join type: inner")
        self._log("Starting merge...")

        self.merge_button.configure(state="disabled")
        self.update_idletasks()

        try:
            merged_df = merge_files(file1, file2)
            save_table(merged_df, output)
        except MergeError as e:
            messagebox.showerror("Merge error", str(e))
            self._log(f"ERROR: {e}")
        except Exception as e:
            messagebox.showerror("Unexpected error", str(e))
            self._log(f"Unexpected error: {e}")
        else:
            self._log(f"Merge successful. Rows in output: {len(merged_df)}")
            self._log(f"Saved to: {output}")
            messagebox.showinfo("Success", "Merge completed successfully!")
        finally:
            self.merge_button.configure(state="normal")


if __name__ == "__main__":
    app = ExcelMergeApp()
    app.mainloop()
