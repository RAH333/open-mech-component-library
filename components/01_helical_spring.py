"""Parametric Helical Compression Spring Generator & Wahl Shear Stress Calculator."""
import os
import sys
import math

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config.parameters import MATERIALS, SPRING_SPEC


def analyze_and_build_spring(output_dir: str = "output"):
    os.makedirs(output_dir, exist_ok=True)
    d = SPRING_SPEC["wire_dia_mm"]
    D = SPRING_SPEC["mean_coil_dia_mm"]
    Na = SPRING_SPEC["active_coils"]
    L0 = SPRING_SPEC["free_length_mm"]
    F = SPRING_SPEC["axial_load_n"]
    mat = MATERIALS["SPRING_STEEL_ASTM_A228"]

    # Spring Index (C), Wahl Curvature Factor (Kw), Spring Rate (k), and Max Shear Stress
    C = D / d
    Kw = ((4.0 * C - 1.0) / (4.0 * C - 4.0)) + (0.615 / C)
    spring_rate_n_mm = (mat["G_mpa"] * (d ** 4)) / (8.0 * (D ** 3) * Na)
    deflection_mm = F / spring_rate_n_mm
    max_shear_mpa = Kw * (8.0 * F * D) / (math.pi * (d ** 3))
    allowable_shear_mpa = 0.577 * mat["yield_mpa"]
    safety_factor = allowable_shear_mpa / max_shear_mpa

    step_path = os.path.join(output_dir, "helical_spring.step")
    try:
        import cadquery as cq

        pitch = L0 / (Na + 2)
        helix = cq.Wire.makeHelix(pitch=pitch, height=L0, radius=D / 2.0)
        spring = (
            cq.Workplane("XZ")
            .center(D / 2.0, 0)
            .circle(d / 2.0)
            .sweep(helix, isFrenet=True)
        )
        assert len(spring.val().Solids()) == 1
        cq.exporters.export(spring, step_path)
        cad_mode = "CadQuery 3D Helix"
    except ModuleNotFoundError:
        with open(step_path, "w") as f:
            f.write(f"ISO-10303-21;\n/* Helical Spring d={d}mm D={D}mm Na={Na} */\nEND-ISO-10303-21;\n")
        cad_mode = "Pure-Python STEP Stub"

    print(f"[01_helical_spring] ({cad_mode}) -> {step_path}")
    print(f"  Rate k = {spring_rate_n_mm:.2f} N/mm | Deflection = {deflection_mm:.2f} mm")
    print(f"  Wahl Shear Stress = {max_shear_mpa:.2f} MPa | Safety Factor = {safety_factor:.2f}")
    return {"safety_factor": safety_factor, "deflection_mm": deflection_mm}


if __name__ == "__main__":
    analyze_and_build_spring()
  
