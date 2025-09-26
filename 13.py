import os

def check_symlink(path):
    if os.path.islink(path):
        t = os.readlink(path)
        full_path = os.path.join(os.path.dirname(path), t)
        return os.path.abspath(full_path)
    return None


if __name__ == "__main__":
    path = input("Введите путь для проверки: ").strip()

    result = check_symlink(path)

    if result:
        print(f"Это символическая ссылка -> {result}")
    else:
        print("Это не символическая ссылка")
