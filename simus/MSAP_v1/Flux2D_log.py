#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

displayArrowsOnMagnet()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\aimantation.png',width=500,height=250)
FaceAutomatic[1,3,42,20,84,4,41].setInvisible()

FaceAutomatic[31].setInvisible()

FaceAutomatic[43].setInvisible()

FaceAutomatic[21].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\aimantation.png',width=750,height=750)
closeProject()

exit()
