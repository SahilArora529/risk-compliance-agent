def route(control):
    if "encryption" in control["title"].lower():
        return "SECURITY"
    return "GENERAL"
