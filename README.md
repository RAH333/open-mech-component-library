# open-mech-component-library


# Open Mechanical Component & Kinematic Verification Library

An end-to-end, open-source mechanical design, kinematic synthesis, and Finite Element Analysis (FEA) repository built with **Python, CadQuery, Gmsh, and CalculiX**.

## Repository Modules
1. **Machine Elements (`components/`):** Parametric helical compression springs (with Wahl curvature correction) and involute spur gears (with Lewis bending stress validation).
2. **Kinematic Chains (`kinematics/`):** Planar 4-bar Grashof linkage analyzer calculating Degrees of Freedom (DOF), link angles across a 360° crank rotation, and exporting 3D link geometries.
3. **Sub-Assemblies (`assemblies/`):** Pair-wise stepped shaft, parallel sunk key, and gear hub assembly checking keyway shear and bearing crushing stress.
4. **FEA & Auto-Verification (`simulation/` & `verification/`):** Quadratic `C3D10` meshing in Gmsh, CalculiX static analysis under the `N–mm–MPa–tonne/mm³` unit contract, and automated Python acceptance rubrics.

## Quick Start
```bash
pip install -r requirements.txt
chmod +x run_all.sh
./run_all.sh
```


this architecture organizes individual machine elements (springs, gears, shafts), kinematic chains (Grashof 4-bar linkages), and pair-wise contact sub-assemblies (shaft-key-gear) under one centralized parameter engine and automated Python physics verifier.


```
open-mech-component-library/
├── README.md                                 # Project overview, physics formulas & CLI usage
├── requirements.txt                          # Python dependencies (numpy, scipy, cadquery)
├── run_all.sh                                # Master script to build, mesh, solve & verify all modules
├── config/
│   └── parameters.py                         # Centralized dimensions, materials (N-mm-MPa-tonne/mm³) & limits
├── components/
│   ├── 01_helical_spring.py                  # Parametric helical compression spring + Wahl stress math
│   └── 02_involute_spur_gear.py              # Parametric involute spur gear + Lewis bending stress math
├── kinematics/
│   └── 03_four_bar_linkage.py                # Grashof DOF & transmission angle solver + 3D link generator
├── assemblies/
│   └── 04_shaft_key_gear_pair.py             # Stepped shaft + parallel key + gear hub sub-assembly
├── simulation/
│   ├── mesh_component.geo                    # Gmsh C3D10 quadratic tetrahedral meshing script
│   └── static_analysis.inp                   # CalculiX static FEA deck (*ELASTIC, *BOUNDARY, *CLOAD)
└── verification/
    └── 05_verify_library.py                  # Automated analytical + FEA pass/fail grading suite

```
