#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.3.1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['OFST_A'].expression='1'


ParameterGeom['ROT_BEG_GAP'].expression='4'


ParameterGeom['ROT_BEG_GAP_DEPT'].expression='0.1'


ParameterGeom['OFST_A'].expression='0.1'


ParameterGeom['ROT_BEG_GAP'].expression='5'


ParameterGeom['ROT_BEG_GAP'].expression='4'


FaceAutomatic[116,12,57,6,115,100,99,98,10,55,11,56,13,58,14,59,101,102,15,60,16,61,103,17,62,104,18,63,105,2,19,5,53,66,97,9,54,93,94].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\autres\MotV6_3_1.png',width=1500,height=1500)
closeProject()

exit()
