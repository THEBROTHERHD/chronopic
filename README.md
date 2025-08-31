# ChronoPic - Image Sorter

A simple GUI application to organize and sort your image collection chronologically based on EXIF metadata.

![ChronoPic Logo](chronopic.png)

## Features

- **Automatic Date Extraction**: Reads EXIF metadata to extract the date when photos were taken
- **Chronological Sorting**: Organizes images by date and renames them with a sequential numbering system
- **Batch Processing**: Process entire folders of images at once
- **Subdirectory Support**: Option to include or exclude subdirectories in the search
- **Fallback Naming**: Uses folder name when EXIF date is not available
- **User-Friendly GUI**: Simple Tkinter-based interface with real-time console output
- **Non-Destructive**: Copies images to destination folder without modifying originals

## Requirements

- Python 3.6+
- Pillow (PIL)
- tkinter (usually comes with Python)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/bildsortierer.git
cd bildsortierer
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### GUI Mode

Run the application:
```bash
python app.py
```

1. Select your source folder containing the images
2. Choose a destination folder where sorted images will be copied
3. Check/uncheck "Include subdirectories" as needed
4. Click "Copy and Sort!" to process your images

### How It Works

ChronoPic processes your images as follows:

1. **Scans** the selected folder for image files (.jpg, .jpeg, .png)
2. **Extracts** the date taken from EXIF metadata
3. **Sorts** images chronologically
4. **Copies** images to the destination with new names following the pattern: `0001_YYYYMMDD_HHMMSS_originalname.jpg`

If EXIF date is unavailable, the folder name is used as a fallback.

## Output Format

Images are renamed following this pattern:
- `XXXX_YYYYMMDD_HHMMSS_originalfilename.ext`
  - `XXXX`: Sequential counter (0001, 0002, etc.)
  - `YYYYMMDD_HHMMSS`: Date and time from EXIF or folder name
  - `originalfilename.ext`: Original filename preserved

## Building Executable

To create a standalone executable:

```bash
pyinstaller ChronoPic.spec
```

The executable will be created in the `dist` folder.

## Project Structure

```
bildsortierer/
├── app.py              # Main application code
├── ChronoPic.spec      # PyInstaller configuration
├── chronopic.png       # Application logo
├── pic/
│   └── chronopic.ico   # Application icon
├── build/              # Build artifacts (generated)
├── dist/               # Distribution files (generated)
└── README.md           # This file
```

## License

This project is free software and comes with ABSOLUTELY NO WARRANTY. It is distributed under the GNU General Public License. See the LICENSE file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

If you encounter any issues or have questions, please open an issue on GitHub.