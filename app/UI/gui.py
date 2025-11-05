import customtkinter as ctk
import threading
import time
from tkinter import messagebox
from ..core import fetch_comments

class CommentApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        """Basic configuration"""
        self.title("API Comment Viewer")
        self.geometry("700x500")
        self.grid_columnconfigure(0, weight=1)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        """Variables"""
        self.display_mode = ctk.StringVar(value="text")
        self.fetch_btn_enabled = ctk.BooleanVar(value=True)
        self.fetch_btn_enabled.trace_add('write', self.on_fetch_btn_enabled_change)

        """LABEL: The main title"""
        self.title_label = ctk.CTkLabel(
            self, 
            text="JSONPlaceholder Comments Viewer", 
            font=ctk.CTkFont(size=22, weight="bold")
        )
        self.title_label.grid(row=0, column=0, pady=20)

        """FRAME: control frame (fetch button, radio buttons modes)"""
        self.control_frame = ctk.CTkFrame(
            self, 
            border_color="#333", 
            border_width=2, 
            fg_color="#111")
        self.control_frame.grid(row=1, column=0, padx=10, pady=10)

        """BUTTON: for fetching data"""
        self.fetch_button = ctk.CTkButton(
            self.control_frame,
            text="Fetch Comments",
            text_color="white",
            font=ctk.CTkFont(weight="bold", size=14),
            command=self.start_load_comments,
            state='normal' if self.fetch_btn_enabled.get() else 'disabled'
        )
        self.fetch_button.grid(row=0, column=0, padx=10, pady=15)

        """RADIOBUTTONS: for display mode"""
        self.text_mode_btn = ctk.CTkRadioButton(
            self.control_frame, 
            text="Text Mode",
            variable=self.display_mode,
            value="text",
            font=ctk.CTkFont(weight="bold", size=12, family="Calibri"),
            command=self.update_mode_font
        )
        self.card_mode_btn = ctk.CTkRadioButton(
            self.control_frame, 
            text="Card Mode",
            variable=self.display_mode,
            font=ctk.CTkFont(size=12, family="Calibri"),
            value="card",
            command=self.update_mode_font
        )
        self.text_mode_btn.grid(row=0, column=1, padx=20)
        self.card_mode_btn.grid(row=0, column=2, padx=20)

        """LABEL: fetching status"""
        self.status_label = ctk.CTkLabel(
            self,
            text="",
            font=ctk.CTkFont(size=12, slant="italic", family="Times New Roman")
        )
        self.status_label.grid(row=2, column=0, pady=5)
        self.status_label.grid_remove()

        """SCROLLABLEFRAME: container for the fetched data"""
        self.display_frame = ctk.CTkScrollableFrame(self, width=700, height=400)
        self.display_frame.grid(row=3, column=0, pady=10, sticky="nsew")
        self.display_frame.grid_columnconfigure(0, weight=1)

        """TEXTBOX: placeholder (for the text mode)"""
        # empty on init
        self.comments_textbox = ctk.CTkTextbox(self.display_frame, width=650, height=350)
        self.comments_textbox.grid_forget()

    def on_fetch_btn_enabled_change(self, *args):
        """ON/OFF for the fetching button"""    
        self.fetch_button.configure(state='normal' if self.fetch_btn_enabled.get() else 'disabled')
    
    def start_load_comments(self):
        """Separate (new) Thread for the upcoming data"""
        self.status_label.configure(text="Loading...")
        self.status_label.grid()
        self.fetch_btn_enabled.set(False)  
        threading.Thread(target=self.threaded_fetch_comments).start()

    def threaded_fetch_comments(self):
        """Fetch data with the delay of 1s."""
        try:
            time.sleep(1)  
            comments = fetch_comments(limit=10)  

            # update GUI in main thread
            self.after(0, lambda: self.display_comments(comments))
        except Exception as e:
            self.after(0, lambda: messagebox.showerror("Error", str(e)))

    def display_comments(self, comments):
        """Update GUI with fetched comments (called in main thread)."""

        # get rid of the previous elements (cleaning)
        for widget in self.display_frame.winfo_children():
            if widget != self.comments_textbox: 
                widget.destroy()

        self.status_label.configure(text="")
        self.status_label.grid_remove()

        if not comments:
            messagebox.showerror("Error", "No comments fetched.")
            return

        # display data in the selected mode
        mode = self.display_mode.get()
        if mode == "text":
            self.show_text_mode(comments)
        else:
            self.show_card_mode(comments)

        self.fetch_btn_enabled.set(True)  

    def show_text_mode(self, comments):
        """Display all comments in a single scrollable textbox."""
        self.comments_textbox.grid(row=0, column=0, padx=20, pady=10)
        self.comments_textbox.delete("1.0", "end") 
        
        for comment in comments:
            print(type(comment))
            self.comments_textbox.insert("end", f"ID: {comment['id']}\n")
            self.comments_textbox.insert("end", f"Name: {comment['name']}\n")
            self.comments_textbox.insert("end", f"Email: {comment['email']}\n")
            self.comments_textbox.insert("end", f"Body: {comment['body']}\n")
            self.comments_textbox.insert("end", "-" * 60 + "\n")  

    def show_card_mode(self, comments):
        """Display each comment inside its own frame."""
        self.comments_textbox.grid_forget()
        
        for i, comment in enumerate(comments):
            card = ctk.CTkFrame(
                self.display_frame, 
                corner_radius=10, 
                border_color="#888", 
                border_width=1
            )
            card.grid(row=i, column=0, padx=20, pady=10, sticky="ew")
            card.grid_columnconfigure(0, weight=1)

            card_id_label = ctk.CTkLabel(card, text=f"ID: {comment['id']}", font=("TkDefaultFont", 16, "bold"))
            card_id_label.grid(row=1, column=0, padx=20, pady=(30, 10))
            print(card_id_label.cget('text'))

            card_name_label = ctk.CTkLabel(card, text=f"Name: {comment['name']}", font=ctk.CTkFont(weight="bold"))
            card_name_label.grid(row=2, column=0, padx=20, pady=2)

            card_email_label = ctk.CTkLabel(card, text=f"Email: {comment['email']}", text_color="gray")
            card_email_label.grid(row=3, column=0, padx=20, pady=2)

            card_body_label = ctk.CTkLabel(card, text=comment['body'], wraplength=600, justify="center")
            card_body_label.grid(row=4, column=0, padx=20, pady=(2, 30))     

    def update_mode_font(self):
        """Set bold for selected mode, normal for the other."""
        if self.display_mode.get() == "text":
            self.text_mode_btn.configure(font=ctk.CTkFont(weight="bold"))
            self.card_mode_btn.configure(font=ctk.CTkFont(weight="normal"))
        else:
            self.text_mode_btn.configure(font=ctk.CTkFont(weight="normal"))
            self.card_mode_btn.configure(font=ctk.CTkFont(weight="bold"))



