import time
import os
import math

CHARS = " .:-=+*#%@"

def get_color(val):
    if val < 0.25:
        return "\033[38;5;52m"
    elif val < 0.45:
        return "\033[38;5;124m"
    elif val < 0.65:
        return "\033[38;5;196m"
    elif val < 0.85:
        return "\033[38;5;208m"
    else:
        return "\033[38;5;226m"

RESET = "\033[0m"

def render_eye(openness, width=70, height=28):
    output = ["\033[H"]
    for y in range(height):
        line = ""
        ny = (y / height) * 2 - 1
        for x in range(width):
            nx = (x / width) * 2 - 1
            lid_curve = (1 - nx**2) * openness * 0.85
            if abs(ny) <= lid_curve:
                dist = math.sqrt((nx * 1.1)**2 + (ny * 1.6)**2)
                glint = math.exp(-((nx + 0.12)**2 + (ny + 0.12)**2) * 35)
                if dist < 0.16:
                    val = glint
                elif dist < 0.42:
                    val = 0.55 + 0.35 * math.sin(dist * 25) + glint * 0.6
                else:
                    edge_dist = abs(ny) / max(lid_curve, 0.001)
                    val = 0.28 + 0.4 * (1 - abs(nx)) * (1 - edge_dist * 0.5)
                val = max(0.0, min(1.0, val))
                char_idx = int(val * (len(CHARS) - 1))
                line += get_color(val) + CHARS[char_idx]
            else:
                if abs(abs(ny) - lid_curve) < 0.06 and abs(nx) < 0.95:
                    line += "\033[38;5;88m" + "-"
                else:
                    line += " "
        output.append(line + RESET)
    return "\n".join(output)

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        while True:
            print(render_eye(1.0))
            time.sleep(2.2)
            for op in [0.7, 0.4, 0.15, 0.05]:
                print(render_eye(op))
                time.sleep(0.04)
            for op in [0.15, 0.4, 0.7, 1.0]:
                print(render_eye(op))
                time.sleep(0.04)
    except KeyboardInterrupt:
        print(RESET)

if __name__ == "__main__":
    main()
