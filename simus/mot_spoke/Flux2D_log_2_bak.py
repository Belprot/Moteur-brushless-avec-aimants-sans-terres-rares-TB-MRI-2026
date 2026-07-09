#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.0.FLU')

saveProjectAs('mot_spoke_v6.2.FLU')

deleteMesh()

result = checkGeometry()

FaceAutomatic[126].delete()
FaceAutomatic[120].delete()
FaceAutomatic[105,104,74,75,73,103,102,72,101,71,100,70,99,69,98,8,65,77,106,76,85,83,82,81,80,79,78,67,86,124,122,121,119,118,117,116,64,68,115,123,114,113,84,112,111,110,109,108,107].deleteForce()
FaceAutomatic[92,95,96,97,66,87,88,89,90,91].delete()
FaceAutomatic[125].delete()
saveProject()

TransfRotation3AnglesPivotCoord['PROPAGATION_ROTOR'].delete()
TransfRotation3AnglesPivotCoord['PROPAGATION_ROTOR'].deleteForce()
VariationParameter['POS_INI'].referenceValue=0.0


VariationParameter['POS_INI'].referenceValue=-24.0


closeProject()

exit()
