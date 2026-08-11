import tkinter as tk
from tkinter import ttk, messagebox
from weather import get_weather_by_city, get_weather_by_location


def show_weather(data):
    city_var.set(data["city"])
    temp_var.set(f'{data["temperature"]}°C')
    feels_var.set(f'Feels like: {data["feels_like"]}°C')
    condition_var.set(data["condition"])
    humidity_var.set(f'Humidity: {data["humidity"]}%')
    wind_var.set(f'Wind: {data["wind"]} km/h')


def search_weather():
    city = city_entry.get().strip()

    if not city:
        messagebox.showwarning("Missing city", "Please enter a city name.")
        return

    try:
        data = get_weather_by_city(city)
        show_weather(data)
        status_var.set("Weather updated successfully.")
    except Exception as e:
        messagebox.showerror("Error", str(e))
        status_var.set("Could not get weather data.")


def detect_location():
    try:
        data = get_weather_by_location()
        show_weather(data)
        status_var.set("Weather loaded using your detected location.")
    except Exception as e:
        messagebox.showerror(
            "Location detection failed",
            f"Could not detect your location.\n\n{e}\n\n"
            "You can still enter your city manually."
        )
        status_var.set("Enter your city manually.")


root = tk.Tk()
root.title("Weather Forecast")
root.geometry("430x520")
root.resizable(False, False)
root.configure(bg="#eaf6ee")

style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", font=("Arial", 11), padding=8)
style.configure("TEntry", font=("Arial", 12), padding=7)

title = tk.Label(
    root,
    text="Weather Forecast",
    font=("Arial", 24, "bold"),
    bg="#eaf6ee",
    fg="#287a4d"
)
title.pack(pady=(25, 18))

search_frame = tk.Frame(root, bg="#eaf6ee")
search_frame.pack(padx=25, fill="x")

city_entry = ttk.Entry(search_frame)
city_entry.pack(side="left", fill="x", expand=True)

search_button = ttk.Button(search_frame, text="Search", command=search_weather)
search_button.pack(side="left", padx=(8, 0))

location_button = ttk.Button(
    root,
    text="Use My Location",
    command=detect_location
)
location_button.pack(pady=15)

card = tk.Frame(
    root,
    bg="white",
    highlightbackground="#8dcc9d",
    highlightthickness=2
)
card.pack(padx=25, fill="both", expand=True)

city_var = tk.StringVar(value="Enter a city")
temp_var = tk.StringVar(value="--°C")
feels_var = tk.StringVar(value="Feels like: --°C")
condition_var = tk.StringVar(value="Weather condition")
humidity_var = tk.StringVar(value="Humidity: --")
wind_var = tk.StringVar(value="Wind: --")

tk.Label(
    card, textvariable=city_var,
    font=("Arial", 20, "bold"),
    bg="white", fg="#287a4d"
).pack(pady=(25, 5))

tk.Label(
    card, textvariable=temp_var,
    font=("Arial", 42, "bold"),
    bg="white", fg="#222"
).pack()

tk.Label(
    card, textvariable=condition_var,
    font=("Arial", 16),
    bg="white", fg="#555"
).pack(pady=5)

tk.Label(
    card, textvariable=feels_var,
    font=("Arial", 11),
    bg="white", fg="#666"
).pack(pady=5)

tk.Label(
    card, textvariable=humidity_var,
    font=("Arial", 12),
    bg="white", fg="#444"
).pack(pady=5)

tk.Label(
    card, textvariable=wind_var,
    font=("Arial", 12),
    bg="white", fg="#444"
).pack(pady=5)

status_var = tk.StringVar(value="Enter a city or use your location.")
tk.Label(
    root,
    textvariable=status_var,
    font=("Arial", 9),
    bg="#eaf6ee",
    fg="#555"
).pack(pady=12)

city_entry.bind("<Return>", lambda event: search_weather())

root.mainloop()
