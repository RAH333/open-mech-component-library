"""Pair-Wise Sub-Assembly: Stepped Shaft + Parallel Sunk Key Stress Analysis."""
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config.parameters import SHAFT_KEY_SPEC


def analyze_shaft_key_pair(output_dir: str = "output"):
    os.makedirs(output_dir, exist_ok=True)
    d = SHAFT_KEY_SPEC["shaft_dia_mm"]
    L_shaft = SHAFT_KEY_SPEC["shaft_length_mm"]
    w = SHAFT_KEY_SPEC["key_width_mm"]
    h = SHAFT_KEY_SPEC["key_height_mm"]
    L_key = SHAFT_KEY_SPEC["key_length_mm"]
    T = SHAFT_KEY_SPEC["transmitted_torque_nmm"]

    # Force at shaft surface F = 2*T / d
    tangential_force_n = (2.0 * T) / d
    key_shear_stress_mpa = tangential_force_n / (w * L_key)
    key_crushing_stress_mpa = tangential_force_n / ((h / 2.0) * L_key)

    step_path = os.path.join(output_dir, "shaft_key_assembly.step")
    try:
        import cadquery as cq

        shaft = cq.Workplane("XY").circle(d / 2.0).extrude(L_shaft)
        key = (
            cq.Workplane("XY")
            .workplane(offset=L_shaft / 2.0 - L_key / 2.0)
            .center(0, d / 2.0)
            .box(w, h, L_key, centered=(True, True, False))
        )
        assembly = shaft.union(key)
        cq.exporters.export(assembly, step_path)
        cad_mode = "CadQuery 3D Sub-Assembly"
    except ModuleNotFoundError:
        with open(step_path, "w") as f:
            f.write(f"ISO-10303-21;\n/* Shaft d={d}mm + Key {w}x{h}x{L_key}mm */\nEND-ISO-10303-21;\n")
        cad_mode = "Pure-Python STEP Stub"

    print(f"[04_shaft_key_gear_pair] ({cad_mode}) -> {step_path}")
    print(f"  Key Shear Stress = {key_shear_stress_mpa:.2f} MPa | Crushing Stress = {key_crushing_stress_mpa:.2f} MPa")
    return {"key_shear_stress_mpa": key_shear_stress_mpa}


if __name__ == "__main__":
    analyze_shaft_key_pair()
  
