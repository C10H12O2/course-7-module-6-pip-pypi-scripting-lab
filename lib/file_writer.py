from datetime import datetime

class FileWriter:
    def __init__(self, filename_prefix = "output"):
        self.filename = f"{filename_prefix}_{datetime.now().strftime('%Y%m%d')}.txt"
        
    def write_to_file(self, content):
        with open(self.filename, "w") as file:
            file.write(content)
            
            return self.filename