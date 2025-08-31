import os
import shutil
from PIL import Image
from datetime import datetime
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

# console as global variable
console = None

# Ihr ursprüngliches Skript beginnt hier, umgeschrieben als Klasse
class ImageSorter:
    def __init__(self, root_folder, destination_folder, include_subfolders=True, excluded_extensions=None):
        self.root_folder = root_folder
        self.destination_folder = destination_folder
        self.include_subfolders = include_subfolders
        self.excluded_extensions = excluded_extensions or []

    def find_images(self):
        """ Durchsuchen aller Unterordner nach Bilddateien und Speichern der Ordnerstruktur """
        image_files = []
        for root, dirs, files in os.walk(self.root_folder):
            if not self.include_subfolders:
                dirs[:] = []  # Unterordner nicht durchlaufen
            for file in files:
                if file.lower().endswith(tuple(self.excluded_extensions)):
                    continue
                if file.lower().endswith(('.png', '.jpg', '.jpeg')):
                    image_files.append((root, file))
                    log(f"Found image: {os.path.join(root, file)}\n")
        return image_files

    def get_date_taken(self, path):
        """ Extrahieren des Aufnahmedatums aus den Metadaten eines Bildes """
        try:
            img = Image.open(path)
            if img._getexif() is not None:
                exif_data = img._getexif()
                date_taken = exif_data[36867]  # Exif-Tags für das Aufnahmedatum
                return datetime.strptime(date_taken, '%Y:%m:%d %H:%M:%S')
        except Exception:
            return None

    def sort_and_copy_images(self, image_files):
        """ Sortieren und Kopieren der Bilder in den Zielordner """
        if not os.path.exists(self.destination_folder):
            os.makedirs(self.destination_folder)

        images_with_date = []
        for folder, filename in image_files:
            log(f"Processing image: {os.path.join(folder, filename)}\n")
            date_taken = self.get_date_taken(os.path.join(folder, filename))
            if date_taken:
                log(f"Date taken: {date_taken}\n")
                date_str = date_taken.strftime('%Y%m%d_%H%M%S')
            else:
                log("Date taken not available, using folder name instead.\n")
                date_str = os.path.basename(folder)  # Verwenden des Ordnernamens als Ersatz
            images_with_date.append((folder, filename, date_str))

        images_with_date.sort(key=lambda x: x[2])

        counter = 1
        for folder, filename, date_str in images_with_date:
            source_path = os.path.join(folder, filename)
            new_name = f"{counter:04d}_{date_str}_{filename}"
            destination_path = os.path.join(self.destination_folder, new_name)
            shutil.copy2(source_path, destination_path)
            counter += 1
            log(f"Copied to: {destination_path}\n")

# GUI-Klasse
class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("ChronoPic")
        self.iconbitmap(os.path.join(os.path.dirname(__file__), 'pic/chronopic.ico'))
        self.resizable(False, False)

        
        # Variable initialization
        self.root_folder = tk.StringVar()
        self.destination_folder = tk.StringVar()
        self.include_subfolders = tk.BooleanVar(value=True)
        self.excluded_extensions = []

        self.create_widgets()

        global console
        console = self.console



    def show_help(self):
        messagebox.showinfo("ChronoPic", "ChronoPic is a simple tool to sort your images by date taken.\n\n"
            "1. Select the source folder containing your images.\n"
            "2. Select a destination folder.\n"
            "3. Click 'Copy and Sort!'\n\n"
            "ChronoPic will copy all images to the destination folder and rename them according to the date taken.\n"
            "If no date taken is available, the name of the source folder will be used instead.\n\n"
            "ChronoPic will not overwrite existing files, so you can run it multiple times on the same folder.\n\n"
            "ChronoPic is free software and comes with ABSOLUTELY NO WARRANTY.\n"
            "This is free software, and you are welcome to redistribute it under certain conditions.\n"
            "See the Licence for details.\n\n"
        )

    def create_widgets(self):
        # Root folder selection
        ttk.Label(self, text="Sourcepath:").grid(column=0, row=0, sticky=tk.W)
        ttk.Entry(self, textvariable=self.root_folder, width=50).grid(column=1, row=0)
        ttk.Button(self, text="...", command=self.select_root_folder).grid(column=2, row=0)

        # Destination folder selection
        ttk.Label(self, text="Destinationpath:").grid(column=0, row=1, sticky=tk.W)
        ttk.Entry(self, textvariable=self.destination_folder, width=50).grid(column=1, row=1)
        ttk.Button(self, text="...", command=self.select_destination_folder).grid(column=2, row=1)

        # Include subfolders
        ttk.Checkbutton(self, text="Include subdirectories", variable=self.include_subfolders).grid(column=0, row=2, sticky=tk.W)

        # Console field
        self.console = tk.Text(self, height=10, state='disabled')
        self.console.grid(column=0, row=4, columnspan=3)
        scrollb = ttk.Scrollbar(self, command=self.console.yview)
        scrollb.grid(column=3, row=4, sticky='nsew')
        self.console['yscrollcommand'] = scrollb.set
        self.console.grid(pady=(10, 0))

        # Run button
        ttk.Button(self, text="Copy and Sort!", command=self.run_sorting).grid(column=0, row=3, sticky=tk.W)

        # Help button
        ttk.Button(self, text="?", command=self.show_help).grid(column=1, row=3)

    def select_root_folder(self):
        self.root_folder.set(filedialog.askdirectory())

    def select_destination_folder(self):
        self.destination_folder.set(filedialog.askdirectory())

    def run_sorting(self):
        # Clear console
        global console
        console.configure(state='normal')
        console.delete('1.0', tk.END)
        console.configure(state='disabled')

        # Check if root folder exists
        if not os.path.exists(self.root_folder.get()):
            log("Root folder does not exist.\n")
            return
        
        # Check if destination folder exists
        if not os.path.exists(self.destination_folder.get()):
            log("Destination folder does not exist.\n")
            return

        # Call the function after 2000 milliseconds
        self.after(2000, self.process_images)

    def process_images(self):
        sorter = ImageSorter(
            root_folder=self.root_folder.get(), 
            destination_folder=self.destination_folder.get(),
            include_subfolders=self.include_subfolders.get(),
            excluded_extensions=self.excluded_extensions
        )

        image_files = sorter.find_images()
        sorter.sort_and_copy_images(image_files)

        log(f"Processed and copied {len(image_files)} images.\n")
        log("Done.\n")

def log(text):
    global console
    console.configure(state='normal')
    console.insert(tk.END, text)
    console.configure(state='disabled')      

if __name__ == "__main__":
    app = Application()
    app.mainloop()
