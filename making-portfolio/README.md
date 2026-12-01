# Making: electronics, 3D and interface design

Source files for the projects in my portfolio. I'm a software engineer (nine years at Oracle) moving into design research, making, and design for health.

Each project says who made what, including where AI assistance was used.

## Electronics

### `esp32-display/`: Hello World on a 1.47" screen
`hello_world_display.ino` draws "Hello World" on a Waveshare ESP32-S3 board with a 1.47" ST7789 display (172 × 320). It's the first step toward a small desk display that shows the day's weather.

- Based on the Arduino_GFX "Hello World" example plus the display's register init sequence.
- I wrote the code with help from an AI assistant. The wiring, debugging and decisions are mine.
- Library and board-core versions have to match. A version mismatch was the main bug I worked through.
- Wi-Fi credentials are never committed. The weather version will keep them in `secrets.h`, which is listed in `.gitignore`.

## 3D design

### `3d/name-tag/`: Name tag from a makerspace class
`nameplate.stl` is exported from Autodesk Fusion. **CAD design, not printed.**

- I modelled the name tag itself: the rounded plate with my name on top.
- The icon strip and the magnet part were provided by the makerspace and brought into my design as an assembly. Their source files are not included here because they aren't mine to share.

### `3d/wallet-card-stand/`: Wallet card stand
A phone stand that lives in a wallet card slot: one flat piece, 85 × 54 × 2 mm, that folds on living hinges into a locked A-frame at 63°. **CAD design, not yet printed.**

| File | What it is |
| --- | --- |
| `wallet_stand.stl` | Mesh for slicing and printing |
| `wallet_stand.step` | Solid model, opens in Fusion and other CAD tools |
| `wallet_stand_preview.png` | Top view and unfolded side view |
| `build.py` | Parametric CadQuery script that generates the model |
| `fusion-script/` | The same model as a Fusion script (Utilities → Scripts and Add-Ins) |

- **The brief and design decisions are mine:** carry over versatility, a credit card's footprint, living hinges instead of assembly, a cable notch, and phone and Kobo only.
- **The parametric model and scripts were generated with an AI assistant** as a starting point. I'm now learning to build and refine it myself in Fusion.
- **Still to test:** whether PETG hinges survive repeated folding, and whether a right-angle cable fits under a phone on the 2 mm floor.

## Interface design (Figma)

- **Kolam Library**, an iOS app concept for learning kolam: [Figma file](https://www.figma.com/design/U0z0UeRJ5YmbkNopYVbjXP/Untitled?m=auto&t=woqj1mfRrhu0i7QD-1)
  - Welcome screen steps 1–4 are my own build.
  - The final Welcome polish was applied with AI assistance at my direction.
  - The Library screen was generated with AI assistance from my design decisions.
- **Skincare packaging**, exploded diagrams for an essay: [Figma file](https://www.figma.com/design/fZBuwIWscO7EykgK2w37nR/Untitled?m=auto&t=woqj1mfRrhu0i7QD-1)
  - The illustrations were generated with Adobe Firefly; the labelling and layout were done in Figma.

## Contact
11vaishnaviviswanathan@gmail.com
