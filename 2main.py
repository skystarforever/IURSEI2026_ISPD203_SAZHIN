import tkinter as tk

# Функция для простой записи логов в текстовый файл
def log_state(state_name):
    with open("traffic_log.txt", "a", encoding="utf-8") as file:
        file.write(f"Светофор переключен в состояние: {state_name}\n")

# --- БАЗОВЫЙ КЛАСС СОСТОЯНИЯ (Паттерн State) ---
class TrafficState:
    def draw(self, app):
        pass
    def next(self, traffic_light):
        pass

# --- КОНКРЕТНЫЕ СОСТОЯНИЯ ЦВЕТОВ ---
class RedState(TrafficState):
    def draw(self, app):
        # Красный яркий, остальные тусклые
        app.canvas.itemconfig(app.red_lamp, fill="#FF0000")
        app.canvas.itemconfig(app.yellow_lamp, fill="#333300")
        app.canvas.itemconfig(app.green_lamp, fill="#003300")

    def next(self, traffic_light):
        log_state("ЖЕЛТЫЙ")
        traffic_light.set_state(YellowState())

class YellowState(TrafficState):
    def draw(self, app):
        # Желтый яркий, остальные тусклые
        app.canvas.itemconfig(app.red_lamp, fill="#330000")
        app.canvas.itemconfig(app.yellow_lamp, fill="#FFFF00")
        app.canvas.itemconfig(app.green_lamp, fill="#003300")

    def next(self, traffic_light):
        log_state("ЗЕЛЕНЫЙ")
        traffic_light.set_state(GreenState())

class GreenState(TrafficState):
    def draw(self, app):
        # Зеленый яркий, остальные тусклые
        app.canvas.itemconfig(app.red_lamp, fill="#330000")
        app.canvas.itemconfig(app.yellow_lamp, fill="#333300")
        app.canvas.itemconfig(app.green_lamp, fill="#00FF00")

    def next(self, traffic_light):
        log_state("КРАСНЫЙ")
        traffic_light.set_state(RedState())

# --- КЛАСС КОНТЕКСТА И ИНТЕРФЕЙСА (СВЕТОФОР) ---
class TrafficLightApp:
    def __init__(self, root):
        self.root = root
        self.root.title("IURSEI2026_ISPD203_IVANOV")
        self.root.geometry("400x600")
        self.root.configure(bg="#F0F0F0")

        # Рисуем корпус светофора
        self.canvas = tk.Canvas(root, width=400, height=420, bg="#F0F0F0", highlightthickness=0)
        self.canvas.pack()
        
        # Серый прямоугольник корпуса
        self.canvas.create_rectangle(130, 40, 270, 360, fill="#646464", outline="")

        # Создаем три лампы (пока тусклые)
        self.red_lamp = self.canvas.create_oval(160, 60, 240, 140, fill="#330000", outline="")
        self.yellow_lamp = self.canvas.create_oval(160, 160, 240, 240, fill="#333300", outline="")
        self.green_lamp = self.canvas.create_oval(160, 260, 240, 340, fill="#003300", outline="")

        # Кнопка переключения
        self.btn = tk.Button(root, text="Переключить", font=("Arial", 16), bg="#0096FF", fg="white", 
                             command=self.change_light, width=15, height=2, bd=0)
        self.btn.pack(pady=20)

        # Начальное состояние - красный цвет
        self.current_state = RedState()
        log_state("СТАРТ (КРАСНЫЙ)")
        self.update_ui()

    def set_state(self, state):
        self.current_state = state

    def update_ui(self):
        self.current_state.draw(self)

    def change_light(self):
        self.current_state.next(self)
        self.update_ui()

# --- ЗАПУСК ---
if __name__ == "__main__":
    root = tk.Tk()
    app = TrafficLightApp(root)
    root.mainloop()

