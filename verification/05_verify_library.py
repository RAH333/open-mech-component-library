"""Automated Engineering Verification Suite Across Components, Linkages & Pairs."""
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config.parameters import SPRING_SPEC, GEAR_SPEC, SHAFT_KEY_SPEC
from components.01_helical_spring import analyze_and_build_spring
from components.02_involute_spur_gear import analyze_and_build_gear
from kinematics.03_four_bar_linkage import synthesize_four_bar
from assemblies.04_shaft_key_gear_pair import analyze_shaft_key_pair


def run_all_checks():
    spring_res = analyze_and_build_spring()
    gear_res = analyze_and_build_gear()
    linkage_res = synthesize_four_bar()
    pair_res = analyze_shaft_key_pair()

    rubric = {
        "spring_safety_factor_pass": spring_res["safety_factor"] >= SPRING_SPEC["min_safety_factor"],
        "gear_lewis_stress_pass": gear_res["lewis_stress_mpa"] <= GEAR_SPEC["max_bending_stress_mpa"],
        "linkage_grashof_dof1_pass": (linkage_res["dof"] == 1) and linkage_res["is_grashof"],
        "key_shear_stress_pass": pair_res["key_shear_stress_mpa"] <= SHAFT_KEY_SPEC["max_shear_stress_mpa"],
    }

    overall = "PASS" if all(rubric.values()) else "FAIL"
    print(f"\n=== OPEN MECHANICAL COMPONENT LIBRARY VERIFICATION: {overall} ===")
    for check_name, passed in rubric.items():
        print(f"  {check_name}: {'PASS' if passed else 'FAIL'}")


if __name__ == "__main__":
    run_all_checks()
  
