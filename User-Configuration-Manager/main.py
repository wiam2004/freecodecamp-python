def add_setting(settings, pair):
    key = pair[0].lower()
    value = pair[1].lower()

    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    else:
        settings[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"


def delete_setting(settings, key):
    key = key.lower()

    if key in settings:
        del settings[key]
        return f"Setting '{key}' deleted successfully!"
    else:
        return "Setting not found!"


def update_setting(settings, pair):
    key = pair[0].lower()
    value = pair[1].lower()

    if key in settings:
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."


def view_settings(settings):
    if not settings:
        return "No settings available."

    result = "Current User Settings:\n"

    for key, value in settings.items():
        result += f"{key.capitalize()}: {value}\n"

    return result


# Test dictionary
test_settings = {
    "theme": "light",
    "language": "English",
    "notifications": "enabled",
    "volume": "high"
}


# Test all functions
print(view_settings(test_settings))

print(add_setting(test_settings, ("font", "Arial")))

print(update_setting(test_settings, ("theme", "dark")))

print(delete_setting(test_settings, "LANGUAGE"))

print(view_settings(test_settings))
