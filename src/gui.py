import customtkinter as ctk
from customtkinter import filedialog
import os
# Import the engine function we just wrote
from src.engine import merge_pdfs

ctk.set_appearance_mode("System")  
ctk.set_default_color_theme("blue")  

class PDFMergerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Modern PDF Merger")
        self.geometry("520x450")
        self.pdf_list = [] 

        # --- UI Layout ---
        self.title_label = ctk.CTkLabel(self, text="PDF Merger Utility", font=ctk.CTkFont(size=22, weight="bold"))
        self.title_label.pack(pady=20)

        self.select_btn = ctk.CTkButton(self, text="Select PDF Files", command=self.select_files, width=200)
        self.select_btn.pack(pady=10)

        # Text box displaying selected files
        self.file_textbox = ctk.CTkTextbox(self, width=450, height=180)
        self.file_textbox.pack(pady=10)
        self.file_textbox.insert("0.0", "No files selected yet...")
        self.file_textbox.configure(state="disabled")

        self.merge_btn = ctk.CTkButton(self, text="Merge & Save As...", command=self.process_merge, fg_color="#2c8540", hover_color="#1e5c2c", width=200)
        self.merge_btn.pack(pady=20)
        
        # Status tracker bar at the bottom
        self.status_label = ctk.CTkLabel(self, text="", font=ctk.CTkFont(size=12))
        self.status_label.pack(side="bottom", pady=10)

    # --- UI Logic Operations ---
    def select_files(self):
        files = filedialog.askopenfilenames(filetypes=[("PDF Files", "*.pdf")])
        if files:
            self.pdf_list = list(files)
            self.update_textbox()
            self.status_label.configure(text=f"Loaded {len(self.pdf_list)} file(s).", text_color="white")

    def update_textbox(self):
        self.file_textbox.configure(state="normal")
        self.file_textbox.delete("1.0", "end")
        for idx, file in enumerate(self.pdf_list, start=1):
            self.file_textbox.insert("end", f"{idx}. {os.path.basename(file)}\n")
        self.file_textbox.configure(state="disabled")

    def process_merge(self):
        if not self.pdf_list:
            self.status_label.configure(text="Error: Please add files before merging.", text_color="red")
            return
            
        output_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF Files", "*.pdf")])
        
        if output_path:
            # Call our back-end engine
            success, message = merge_pdfs(self.pdf_list, output_path)
            
            if success:
                self.status_label.configure(text=message, text_color="green")
                self.pdf_list = [] # Clear state
                self.update_textbox()
            else:
                self.status_label.configure(text=message, text_color="red")