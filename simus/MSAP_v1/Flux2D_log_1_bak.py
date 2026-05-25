#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

displayIsovalues()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\Topologie_ref_zoom.png',width=1500,height=1000)
FaceAutomatic[1,2,3,4,5,6,8,9,10].setVisible()

FaceAutomatic[ALL].setInvisible()

FaceAutomatic[1,2,3,4,5,6,8].setVisible()

FaceAutomatic[6].setInvisible()

FaceAutomatic[8].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\Topologie_ref_zoom_stator.png',width=1500,height=1000)
FaceAutomatic[2,4,1,3,5].setVisible()

FaceAutomatic[5,1,3,4,2].setInvisible()

FaceAutomatic[ALL].setVisible()

FaceAutomatic[8,84,64,82].setVisible()

FaceAutomatic[ALL].setInvisible()

FaceAutomatic[82,84,64,8].setVisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\Topologie_ref_zoom_rotor.png',width=1500,height=1000)
printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\Topologie_ref_zoom_rotor.png',width=1500,height=1000)
saveProject()

closeProject()

exit()
