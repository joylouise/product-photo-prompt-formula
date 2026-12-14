import os

TEXT = (
    "FORMULA (swap bracketed words only): Studio e-commerce photo of one "
    "[Product: name, color/material], centered, filling 80% of frame, on "
    "[Background: seamless pure-white sweep], [Angle: 45° three-quarter, eye-level], "
    "[Lens: 85mm, f/8, tack-sharp front to back], [Lighting: softbox 45° left, "
    "fill card right, soft contact shadow], [Style: minimal catalog, "
    "true colors, crisp label, no hands, props, text or watermark], square 1:1.\n"
    "EXAMPLE: Studio e-commerce photo of one matte sage ceramic mug, handle right, centered, "
    "filling 80% of frame, on a seamless pure-white sweep, 45° three-quarter at eye level, "
    "85mm at f/8, tack-sharp, softbox 45° left with fill card right and soft contact "
    "shadow, minimal catalog style, true colors, no hands or props, square 1:1."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
