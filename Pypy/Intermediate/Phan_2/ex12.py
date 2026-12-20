test_settings = {'theme': 'white'}

def add_setting(settings, setting):
    a = setting[0].lower()
    b = setting[1].lower()
    
    if a not in settings.keys():
        settings[a] = b
        return f"Setting '{a}' added with value '{b}' successfully!"
    else:
        return f"Setting '{a}' already exists! Cannot add a new setting with this name."

def update_setting(settings, setting):
    a = setting[0].lower()
    b = setting[1].lower()
    if a in settings.keys():
        settings[a] = b
        return f"Setting '{a}' updated to '{b}' successfully!"
    else:
        return f"Setting '{a}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings, setting):
    a = setting.lower()
    if a in settings.keys():
        del settings[a]
        return f"Setting '{a}' deleted successfully!"
    else:
        return f"Setting not found!"

def view_settings(settings):
    if not settings:
        return "No settings available."
    else:
        return "Current User Settings:\n" + "".join([f"{key.capitalize()}: {value}\n" for key, value in settings.items()])