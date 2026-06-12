#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_OC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

CoilConductor['PH1'].resistanceFormula='0.425'


CoilConductor['PH2'].resistanceFormula='0.425'


CoilConductor['PH3'].resistanceFormula='0.425'


saveProject()

FaceAutomatic[84,1,3,4,8,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,73,74,75,76,77,78,79,80,81,93,94].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\geom_air.png',width=500,height=500)
closeProject()

exit()
