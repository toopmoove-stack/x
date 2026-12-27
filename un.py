import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox

# --- إعدادات التصميم ---
ctk.set_appearance_mode("Dark")  # الوضع الداكن
ctk.set_default_color_theme("blue")  # لون الثيم

class InvisibleTextApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # إعدادات النافذة الرئيسية
        self.title("المحول السحري - Magic Text Converter")
        self.geometry("600x500")
        self.resizable(False, False)

        # عنوان رئيسي
        self.header = ctk.CTkLabel(self, text="تحويل النصوص إلى خفي والعكس", font=("Arial", 20, "bold"))
        self.header.pack(pady=15)

        # إنشاء التبويبات (Tabs)
        self.tabview = ctk.CTkTabview(self, width=550, height=400)
        self.tabview.pack(padx=20, pady=10)

        self.tab_hide = self.tabview.add("إخفاء النص (Encode)")
        self.tab_reveal = self.tabview.add("كشف النص (Decode)")

        # --- واجهة التبويب الأول: إخفاء النص ---
        self.setup_hide_tab()

        # --- واجهة التبويب الثاني: كشف النص ---
        self.setup_reveal_tab()

    def setup_hide_tab(self):
        # 1. إدخال النص
        self.lbl_input = ctk.CTkLabel(self.tab_hide, text="اكتب النص الظاهر هنا:", font=("Arial", 14))
        self.lbl_input.pack(pady=5)
        
        self.txt_input_hide = ctk.CTkTextbox(self.tab_hide, height=80, width=450)
        self.txt_input_hide.pack(pady=5)

        # 2. زر التحويل
        self.btn_convert = ctk.CTkButton(self.tab_hide, text="تحويل إلى مخفي ⬇️", command=self.action_hide, font=("Arial", 14, "bold"))
        self.btn_convert.pack(pady=10)

        # 3. الناتج
        self.lbl_output = ctk.CTkLabel(self.tab_hide, text="النتيجة (نص مخفي):", font=("Arial", 14))
        self.lbl_output.pack(pady=5)

        self.txt_output_hide = ctk.CTkTextbox(self.tab_hide, height=80, width=450)
        self.txt_output_hide.pack(pady=5)
        self.txt_output_hide.configure(state="disabled") # منع الكتابة اليدوية

        # 4. أزرار النسخ والمسح
        self.frame_actions = ctk.CTkFrame(self.tab_hide, fg_color="transparent")
        self.frame_actions.pack(pady=10)

        self.btn_copy = ctk.CTkButton(self.frame_actions, text="نسخ النتيجة 📋", command=self.copy_to_clipboard, fg_color="green")
        self.btn_copy.pack(side="left", padx=10)

        self.btn_clear_hide = ctk.CTkButton(self.frame_actions, text="مسح الكل 🗑️", command=self.clear_hide, fg_color="red")
        self.btn_clear_hide.pack(side="left", padx=10)

    def setup_reveal_tab(self):
        # 1. إدخال النص المخفي
        self.lbl_input_reveal = ctk.CTkLabel(self.tab_reveal, text="لصق النص المخفي هنا:", font=("Arial", 14))
        self.lbl_input_reveal.pack(pady=5)
        
        self.txt_input_reveal = ctk.CTkTextbox(self.tab_reveal, height=80, width=450)
        self.txt_input_reveal.pack(pady=5)

        # 2. زر الكشف
        self.btn_reveal = ctk.CTkButton(self.tab_reveal, text="كشف النص 🔍", command=self.action_reveal, font=("Arial", 14, "bold"))
        self.btn_reveal.pack(pady=10)

        # 3. الناتج
        self.lbl_output_reveal = ctk.CTkLabel(self.tab_reveal, text="النص الأصلي:", font=("Arial", 14))
        self.lbl_output_reveal.pack(pady=5)

        self.txt_output_reveal = ctk.CTkTextbox(self.tab_reveal, height=80, width=450)
        self.txt_output_reveal.pack(pady=5)
        self.txt_output_reveal.configure(state="disabled")

        # 4. زر المسح
        self.btn_clear_reveal = ctk.CTkButton(self.tab_reveal, text="مسح الكل 🗑️", command=self.clear_reveal, fg_color="red")
        self.btn_clear_reveal.pack(pady=10)

    # --- المنطق البرمجي (Logic) ---
    def text_to_invisible(self, text):
        encoded_bytes = text.encode('utf-8')
        binary_string = ''.join(format(byte, '08b') for byte in encoded_bytes)
        return binary_string.replace('0', '\u200b').replace('1', '\u200c')

    def invisible_to_text(self, invisible_text):
        clean_invisible = ''.join([c for c in invisible_text if c in ['\u200b', '\u200c']])
        if not clean_invisible: return ""
        binary_string = clean_invisible.replace('\u200b', '0').replace('\u200c', '1')
        byte_array = bytearray()
        for i in range(0, len(binary_string), 8):
            byte_chunk = binary_string[i:i+8]
            if len(byte_chunk) == 8:
                byte_array.append(int(byte_chunk, 2))
        return byte_array.decode('utf-8', errors='ignore')

    # --- الأوامر (Actions) ---
    def action_hide(self):
        text = self.txt_input_hide.get("1.0", "end-1c")
        if not text.strip():
            return
        
        hidden = self.text_to_invisible(text)
        
        # عرض النتيجة
        self.txt_output_hide.configure(state="normal")
        self.txt_output_hide.delete("1.0", "end")
        self.txt_output_hide.insert("1.0", hidden) # النص المخفي سيظهر كفراغ
        # نضيف علامة مرئية للمستخدم ليعرف أن هناك نص
        self.txt_output_hide.configure(state="disabled")
        
        # تغيير نص الزر مؤقتاً
        self.btn_convert.configure(text="تم التحويل ✅")
        self.after(2000, lambda: self.btn_convert.configure(text="تحويل إلى مخفي ⬇️"))

    def action_reveal(self):
        hidden_text = self.txt_input_reveal.get("1.0", "end-1c")
        if not hidden_text:
            return

        try:
            original = self.invisible_to_text(hidden_text)
            if not original:
                original = "لم يتم العثور على كود سري في النص!"
        except:
            original = "خطأ في فك التشفير"

        self.txt_output_reveal.configure(state="normal")
        self.txt_output_reveal.delete("1.0", "end")
        self.txt_output_reveal.insert("1.0", original)
        self.txt_output_reveal.configure(state="disabled")

    def copy_to_clipboard(self):
        hidden_content = self.txt_output_hide.get("1.0", "end-1c")
        if hidden_content:
            self.clipboard_clear()
            self.clipboard_append(hidden_content)
            self.btn_copy.configure(text="تم النسخ! ✅")
            self.after(2000, lambda: self.btn_copy.configure(text="نسخ النتيجة 📋"))
        else:
             messagebox.showwarning("تنبيه", "لا يوجد نص لنسخه!")

    def clear_hide(self):
        self.txt_input_hide.delete("1.0", "end")
        self.txt_output_hide.configure(state="normal")
        self.txt_output_hide.delete("1.0", "end")
        self.txt_output_hide.configure(state="disabled")

    def clear_reveal(self):
        self.txt_input_reveal.delete("1.0", "end")
        self.txt_output_reveal.configure(state="normal")
        self.txt_output_reveal.delete("1.0", "end")
        self.txt_output_reveal.configure(state="disabled")

if __name__ == "__main__":
    app = InvisibleTextApp()
    app.mainloop()
