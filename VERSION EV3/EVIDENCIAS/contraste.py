"""Relación de contraste WCAG de los colores del prototipo, antes y después de corregir.
Uso: python contraste.py > ../contraste.csv"""
def lum(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la + 0.05) / (lb + 0.05)
pares = [
    ("Texto principal", "#172b3a", "#ffffff", 4.5, None),
    ("Gris secundario / blanco", "#687986", "#ffffff", 4.5, "#5b6b77"),
    ("Gris secundario / fondo", "#687986", "#f4f7f8", 4.5, "#5b6b77"),
    ("Texto blanco / botón verde", "#ffffff", "#1d8b80", 4.5, "#14756b"),
    ("Texto verde / fondo", "#1d8b80", "#f4f7f8", 4.5, "#14756b"),
    ("Estado pendiente", "#8a5b0a", "#fff4db", 4.5, None),
    ("Indicador de foco / blanco", "#e0a83d", "#ffffff", 3.0, "#b45309"),
]
print("Elemento;Primer plano;Fondo;Mínimo;Antes;Color corregido;Después")
for n, f, b, m, nuevo in pares:
    antes = ratio(f, b)
    if nuevo:
        fg, bg = (f, nuevo) if f == "#ffffff" else (nuevo, b)
        despues = f"{ratio(fg, bg):.2f}:1"
    else:
        despues = "sin cambio"
    print(f"{n};{f};{b};{m}:1;{antes:.2f}:1;{nuevo or '-'};{despues}")
