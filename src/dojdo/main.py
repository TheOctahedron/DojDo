from dojdo.config import config
import tomllib

with open("pyproject.toml", "rb") as file:
    pyproject = tomllib.load(file)
version_of_project = pyproject["project"]["version"]



def main():
    while True:
        print(f"-- DojDo {version_of_project} --")

        print()
        print("1. NumPy (CPU)")
        print("2. CuPy (GPU)")
        print()

        print("Enter The Number Of Selected Backend Mode.")
        selected_backend_mode = input("> ").lower().strip()
        try:

            match selected_backend_mode:
                case "1" | "numpy" | "cpu" | "numpy (cpu)":
                    import numpy as backend_mode
                    config['backend_mode'] = "numpy"
                    break

                case "2" | "cupy" | "gpu" | "cupy (gpu)":
                    import cupy as backend_mode
                    config['backend_mode'] = "cupy"
                    break

                case _:
                    print("ERROR: Backend is not found.")
                    continue

        except (ModuleNotFoundError, ImportError) as error:
            print(f"ERROR: {error}")
            continue

    print()
    print(f"Selected Backend Mode: {config['backend_mode']}")

if __name__ == "__main__":
    main()