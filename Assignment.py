import tkinter as tk
import random
import vehicles


def rand_size(a, b):
    u= random.random()
    return a + u * (b - a)   # a + u(b - a)

def rand_color():
    return f"#{random.randint(0, 0xFFFFFF):06x}"


class VehicleApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Vehicle Inventory Display")
        self.canv_w, self.canv_h = 800, 500
        self.ground_y = 360

        self.canvas = tk.Canvas(root, width=self.canv_w, height=self.canv_h, bg="sky blue")
        self.canvas.pack()

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=8)
        for label in ("Sedan", "Truck", "SUV"):
            tk.Button(btn_frame, text=f"Draw {label}",
                      command=lambda v=label: self.draw_scene(v)).pack(side=tk.LEFT, padx=6)

    # ── Main scene ──────────────────────────────────────────────────────────
    def draw_scene(self, vehicle_type):
        self.canvas.delete("all")

        # Background
        self.canvas.create_rectangle(0, self.ground_y, self.canv_w, self.canv_h,
                                     fill="#15d215", outline="")
        self.canvas.create_line(0, self.ground_y, self.canv_w, self.ground_y,
                                fill="black", width=2)

        # 6 flowers 
        spacing = (self.canv_w - 100) / 5
        for i in range(6):
            fx = int(50 + i * spacing + random.randint(-12, 12))
            # base_y is 55-80 px below ground_y → flowers stay in the grass strip
            self.draw_flower(fx, self.ground_y + random.randint(55, 80))

        # Vehicle object
        if vehicle_type == "Sedan":
            obj = vehicles.Car('BMW', 2024, 15000, 45000.0, 4)
            extra = f"Doors: {obj.get_doors()}"
        elif vehicle_type == "Truck":
            obj = vehicles.Truck('Toyota', 2022, 40000, 32000.0, '4WD')
            extra = f"Drive: {obj.get_drive_type()}"
        else:
            obj = vehicles.SUV('Volvo', 2025, 5000, 55000.0, 7)
            extra = f"Capacity: {obj.get_pass_cap()}"

        self.display_details(obj, extra)
        self.draw_vehicle(vehicle_type)

    # ── Inventory text ───────────────────────────────────────────────────────
    def display_details(self, obj, extra):
        text = (f"INVENTORY DETAILS\n-----------------\n"
                f"Make:    {obj.get_make()}\n"
                f"Model:   {obj.get_model()}\n"
                f"Mileage: {obj.get_mileage():,}\n"
                f"Price:   ${obj.get_price():,.2f}\n{extra}")
        self.canvas.create_text(12, 12, text=text, anchor="nw",
                                font=("Arial", 11, "bold"), fill="black", justify=tk.LEFT)

    # ── Flower ───────────────────────────────────────────────────────────────
    def draw_flower(self, x, base_y):
        stalk_h = random.randint(30, 50)
        tip_y   = base_y - stalk_h
        color   = rand_color()

        self.canvas.create_line(x, base_y, x, tip_y, fill="dark green", width=3)

        # Leaves 
        for i in range(random.randint(1, 2)):
            ly = base_y - (i + 1) * stalk_h // 3
            sx = (-1 if i % 2 == 0 else 1) * 4
            self.canvas.create_oval(x+sx-13, ly-7, x+sx+13, ly+7,
                                    fill="#1a6b1a", outline="")

        # Petals + centre
        r = 11
        for dx, dy in [(0, -r), (-r, 0), (r, 0), (0, r)]:
            self.canvas.create_oval(x+dx-r, tip_y+dy-r, x+dx+r, tip_y+dy+r,
                                    fill=color, outline="")
        self.canvas.create_oval(x-6, tip_y-6, x+6, tip_y+6, fill="darkred", outline="")

    # ── Vehicle dispatcher ───────────────────────────────────────────────────
    def draw_vehicle(self, v_type):
        w     = rand_size(250, 400)
        h     = w / 2.6
        wr    = w / 10          # wheel radius
        color = rand_color()
        yb    = self.ground_y - 4          # wheel bottom
        yt    = yb - h - wr                # roof top
        xl    = (self.canv_w - w) / 2      # left edge

        self.canvas.create_oval(xl+10, yb-4, xl+w-10, yb+4, fill="#3d3d3d", outline="")  # shadow

        if v_type == "Sedan":
            self._sedan(xl, yt, w, h, color)
        elif v_type == "Truck":
            self._truck(xl, yt, w, h, color)
        else:
            self._suv(xl, yt, yb, w, h, wr, color)

        self._wheels(xl, w, yb, wr)

    # ── Body shapes ──────────────────────────────────────────────────────────
    def _sedan(self, x, y, w, h, c):
        # Main body outline - forms the sedan's overall shape
        self.canvas.create_polygon([
            x, y+h,  x, y+h/2,  x+w/4, y+h/2,  x+w/3, y,
            x+w/1.5, y,  x+w/1.2, y+h/2,  x+w, y+h/2,  x+w, y+h
        ], fill=c, outline="black", width=2)
        
        # Center pillar - divides left and right windows
        self.canvas.create_line(x+w/2, y+6, x+w/2, y+h/2-5, fill="black", width=2)
        # Front window - light blue glass
        self.canvas.create_polygon([x+w/3+5, y+5, x+w/2-4, y+5,
                                    x+w/2-4, y+h/2-6, x+w/4+10, y+h/2-6],
                                   fill="lightblue", outline="black")
        # Rear window  - light blue glass
        self.canvas.create_polygon([x+w/2+4, y+5, x+w/1.5-5, y+5,
                                    x+w/1.2-10, y+h/2-6, x+w/2+4, y+h/2-6],
                                   fill="lightblue", outline="black")
        # Rear taillight 
        self.canvas.create_rectangle(x+3, y+h-14, x+16, y+h-5, fill="red", outline="black")
        # Front headlight 
        self.canvas.create_rectangle(x+w-16, y+h-14, x+w-3, y+h-5, fill="yellow", outline="black")

    def _truck(self, x, y, w, h, c):
        ce = x + w/3   # cab end (where cabin meets cargo bed)
        # Main body - tall cab section + flat cargo bed
        self.canvas.create_polygon([x, y+h, x, y, ce, y, ce, y+h/3, x+w, y+h/3, x+w, y+h],
                                   fill=c, outline="black", width=2)
        # Cab window - light blue glass in front section
        self.canvas.create_rectangle(x+8, y+8, ce-10, y+h/2, fill="lightblue", outline="black")
        # Vertical divider in cab window
        self.canvas.create_line((x+ce)/2, y+8, (x+ce)/2, y+h/2, fill="black", width=1)
        # Separation line between cab and cargo bed
        self.canvas.create_line(ce, y+h/3, x+w, y+h/3, fill="black", width=2)
        # Front headlight - yellow
        self.canvas.create_rectangle(x+3, y+h-14, x+16, y+h-5, fill="yellow", outline="black")
        # Rear taillight on cargo bed - red (aligned with headlight)
        self.canvas.create_rectangle(x+w-16, y+h-14, x+w-3, y+h-5, fill="red", outline="black")

    def _suv(self, x, y, yb, w, h, wr, c):
        hy = y + h*0.5   # hood top (height of hood)
        # Main body - tall SUV shape with high roofline
        self.canvas.create_polygon([
            x, yb-wr,  x, hy,  x+w*0.22, hy,
            x+w*0.38, y,  x+w, y,  x+w, yb-wr
        ], fill=c, outline="black", width=2)
        
        # Center pillar - divides front and rear windows
        self.canvas.create_line(x+w*0.6, y+10, x+w*0.6, hy-5, fill="black", width=2)
        # Front window (left side) - light blue glass
        self.canvas.create_polygon([x+w*0.40, y+10, x+w*0.59, y+10,
                                    x+w*0.59, hy-6, x+w*0.30, hy-6],
                                   fill="#cceeff", outline="black")
        # Rear window (right side) - light blue glass
        self.canvas.create_rectangle(x+w*0.62, y+10, x+w*0.94, hy-6, fill="#cceeff", outline="black")
        # Side mirror - white circle
        self.canvas.create_oval(x+3, y+h*0.55, x+18, y+h*0.72, fill="white", outline="black")
        # Rear taillight - red
        self.canvas.create_rectangle(x+w-18, y+h*0.2, x+w-5, y+h*0.38, fill="red", outline="black")

    def _wheels(self, xl, w, yb, wr):
        for wx in [xl + wr*2, xl + w - wr*2]:
            self.canvas.create_oval(wx-wr, yb-wr*2, wx+wr, yb, fill="black", outline="")
            self.canvas.create_oval(wx-wr*.55, yb-wr*1.55, wx+wr*.55, yb-wr*.45,
                                    fill="silver", outline="gray")
            self.canvas.create_oval(wx-wr*.18, yb-wr*1.18, wx+wr*.18, yb-wr*.82,
                                    fill="white", outline="gray")


if __name__ == "__main__":
    root = tk.Tk()
    app = VehicleApp(root)
    root.mainloop()