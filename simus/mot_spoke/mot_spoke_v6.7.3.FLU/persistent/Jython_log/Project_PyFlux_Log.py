#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.7.1.FLU\persistent\Jython_log\Project_PyFlux_Log_24.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Sun Jul 12 23:10:25 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.7.1.FLU')

saveProjectAs('mot_spoke_v6.7.2.FLU')

PointCoordinates[274].delete()
PointCoordinates[270].delete()
PointCoordinates[241].delete()
PointCoordinates[269].delete()
PointCoordinates[244].delete()
result = checkGeometry()

saveProject()

startMacroTransaction()
PointCoordinates[300,301,305,304,288,289,290,291,293,292,308,309,246,261,310,311,307,306,302,303,299,298,297,296,295,294].color=Color['Pink_Dark']

PointCoordinates[300,301,305,304,288,289,290,291,293,292,308,309,246,261,310,311,307,306,302,303,299,298,297,296,295,294].mesh=MeshPoint['MAGNET']

endMacroTransaction()

LineSegment[282].delete()
LineSegment[348].delete()
LineSegment[283].delete()
LineSegment[347].delete()
LineArcPivotCoord[341].delete()
LineArcPivotCoord[341].delete()
PointCoordinates[281].delete()
PointCoordinates[277].delete()
PointCoordinates[277].delete()
Point[ALL].setVisible()

PointCoordinates[277].deleteForce()
PointCoordinates[281].deleteForce()
result = checkGeometry()

saveProject()

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[271],
                      Point[282]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[273],
                      Point[280]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[279],
                      Point[248]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[282],
                      Point[247]],
            nature=Nature['STANDARD'])

saveProject()

PointCoordinates[282].deleteForce()
PointCoordinates[283].deleteForce()
PointCoordinates[279].delete()
PointCoordinates[279].deleteForce()
PointCoordinates[280].deleteForce()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[247],
                      Point[271]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[273],
                      Point[248]],
            nature=Nature['STANDARD'])

saveProject()

buildFaces()

result = FaceAutomatic[64,69,67,66,65,68,70,72,71,7].propagate(transformation=Transf['TRS_ROTOR_4'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

saveProject()

buildFaces()

FaceAutomatic[7,156,157,158,159,160,161,162,163,164].region=RegionFace['ROTOR_IRON']


FaceAutomatic[166,83,74,84,75,85,76,86,77,87,78,88,79,89,80,90,81,69,64,82,73,102,111,120,129,147,138,165,130,121,103,112,148,139,140,131,149,122,104,113,141,150,132,123,105,114,142,151,133,124,115,106,143,152,134,125,107,116,144,153,135,126,108,117,145,154,136,127,109,118,119,110,146,155,137,128,72,71,66,65,68,70].region=RegionFace['MOBILE_AIR']


Face[67].region=RegionFace['MAGNET_1']


Face[101].region=RegionFace['MAGNET_2']


Face[100].region=RegionFace['MAGNET_3']


Face[99].region=RegionFace['MAGNET_4']


Face[98].region=RegionFace['MAGNET_5']


Face[97].region=RegionFace['MAGNET_6']


Face[96].region=RegionFace['MAGNET_7']


Face[95].region=RegionFace['MAGNET_8']


Face[92].region=RegionFace['MAGNET_9']


Face[91].region=RegionFace['MAGNET_10']


saveProject()

saveProject()

saveProjectAs('mot_spoke_v6.7.3.FLU')

ParameterGeom['RL8'].expression='1'


ParameterGeom['RE6'].expression='0.7'


ParameterGeom['RE6'].expression='1'


ParameterGeom['RL8'].expression='1.2'


saveProject()

meshDomain()

deleteMesh()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.7.3.FLU')

displayIsovalues()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsolines()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['RL3'].expression='2'


ParameterGeom['RL3'].expression='1'


ParameterGeom['RL4'].expression='22'


saveProject()

ParameterGeom['RX3'].expression='11'


ParameterGeom['RX1'].expression='1'


ParameterGeom['RX2'].expression='7'


ParameterGeom['RX2'].expression='4'


ParameterGeom['RX2'].expression='5'


ParameterGeom['RX3'].expression='12'


ParameterGeom['RX3'].expression='8'


ParameterGeom['RX3'].expression='9'


ParameterGeom['RL7'].expression='20'


ParameterGeom['RL7'].expression='22'


ParameterGeom['RL6'].expression='12'


ParameterGeom['RL6'].expression='13'


ParameterGeom['RL5'].expression='7'


ParameterGeom['RL5'].expression='6'


saveProject()

saveProject()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.7.3.FLU')

displayIsolines()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsolines()

displayIsovalues()

displayArrows()

displayIsolines()

displayIsovalues()

displayArrows()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['RL1'].expression='0.3'


ParameterGeom['RE5'].expression='7'


ParameterGeom['RE3'].expression='6'


ParameterGeom['RE3'].expression='6.5'


ParameterGeom['RE2'].expression='6.5'


ParameterGeom['RL7'].expression='20'


ParameterGeom['RL7'].expression='18'


ParameterGeom['RL7'].expression='20'


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v6.7.3.FLU')

displayIsovalues()

displayIsovalues()

displayIsolines()

displayArrows()

displayIsolines()

displayIsovalues()

displayArrows()

saveProject()

#! Thu Jul 16 18:09:25 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.7.3.FLU')

displayIsovalues()

FaceAutomatic[93,94].setInvisible()

FaceAutomatic[166,75,84,85,76,86,77,87,78,88,79,89,80,90,81,69,64,82,73,83,74,140,149,131,122,104,113,141,150,132,165,6,56,11,55,10,112,103,121,130,148,139,111,102,120,9,54,53,5,129,147,138,65,66,68,2,19,63,18,62,17,61,16,60,15,14,59,13,58,12,57,123,105,114,142,151,133,124,106,115,143,152,134,125,107,116,144,153,135,126,108,117,145,154,136,127,109,118,146,155,137,128,110,119,72,71,70].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\MotV6_7_3.png',width=1500,height=1500)
saveProject()

