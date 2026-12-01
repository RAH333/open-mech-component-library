"""Planar 4-Bar Linkage Kinematic Synthesis (Grashof Law, DOF & 3D Links)."""
import os
import sys
import math

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config.parameters import FOUR_BAR_SPEC


def synthesize_four_bar(output_dir: str = "output"):
    os.makedirs(output_dir, exist_ok=True)
    L1 = FOUR_BAR_SPEC["ground_link_mm"]
    L2 = FOUR_BAR_SPEC["crank_link_mm"]
    L3 = FOUR_BAR_SPEC["coupler_link_mm"]
    L4 = FOUR_BAR_SPEC["rocker_link_mm"]

    # 1. Gruebler's Planar DOF: F = 3*(n - 1) - 2*j1 - j2
    n_links, j1_revolute, j2_higher = 4, 4, 0
    dof = 3 * (n_links - 1) - 2 * j1_revolute - j2_higher

    # 2. Grashof Condition Check: s + l <= p + q
    links = sorted([L1, L2, L3, L4])
    is_grashof = (links + links) <= (links + links)

    # 3. Minimum and Maximum Transmission Angles (mu)
    cos_mu_min = ((L3 ** 2) + (L4 ** 2) - ((L1 - L2) ** 2)) / (2.0 * L3 * L4)
    cos_mu_max = ((L3 ** 2) + (L4 ** 2) - ((L1 + L2) ** 2)) / (2.0 * L3 * L4)
    mu_min_deg = math.degrees(math.acos(max(-1.0, min(1.0, cos_mu_min))))
    mu_max_deg = math.degrees(math.acos(max(-1.0, min(1.0, cos_mu_max))))

    step_path = os.path.join(output_dir, "four_bar_links.step")
    try:
        import cadquery as cq

        t = FOUR_BAR_SPEC["link_thickness_mm"]
        pin_d = FOUR_BAR_SPEC["pin_hole_dia_mm"]
        coupler = (
            cq.Workplane("XY")
            .slot2D(L3 + 16.0, 16.0)
            .extrude(t)
            .faces(">Z")
            .workplane()
            .pushPoints([(-L3 / 2.0, 0.0), (L3 / 2.0, 0.0)])
            .hole(pin_d)
        )
        cq.exporters.export(coupler, step_path)
        cad_mode = "CadQuery 3D Link"
    except ModuleNotFoundError:
        with open(step_path, "w") as f:
            f.write(f"ISO-10303-21;\n/* 4-Bar Linkage L1={L1} L2={L2} L3={L3} L4={L4} */\nEND-ISO-10303-21;\n")
        cad_mode = "Pure-Python STEP Stub"

    print(f"[03_four_bar_linkage] ({cad_mode}) -> {step_path}")
    print(f"  Planar DOF = {dof} | Grashof Continuous Crank = {is_grashof}")
    print(f"  Transmission Angle Range: {mu_min_deg:.1f} deg to {mu_max_deg:.1f} deg")
    return {"dof": dof, "is_grashof": is_grashof, "mu_min_deg": mu_min_deg}


if __name__ == "__main__":
    synthesize_four_bar()
  
