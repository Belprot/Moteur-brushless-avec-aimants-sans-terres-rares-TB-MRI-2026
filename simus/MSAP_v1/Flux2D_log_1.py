#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

CoilConductor['PH1'].resistanceFormula='0.408'


CoilConductor['PH2'].resistanceFormula='0.408'


CoilConductor['PH3'].resistanceFormula='0.408'


Curve2d['PROPMAG_COGENT_M400_50A_50HZ_1'].visible=0

Curve2d['PROPMAG_N35H_MAGNET_1'].visible=0

saveProject()

closeProject()

exit()
