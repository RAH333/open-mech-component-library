#!/usr/bin/env bash
set -e

echo "=== 1. Generating Parametric Machine Elements ==="
python3 components/01_helical_spring.py
python3 components/02_involute_spur_gear.py

echo "=== 2. Running 4-Bar Kinematic Synthesis & 3D Links ==="
python3 kinematics/03_four_bar_linkage.py

echo "=== 3. Building Shaft-Key-Gear Sub-Assembly ==="
python3 assemblies/04_shaft_key_gear_pair.py

echo "=== 4. Running Automated Engineering Verification Suite ==="
python3 verification/05_verify_library.py
