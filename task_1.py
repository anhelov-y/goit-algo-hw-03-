import os
import shutil

def sort_files(src_dir, dst_dir):
    try:
        items = os.listdir(src_dir)
    except Exception as e:
        print(f"Не можу прочитати {src_dir}: {e}")
        return

    for item in items:
        full_path = os.path.join(src_dir, item)

        if os.path.isdir(full_path):
            sort_files(full_path, dst_dir)
        else:
            try:
                ext = os.path.splitext(item)[1].lower()
                if ext == "":
                    ext = "no_ext"

                ext_folder = os.path.join(dst_dir, ext.replace(".", ""))

                if not os.path.exists(ext_folder):
                    os.makedirs(ext_folder)

                shutil.copy2(full_path, ext_folder)

            except Exception as e:
                print(f"Помилка копіювання {item}: {e}")


def main():
    src = input("Введіть шлях до вихідної директорії: ").strip()

    if not os.path.exists(src):
        print("Вихідна директорія не існує!")
        return

    dst = input("Введіть шлях до директорії призначення (Enter — dist): ").strip()
    if dst == "":
        dst = "dist"

    if not os.path.exists(dst):
        os.makedirs(dst)

    sort_files(src, dst)

    print(f"Готово! Файли розсортовано у: {dst}")


if __name__ == "__main__":
    main()
