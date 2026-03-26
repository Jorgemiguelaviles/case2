import random
import colorsys

def gerar_cores_distintas(n_cores: int):
    """
    Gera cores hex bem distintas usando distribuição no círculo HSV.
    """

    cores = []

    for i in range(n_cores):
        hue = i / n_cores

        r, g, b = colorsys.hsv_to_rgb(hue, 0.9, 0.95)

        hex_color = '#{:02x}{:02x}{:02x}'.format(
            int(r * 255),
            int(g * 255),
            int(b * 255)
        )

        cores.append(hex_color)
    random.shuffle(cores)

    return cores