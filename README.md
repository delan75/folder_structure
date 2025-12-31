# Folder Structure Visualizer

A simple and efficient Python script to recursively list and visualize the directory structure of any given folder. This tool creates a clean, readable tree-like view of your directories and files, complete with helpful icons and file extensions.
This tool helps new developers who are new to coding, explain their folder structure to an AI assistant for example. This helps the AI assistant understand the project better and provide better assistance.

## 🚀 Features

- **Recursive Listing**: Traverses all subdirectories.
- **Visual Clarity**: Uses emojis to distinguish between folders (📁) and files (📄).
- **Auto-Export**: Automatically saves the generated structure to a `folder_structure.txt` file for future reference.
- **Error Handling**: Gracefully handles permission issues and invalid paths.

## 🛠️ Usage

1. **Clone the repository** (or just download the script):
   ```bash
   git clone https://github.com/delan75/folder_structure.git
   cd folder_structure
   ```

2. **Run the script**:
   ```bash
   python folder_structure.py
   ```

3. **Follow the prompt**:
   Enter the full path of the directory you want to visualize when prompted.

## 📄 Example Output

```
Folder Structure of: C:/Users/Example/Project

📁 src/
  📄 main.py (.py)
  📄 utils.py (.py)
📁 docs/
  📄 readme.md (.md)
📄 .gitignore (.gitignore)
```

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
