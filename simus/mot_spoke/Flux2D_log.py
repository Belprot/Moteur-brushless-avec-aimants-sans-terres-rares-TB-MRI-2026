#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['MAG_THIC_A'].expression='8'


ParameterGeom['MAG_THIC_A'].expression='9'


FaceAutomatic[94,93,115,99,98,97,96,68,66,85,86,87,88,89,100,101,90,91,92,103,104,95,102,113,63,6,18,17,62,112,111,16,61,60,15,110,59,109,114,14,13,58,108,57,12,56,11,107,55,10,106,54,9,105,53,5,64,2,19].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\autres\MotV6_1.png',width=1500,height=1500)
closeProject()

exit()
