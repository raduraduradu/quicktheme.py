import sys, os, shutil, json

if len(sys.argv) != 2:
    print("usage: quicktheme.py <theme file>")
    sys.exit(1)
theme = None
with open("defaults.json", 'r') as f:
    theme = json.load(f)

with open(sys.argv[1], 'r') as f:
    specs = json.load(f)
    for key in specs:
        theme[key] = specs[key]

HOME = os.path.expanduser("~")

def find_replace(fname, target, replacement):
    with open(fname, 'r') as file:
        lines = file.readlines()
        for i in range(len(lines)):
            if lines[i].find(target) != -1:
                lines[i] = f'{replacement}\n'
                print(f'in {fname} at line {i}:\n{lines[i]}\n')
                break

    with open("tempf", 'w') as tempf:
        for line in lines:
            tempf.write(line)


    shutil.copyfile('./tempf', fname)
    os.remove("tempf")


sway_config = f"{HOME}/.config/sway/config"
find_replace(sway_config, "client.focused", f"client.focused \"{theme['color2']}\" \"{theme['color1']}\" \"{theme['text']}\"")
find_replace(sway_config, "output * bg", f"output * bg {theme['wallpaper']} fill")


rgba_bg = theme["termbg"]
rgba_bg = f"{int(rgba_bg[0:2], 16)}, {int(rgba_bg[2:4], 16)}, {int(rgba_bg[4:6], 16)}"

theme["baralpha"] = theme["termalpha"]
waybar_style = f"{HOME}/.config/waybar/style.css"
find_replace(waybar_style, "@define-color primary", f"@define-color primary #{theme['color1']};")
find_replace(waybar_style, "background-color: rgba", f"  background-color: rgba({rgba_bg}, {theme['baralpha']});")

foot_config = f"{HOME}/.config/foot/foot.ini"
find_replace(foot_config, "alpha=", f"alpha={theme['termalpha']}")
find_replace(foot_config, "background=", f"background={theme['termbg']}")

