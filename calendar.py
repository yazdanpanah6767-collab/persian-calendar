#!/usr/bin/env python
# coding: utf-8

# In[7]:


import customtkinter as ctk
import jdatetime
import tkinter as tk

# ------------------ داده‌ها ------------------
weekdays_fa = ["شنبه","یکشنبه","دوشنبه","سه‌شنبه","چهارشنبه","پنجشنبه","جمعه"]
months_fa = ["فروردین","اردیبهشت","خرداد","تیر","مرداد","شهریور",
             "مهر","آبان","آذر","دی","بهمن","اسفند"]

def en_to_fa(n):
    return str(n).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹"))

# ---------------- تعطیلات رسمی ----------------
holiday_events = {
    "01-01": "جشن نوروز / جشن سال نو",
    "01-02": "عید نوروز",
    "01-03": "عید نوروز",
    "01-04": "عید نوروز",
    "01-12": "روز جمهوری اسلامی",
    "01-13": "جشن سیزده به‌در",
    "01-25": "شهادت امام جعفر صادق (ع)",
    "03-06": "عید سعید قربان",
    "03-14": "عید غدیر خم",
    "03-15": "قیام ۱۵ خرداد",
    "04-03": "تاسوعای حسینی",
    "04-04": "عاشورای حسینی",
    "05-13": "اربعین حسینی",
    "05-21": "رحلت پیامبر اکرم (ص)",
    "05-22": "شهادت امام رضا (ع)",
    "06-08": "ولادت حضرت رسول اکرم (ص)",
    "10-02": "ولادت امام علی (ع) و روز پدر",
    "10-16": "مبعث پیامبر اکرم (ص)",
    "11-04": "ولادت حضرت مهدی (عج)",
    "11-22": "پیروزی انقلاب اسلامی",
    "12-09": "شهادت حضرت علی (ع)",
    "12-19": "عید سعید فطر",
    "12-20": "عید سعید فطر",
    "12-29": "روز ملی شدن صنعت نفت ایران"
}

# ---------------- سایر مناسبت‌ها ----------------
solar_events = {
    "01-29": "روز ارتش جمهوری اسلامی ایران",
    "01-30": "ولادت حضرت معصومه (س) و روز دختر",
    "02-01": "روز جهانی زمین",
    "02-09": "روز شوراها",
    "02-17": "روز معلم",
    "02-25": "پاسداشت زبان فارسی و بزرگداشت فردوسی",
    "03-04": "روز دزفول، مقاومت و پایداری",
    "03-20": "روز جهانی صنایع دستی",
    "03-28": "روز جهانی پدر",
    "04-07": "شهادت شهید بهشتی و قوه قضاییه",
    "04-10": "روز صنعت و معدن",
    "04-13": "جشن تیرگان",
    "04-22": "زادروز خوارزمی و روز فناوری اطلاعات",
    "04-25": "روز بهزیستی و تأمین اجتماعی",
    "05-07": "جشن مردادگان",
    "05-10": "جشن چله تابستان",
    "05-14": "فرمان مشروطیت",
    "05-17": "روز خبرنگار",
    "06-01": "روز پزشک",
    "06-04": "زادروز کوروش بزرگ",
    "06-05": "روز داروساز",
    "06-13": "بزرگداشت ابوریحان بیرونی",
    "06-21": "روز سینما",
    "06-27": "روز شعر و ادب فارسی",
    "07-05": "روز جهانی گردشگری",
    "07-07": "روز آتش‌نشانی",
    "07-08": "بزرگداشت مولوی",
    "07-10": "جشن مهرگان",
    "07-16": "روز ملی کودک",
    "07-20": "بزرگداشت حافظ",
    "07-25": "ولادت حضرت زینب (س) و روز پرستار",
    "08-10": "جشن آبانگان",
    "08-13": "روز دانش‌آموز",
    "09-30": "شب یلدا",
    "12-05": "روز مهندس"
}

# ---------------- Tooltip ----------------
class ToolTip:
    def __init__(self, widget, text, font_size=13):
        self.widget = widget
        self.text = text
        self.tip = None
        self.font_size = font_size
        widget.bind("<Enter>", self.show)
        widget.bind("<Leave>", self.hide)

    def show(self, e=None):
        if self.tip:
            return
        x = self.widget.winfo_rootx()
        y = self.widget.winfo_rooty() - 45
        self.tip = tk.Toplevel(self.widget)
        self.tip.overrideredirect(True)
        self.tip.attributes("-topmost", True)
        self.tip.geometry(f"+{x}+{y}")
        tk.Label(
            self.tip,
            text=self.text,
            background="#FFE0B2",
            font=("B Nazanin", self.font_size, "bold"),
            wraplength=280,
            relief="solid",
            borderwidth=1
        ).pack(ipadx=6, ipady=4)

    def hide(self, e=None):
        if self.tip:
            self.tip.destroy()
            self.tip = None

# ---------------- تقویم فارسی ----------------
class PersianCalendarWidget:
    def __init__(self):
        ctk.set_appearance_mode("Light")
        self.root = ctk.CTk()
        self.root.attributes("-topmost", True)
        self.root.overrideredirect(True)  # هیچ دکمه پیش فرض ویندوز
        self.root.wm_attributes("-transparentcolor", "#F0F0F0")
        self.root.attributes("-alpha", 0.95)
        self.root.title("تقویم فارسی")

        # ابعاد و موقعیت اصلی
        self.w_main, self.h_main = 400, 560
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        self.x_main = sw - self.w_main - 10
        self.y_main = sh - self.h_main - 40
        self.root.geometry(f"{self.w_main}x{self.h_main}+{self.x_main}+{self.y_main}")

        now = jdatetime.date.today()
        self.current_year = now.year
        self.current_month = now.month

        self.build_ui()
        self.update_time()
        self.draw_calendar()
        self.root.mainloop()

    # ---------------- حرکت پنجره ----------------
    def start_move(self, event):
        self.x = event.x
        self.y = event.y

    def do_move(self, event):
        x = self.root.winfo_x() + (event.x - self.x)
        y = self.root.winfo_y() + (event.y - self.y)
        self.root.geometry(f"+{x}+{y}")

    # ---------------- مینیمایز با افکت ----------------
    def minimize(self):
        w, h = self.root.winfo_width(), self.root.winfo_height()
        x, y = self.root.winfo_x(), self.root.winfo_y()

        target_w, target_h = 120, 50
        target_x = self.root.winfo_screenwidth() - target_w - 10
        target_y = self.root.winfo_screenheight() - target_h - 40

        steps = 10
        dw, dh = (target_w - w)/steps, (target_h - h)/steps
        dx, dy = (target_x - x)/steps, (target_y - y)/steps

        def animate(step=0):
            if step > steps:
                # بعد از اتمام انیمیشن، روی پنجره کوچک دکمه باز شدن فعال می‌شود
                self.root.bind("<Button-1>", self.restore_from_minimized)
                return
            new_w = int(w + dw*step)
            new_h = int(h + dh*step)
            new_x = int(x + dx*step)
            new_y = int(y + dy*step)
            self.root.geometry(f"{new_w}x{new_h}+{new_x}+{new_y}")
            self.root.after(20, lambda: animate(step+1))

        animate()

    # ---------------- بازگشت از کوچک شده با افکت ----------------
    def restore_from_minimized(self, event=None):
        small_w, small_h = self.root.winfo_width(), self.root.winfo_height()
        x, y = self.root.winfo_x(), self.root.winfo_y()

        target_w, target_h = self.w_main, self.h_main
        target_x, target_y = self.x_main, self.y_main

        steps = 10
        dw, dh = (target_w - small_w)/steps, (target_h - small_h)/steps
        dx, dy = (target_x - x)/steps, (target_y - y)/steps

        self.root.unbind("<Button-1>")  # جلوگیری از کلیک دوباره هنگام انیمیشن

        def animate(step=0):
            if step > steps:
                return
            new_w = int(small_w + dw*step)
            new_h = int(small_h + dh*step)
            new_x = int(x + dx*step)
            new_y = int(y + dy*step)
            self.root.geometry(f"{new_w}x{new_h}+{new_x}+{new_y}")
            self.root.after(20, lambda: animate(step+1))

        animate()

    # ---------------- UI ----------------
    def build_ui(self):
        top = ctk.CTkFrame(self.root, fg_color="#1976D2", corner_radius=16)
        top.pack(fill="x", padx=8, pady=8)
        top.bind("<Button-1>", self.start_move)
        top.bind("<B1-Motion>", self.do_move)

        self.time_lbl = ctk.CTkLabel(top, font=("B Nazanin", 17, "bold"), text_color="#000000")
        self.time_lbl.pack(side="left", padx=12)

        btns = ctk.CTkFrame(top, fg_color="transparent")
        btns.pack(side="right", padx=6)

        ctk.CTkButton(btns, text="—", width=28, height=26, command=self.minimize).pack(side="left", padx=2)
        ctk.CTkButton(btns, text="✕", width=28, height=26,
                      fg_color="#E53935", hover_color="#C62828",
                      command=self.root.destroy).pack(side="left", padx=2)

        selector = ctk.CTkFrame(self.root, fg_color="#E3F2FD", corner_radius=12)
        selector.pack(fill="x", padx=10, pady=4)

        month_ctrl = ctk.CTkFrame(selector, fg_color="transparent")
        month_ctrl.pack(side="left", expand=True)

        ctk.CTkButton(month_ctrl, text="<", width=30,
                      command=self.next_month).pack(side="left", padx=6)

        self.month_menu = ctk.CTkOptionMenu(month_ctrl, values=months_fa,
                                            command=self.change_month)
        self.month_menu.set(months_fa[self.current_month - 1])
        self.month_menu.pack(side="left", padx=6)

        ctk.CTkButton(month_ctrl, text=">", width=30,
                      command=self.prev_month).pack(side="left", padx=6)

        self.year_menu = ctk.CTkOptionMenu(
            selector,
            values=[str(y) for y in range(self.current_year-5, self.current_year+6)],
            command=self.change_year
        )
        self.year_menu.set(str(self.current_year))
        self.year_menu.pack(side="right", padx=8)

        self.cal_frame = ctk.CTkFrame(self.root, corner_radius=14, fg_color="#F0F4F8")
        self.cal_frame.pack(expand=True, fill="both", padx=8, pady=8)

        bottom = ctk.CTkLabel(self.root, text="کاری از گروه نرم افزار فناوری اطلاعات شرکت افق چکاد دریا",
                              font=("B Nazanin", 14, "bold"), text_color="#616161")
        bottom.pack(pady=4)

    # ---------------- رسم تقویم ----------------
    def draw_calendar(self):
        for w in self.cal_frame.winfo_children():
            w.destroy()

        days = jdatetime.j_days_in_month[self.current_month-1]
        first = 6 - jdatetime.date(self.current_year, self.current_month, 1).weekday()
        row, col = 1, first
        today = jdatetime.date.today()

        for i, d in enumerate(weekdays_fa):
            ctk.CTkLabel(self.cal_frame, text=d, font=("B Nazanin", 13, "bold"), text_color="#000000")\
                .grid(row=0, column=6-i, padx=2, pady=2)

        for day in range(1, days+1):
            key = f"{self.current_month:02d}-{day:02d}"
            tips = []
            fg = "#F0FAFF"
            text_color = "#000000"
            weekday = jdatetime.date(self.current_year, self.current_month, day).weekday()

            if key in holiday_events or weekday == 6:
                fg = "#FFCDD2"
                text_color = "#B71C1C"
                tips.append("تعطیل رسمی" if key in holiday_events else "تعطیل")
            elif key in solar_events:
                fg = "#FFF3E0"
                text_color = "#E65100"

            if day == today.day and self.current_month == today.month:
                fg = "#C8E6C9"

            if key in holiday_events: tips.append(holiday_events[key])
            if key in solar_events: tips.append(solar_events[key])

            lbl = ctk.CTkLabel(
                self.cal_frame,
                text=en_to_fa(day),
                width=53,
                height=53,
                fg_color=fg,
                text_color=text_color,
                corner_radius=12,
                font=("B Nazanin", 16, "bold")
            )
            lbl.grid(row=row, column=col, padx=1, pady=1)

            if tips:
                ToolTip(lbl, " | ".join(tips), font_size=13)

            col -= 1
            if col < 0:
                col = 6
                row += 1

    def update_time(self):
        now = jdatetime.datetime.now()
        txt = f"{weekdays_fa[now.weekday()]} {en_to_fa(now.day)} {months_fa[now.month-1]} | {now.strftime('%H:%M:%S')}"
        self.time_lbl.configure(text=txt)
        self.root.after(1000, self.update_time)

    def change_month(self, v):
        self.current_month = months_fa.index(v) + 1
        self.draw_calendar()

    def change_year(self, v):
        self.current_year = int(v)
        self.draw_calendar()

    def prev_month(self):
        if self.current_month > 1:
            self.current_month -= 1
        else:
            self.current_month = 12
            self.current_year -= 1
            self.year_menu.set(str(self.current_year))
        self.month_menu.set(months_fa[self.current_month - 1])
        self.draw_calendar()

    def next_month(self):
        if self.current_month < 12:
            self.current_month += 1
        else:
            self.current_month = 1
            self.current_year += 1
            self.year_menu.set(str(self.current_year))
        self.month_menu.set(months_fa[self.current_month - 1])
        self.draw_calendar()


if __name__ == "__main__":
    PersianCalendarWidget()


# In[ ]:





# In[ ]:




