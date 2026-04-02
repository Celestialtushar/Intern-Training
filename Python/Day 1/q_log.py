from datetime import datetime
import json


class Logger:
    def __init__(self, file_name, mode="txt"):
        self.file_name = file_name
        self.mode = mode  # "txt" or "json"

    def log_error(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if self.mode == "txt":
            log_entry = f"{timestamp} ERROR {message}\n"
            with open(self.file_name, "a") as file:
                file.write(log_entry)

        elif self.mode == "json":
            log_entry = {
                "timestamp": timestamp,
                "level": "ERROR",
                "message": message
            }
            with open(self.file_name, "a") as file:
                file.write(json.dumps(log_entry) + "\n")


# 🔹 Usage

# TXT Logging
logger_txt = Logger("log.txt", "txt")
logger_txt.log_error("Something failed")

# JSON Logging
logger_json = Logger("log.json", "json")
logger_json.log_error("Database connection error")