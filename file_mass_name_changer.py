import os

def rename_folders_in_folder(folder_path, base_name): 
    folders = os.listdir(folder_path)
    counter = 1

    for folder in folders:
        folder_path_old = os.path.join(folder_path, folder)
        if os.path.isdir(folder_path_old):
            folder_path_new = os.path.join(folder_path, f"{base_name}{counter}")
            os.rename(folder_path_old, folder_path_new)
            counter += 1
            
            
if __name__ == "__main__":
    folder_path = input("Enter the folder path: ")
    base_name = input("Enter the base name for the folders: ")
    rename_folders_in_folder(folder_path, base_name)
    print("Folders have been renamed.")
