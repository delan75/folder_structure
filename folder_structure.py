import os

def list_directory_structure(directory, indent=0, output_file=None):
    try:
        for item in os.listdir(directory):
            item_path = os.path.join(directory, item)
            if os.path.isdir(item_path):
                line = "  " * indent + f"📁 {item}/" + "\n"
                print(line, end="")
                if output_file:
                    output_file.write(line)
                list_directory_structure(item_path, indent + 1, output_file)
            else:
                file_name, file_extension = os.path.splitext(item)
                line = "  " * indent + f"📄 {item} ({file_extension})" + "\n"
                print(line, end="")
                if output_file:
                    output_file.write(line)
    except PermissionError:
        line = "  " * indent + "🚫 [Permission Denied]\n"
        print(line, end="")
        if output_file:
            output_file.write(line)
    except FileNotFoundError:
        line = "  " * indent + "❌ [Directory Not Found]\n"
        print(line, end="")
        if output_file:
            output_file.write(line)

if __name__ == "__main__":
    folder_path = input("Enter the directory path: ").strip()
    if os.path.exists(folder_path) and os.path.isdir(folder_path):
        output_file_path = os.path.join(os.path.dirname(__file__), "folder_structure.txt")
        with open(output_file_path, "w", encoding="utf-8") as output_file:
            output_file.write(f"Folder Structure of: {folder_path}\n\n")
            print(f"\nFolder Structure of: {folder_path}\n")
            list_directory_structure(folder_path, output_file=output_file)
        print(f"\nFolder structure saved to {output_file_path}")
    else:
        print("Invalid directory path. Please enter a valid folder location.")