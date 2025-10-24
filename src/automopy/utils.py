def log_message(message):
    print(f"[LOG] {message}")

def handle_error(error):
    log_message(f"Error: {error}")

def validate_url(url):
    if not url.startswith("http"):
        handle_error("Invalid URL provided.")
        return False
    return True

def save_file(content, file_path):
    try:
        with open(file_path, 'wb') as file:
            file.write(content)
        log_message(f"File saved to {file_path}")
    except Exception as e:
        handle_error(e)