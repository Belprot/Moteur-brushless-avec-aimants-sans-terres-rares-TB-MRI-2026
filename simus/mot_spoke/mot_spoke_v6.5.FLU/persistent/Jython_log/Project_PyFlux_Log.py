#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.5.FLU\persistent\Jython_log\Project_PyFlux_Log_21.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('mot_spoke_v6.5.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['SP_4'].expression='6'


ParameterGeom['ANG_FL_BAR'].expression='40'


ParameterGeom['ANG_FL_BAR'].expression='45'


saveProject()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.5.FLU')

displayIsovalues()

displayIsolines()

displayIsolines()

viewGeometry['MAINVIEW'].setProperties(properties=['Result/Isovalues/MinValue=0.0',
                                                   'Result/Isovalues/MaxValue=0.15'])

displayIsovalues()

displayArrows()

displayArrows()

Scenario['600RPM_11_3A'].deleteAllResults()

deleteMesh()

ParameterGeom['SP_1'].expression='0.5'


ParameterGeom['SP_2'].expression='0.5'


ParameterGeom['SP_3'].expression='3'


ParameterGeom['MAG_TH_B'].expression='10'


saveProject()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.5.FLU')

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['MAG_TH_B'].expression='9'


TransfRotation3AnglesPivotCoord['TRS_ROTOR_1'].delete()
TransfRotation3AnglesPivotCoord['TRS_ROTOR_1'].deleteForce()
FaceAutomatic[64].delete()
FaceAutomatic[8,68,67,70,65].delete()
FaceAutomatic[71,69,66].delete()
LineSegment[337,335,332].delete()
ParameterGeom['OFST_A'].expression='4'


ParameterGeom['R_BEG_GAP'].expression='10'


ParameterGeom['R_BEG_GAP'].expression='8'


ParameterGeom['R_BEG_GAP'].expression='2'


ParameterGeom['R_BEG_GAP'].expression='1.5'


ParameterGeom['OFST_A'].expression='1'


ParameterGeom['OFST_A'].name='MAG_GAP_DEP2'


LineSegment[330,331].delete()
PointCoordinates[276].delete()
PointCoordinates[272].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_MAG_BEG/Cosd(Atan2d(R_BEG_GAP/2,R_MAG_BEG))-MAG_GAP_DEP2',
                      'Atan2d(MAG_TH_B/2,R_MAG_BEG)'],
                 nature=Nature['STANDARD'])

PointCoordinates[270].delete()
ParameterGeom['MAG_GAP_DEP2'].expression='3'


saveProject()

printGraphicToFile(fileName='D:\TOPRINT.png',width=2000,height=1024)
saveProject()

saveProject()

#! Fri Jul 10 18:45:28 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.FLU')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_MAG_BEG/Cosd(Atan2d(R_BEG_GAP/2,R_MAG_BEG))-MAG_GAP_DEP2',
                      'Asind((MAG_TH_B/2)/(R_MAG_BEG/Cosd(Atan2d(R_BEG_GAP/2,R_MAG_BEG))-MAG_GAP_DEP2))'],
                 nature=Nature['STANDARD'])

ParameterGeom['MAG_TH_A'].expression='8'


ParameterGeom['MAG_TH_B'].expression='8'


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[270],
                      Point[265]],
            nature=Nature['STANDARD'])

ParameterGeom['MAG_GAP_DEP2'].name='R_G_M2'


ParameterGeom['MAG_LEN'].name='MAG_L'


ParameterGeom['MAG_TH_A'].name='MAG_T2'


ParameterGeom['MAG_TH_B'].name='MAG_T1'


saveProject()

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_MAG_BEG/Cosd(Atan2d(R_BEG_GAP/2,R_MAG_BEG))-R_G_M2',
                      '-Asind((MAG_T1/2)/(R_MAG_BEG/Cosd(Atan2d(R_BEG_GAP/2,R_MAG_BEG))-R_G_M2))'],
                 nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[264],
                      Point[271]],
            nature=Nature['STANDARD'])

saveProject()

saveProject()

