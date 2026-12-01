// Gmsh Quadratic Tetrahedral (C3D10) Meshing Script for Generated STEP Parts
SetFactory("OpenCASCADE");

Merge "../output/spur_gear.step";

Mesh.CharacteristicLengthMin = 1.5;
Mesh.CharacteristicLengthMax = 3.0;
Mesh.ElementOrder = 2;
Mesh.SecondOrderIncomplete = 1;

Physical Volume("COMPONENT_BODY") = {1};
Mesh 3;
