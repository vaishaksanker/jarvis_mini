import psutil

def get_battery():

    battery = psutil.sensors_battery()

    if battery:
        return f"Battery is at {battery.percent}%"

    return "Battery information unavailable"

def get_cpu():
    return f"CPU usage is {psutil.cpu_percent()} percent"

def get_ram():
    ram = psutil.virtual_memory()
    return f"RAM usage is {ram.percent} percent"