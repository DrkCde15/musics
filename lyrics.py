import json
import time
import sys

def typewriter(json_path):
    # Carrega o arquivo JSON
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    blocks = data.get("blocks", [])

    # Itera pelos blocos
    for block in blocks:
        lines = block.get("lines", [])
        for item in lines:
            text = item["text"]
            delay_char = item["delay_char"]
            delay_line = item["delay_line"]
            color = item.get("color")

            # Aplica cor se existir
            if color:
                print(f"\033[38;2;{color}m", end="")

            # Imprime caractere por caractere
            for ch in text:
                sys.stdout.write(ch)
                sys.stdout.flush()
                time.sleep(delay_char)

            # Reset de cor
            print("\033[0m")
            time.sleep(delay_line)

        # Linha em branco entre blocos
        print()

if __name__ == "__main__":
    caminho_json = "./musics/ultima_danca.json"
    typewriter(caminho_json)
