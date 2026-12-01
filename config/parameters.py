"""Centralized Engineering Constants, Dimensions & Limits (Units: N, mm, MPa, tonne/mm^3)."""

MATERIALS = {
    "AISI_1045_STEEL": {
        "E_mpa": 205000.0,
        "G_mpa": 79300.0,
        "nu": 0.29,
        "rho_tonne_mm3": 7.85e-9,
        "yield_mpa": 530.0,
    },
    "SPRING_STEEL_ASTM_A228": {
        "E_mpa": 207000.0,
        "G_mpa": 79300.0,
        "nu": 0.29,
        "rho_tonne_mm3": 7.85e-9,
        "yield_mpa": 1450.0,
    },
}

SPRING_SPEC = {
    "wire_dia_mm": 4.0,
    "mean_coil_dia_mm": 32.0,
    "active_coils": 8,
    "free_length_mm": 75.0,
    "axial_load_n": 450.0,
    "min_safety_factor": 1.5,
}

GEAR_SPEC = {
    "module_mm": 2.5,
    "num_teeth": 24,
    "face_width_mm": 20.0,
    "pressure_angle_deg": 20.0,
    "bore_dia_mm": 20.0,
    "transmitted_torque_nmm": 45000.0,  # 45 N*m
    "lewis_form_factor_y": 0.337,
    "max_bending_stress_mpa": 180.0,
}

FOUR_BAR_SPEC = {
    "ground_link_mm": 120.0,
    "crank_link_mm": 40.0,
    "coupler_link_mm": 110.0,
    "rocker_link_mm": 90.0,
    "link_thickness_mm": 8.0,
    "pin_hole_dia_mm": 6.0,
}

SHAFT_KEY_SPEC = {
    "shaft_dia_mm": 20.0,
    "shaft_length_mm": 140.0,
    "key_width_mm": 6.0,
    "key_height_mm": 6.0,
    "key_length_mm": 28.0,
    "transmitted_torque_nmm": 45000.0,
    "max_shear_stress_mpa": 120.0,
}
