#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.6.FLU\persistent\Jython_log\Project_PyFlux_Log_23.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('mot_spoke_v6.6.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

deleteMesh()

TransfRotation3AnglesPivotCoord['TRS_ROTOR_3'].delete()
TransfRotation3AnglesPivotCoord['TRS_ROTOR_3'].deleteForce()
FaceAutomatic[7,67,64,68,69,65,70,66].delete()
LineSegment[342].delete()
LineSegment[343].delete()
LineSegment[280].delete()
LineSegment[279].delete()
LineSegment[284].delete()
LineSegment[322].delete()
LineSegment[324].delete()
ParameterGeom['RE1'].expression='8'


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL1-RL2)/Cosd((Atan2d(RE1/2,R_D_O/2-RL1-RL2)))',
                      'Atan2d(RE1/2,R_D_O/2-RL1-RL2)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL1-RL2)/Cosd((Atan2d(RE1/2,R_D_O/2-RL1-RL2)))',
                      '-Atan2d(RE1/2,R_D_O/2-RL1-RL2)'],
                 nature=Nature['STANDARD'])

ParameterGeom['RL2'].expression='2'


ParameterGeom['RL1'].expression='1'


ParameterGeom['RL1'].expression='0.5'


ParameterGeom['RL1'].expression='1'


Point[262].uvw=['(R_D_O/2-RL1)/Cosd((Atan2d(RE1/2,R_D_O/2-RL1)))',
                'Atan2d(RE1/2,R_D_O/2-RL1)',
                '0']


Point[263].uvw=['(R_D_O/2-RL1)/Cosd((Atan2d(RE1/2,R_D_O/2-RL1)))',
                '-Atan2d(RE1/2,R_D_O/2-RL1)',
                '0']


PointCoordinates[286].delete()
PointCoordinates[287].delete()
ParameterGeom['RL2'].expression='1.5'


ParameterGeom['RE1'].expression='10'


ParameterGeom['RE1'].expression='9'


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[288],
                      Point[246]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[261],
                      Point[289]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[289],
                      Point[263]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[263],
                      Point[262]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[262],
                      Point[288]],
            nature=Nature['STANDARD'])

Point[288].uvw=['(R_D_O/2-RL1-RL2)/Cosd((Atan2d(RE1/2,R_D_O/2-RL1-RL2)))',
                'Atan2d(RE1/2,R_D_O/2-RL1-RL2)-2',
                '0']


Point[288].uvw=['(R_D_O/2-RL1-RL2)/Cosd((Atan2d(RE1/2,R_D_O/2-RL1-RL2)))',
                'Atan2d(RE1/2,R_D_O/2-RL1-RL2)-1',
                '0']


Point[288].uvw=['(R_D_O/2-RL1-RL2)/Cosd((Atan2d(RE1/2,R_D_O/2-RL1-RL2)))',
                'Atan2d(RE1/2,R_D_O/2-RL1-RL2)-0.5',
                '0']


Point[288].uvw=['(R_D_O/2-RL1-RL2)/Cosd((Atan2d(RE1/2,R_D_O/2-RL1-RL2)))',
                'Atan2d(RE1/2,R_D_O/2-RL1-RL2)-0.75',
                '0']


Point[288].uvw=['(R_D_O/2-RL1-RL2)/Cosd((Atan2d(RE1/2,R_D_O/2-RL1-RL2)))',
                'Atan2d(RE1/2,R_D_O/2-RL1-RL2)-0.9',
                '0']


Point[288].uvw=['(R_D_O/2-RL1-RL2)/Cosd((Atan2d(RE1/2,R_D_O/2-RL1-RL2)))',
                'Atan2d(RE1/2,R_D_O/2-RL1-RL2)-1',
                '0']


Point[289].uvw=['(R_D_O/2-RL1-RL2)/Cosd((Atan2d(RE1/2,R_D_O/2-RL1-RL2)))',
                '-Atan2d(RE1/2,R_D_O/2-RL1-RL2)-1',
                '0']


Point[289].uvw=['(R_D_O/2-RL1-RL2)/Cosd((Atan2d(RE1/2,R_D_O/2-RL1-RL2)))',
                '-Atan2d(RE1/2,R_D_O/2-RL1-RL2)+1',
                '0']


ParameterGeom['R_D_I'].expression='24'


ParameterGeom['R_D_I'].expression='25'


ParameterGeom['R_D_I'].expression='26'


ParameterGeom['ANG_FB'].expression='10'


ParameterGeom['ANG_FB'].expression='20'


saveProject()

PointCoordinates[288,289].mesh=MeshPoint['MAGNET']


PointCoordinates[288,289].color=Color['Pink_Dark']


saveProject()

saveProject()

buildFaces()

result = FaceAutomatic[7,69,65,66,64,67,68].propagate(transformation=Transf['TRS_ROTOR_4'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

FaceAutomatic[7,70,71,73,72,74,75,76,77,78].region=RegionFace['ROTOR_IRON']


FaceAutomatic[126,69,65,64,67,68,87,116,125,115,124,136,114,123,113,122,112,121,111,120,110,119,109,118,117,98,134,86,97,133,85,96,132,84,135,95,83,131,130,82,92,91,81,129,90,128,80,89,127,79,88,108].region=RegionFace['MOBILE_AIR']


Face[66].region=RegionFace['MAGNET_1']


Face[107].region=RegionFace['MAGNET_2']


Face[106].region=RegionFace['MAGNET_3']


Face[105].region=RegionFace['MAGNET_4']


Face[104].region=RegionFace['MAGNET_5']


Face[103].region=RegionFace['MAGNET_6']


Face[102].region=RegionFace['MAGNET_7']


Face[101].region=RegionFace['MAGNET_8']


Face[100].region=RegionFace['MAGNET_9']


Face[99].region=RegionFace['MAGNET_10']


saveProject()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.6.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

displayArrows()

displayArrows()

displayIsolines()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['RFB1'].expression='1'


ParameterGeom['RFB2'].expression='1'


ParameterGeom['RE1'].expression='10'


ParameterGeom['RE1'].expression='11'


ParameterGeom['RE1'].expression='12'


meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.6.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='H',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['1_DOMAIN']])

displayIsolines()

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['1_DOMAIN']])

displayArrows()

displayIsovalues()

displayIsovalues()

displayArrows()

selectCurrentStep(activeScenario=Scenario['600RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

displayIsolines()

displayIsovalues()

displayIsolines()

saveProject()

saveProject()

