import trimesh
import numpy as np

# ===============================
# Canonical pencil parameters
# ===============================
LENGTH = 170.0          # mm
RADIUS = 3.5
CORE_RADIUS = 1.0
TIP_LENGTH = 18.0
ERASER_LENGTH = 15.0

# ===============================
# Pencil body (wood)
# ===============================
body = trimesh.creation.cylinder(
    radius=RADIUS,
    height=LENGTH - TIP_LENGTH,
    sections=64
)
body.apply_translation([0, 0, (LENGTH - TIP_LENGTH) / 2])

# ===============================
# Graphite core
# ===============================
core = trimesh.creation.cylinder(
    radius=CORE_RADIUS,
    height=LENGTH - TIP_LENGTH,
    sections=32
)
core.apply_translation([0, 0, (LENGTH - TIP_LENGTH) / 2])

# ===============================
# Tip (cone)
# ===============================
tip = trimesh.creation.cone(
    radius=RADIUS,
    height=TIP_LENGTH,
    sections=64
)
tip.apply_translation([0, 0, LENGTH - TIP_LENGTH / 2])

# ===============================
# Eraser
# ===============================
eraser = trimesh.creation.cylinder(
    radius=RADIUS,
    height=ERASER_LENGTH,
    sections=64
)
eraser.apply_translation([0, 0, -ERASER_LENGTH / 2])

# ===============================
# Assemble pencil
# ===============================
pencil = trimesh.Scene([
    body,
    core,
    tip,
    eraser
])

# ===============================
# Export for Pododex
# ===============================
pencil.export("pencil.glb")

print("✔ 3D Pencil exported as pencil.glb")
