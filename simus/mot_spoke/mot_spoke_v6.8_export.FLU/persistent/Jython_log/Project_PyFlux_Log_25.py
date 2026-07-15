#! Flux2D 25.0
#! Mon Jul 13 15:17:51 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

FaceAutomatic[ALL].setVisible()

saveProject()

#! Mon Jul 13 19:05:36 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

#! Mon Jul 13 19:05:38 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                             intervals=[IntervalListValues(minValue=0.0,
                                                                                           maxValue=11.3,
                                                                                           values=[0.0, 2.825, 5.65, 8.475, 11.3])])
endMacroTransaction()

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                        value=-24.0))
endMacroTransaction()

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                         value=600.0))
Scenario['BALAYAGE_ANGLE_INIT'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                              intervals=[IntervalStepValue(minValue=-36.0,
                                                                                           maxValue=0.0,
                                                                                           stepValue=1.0)])
Scenario['BALAYAGE_ANGLE_INIT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                              intervals=[IntervalStepNumber(minValue=5.65,
                                                                                            maxValue=11.3,
                                                                                            stepNumber=2)])
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

saveProject()

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-36.0,
                                                                                 limitMax=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=11.3),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

selectCurrentStep(activeScenario=Scenario['BALAYAGE_ANGLE_INIT'],
                  parameterValue=['POS_INI=0.0',
                                  'CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.006'])

EvolutiveCurve3D(name='EvolutiveCurve3D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-36.0,
                                                                                 limitMax=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].delete()
result = Scenario['BALAYAGE_ANGLE_INIT'].clone(name='BALAYAGE_ANGLE_2')

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_2'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                           intervals=[IntervalStepValue(minValue=-40.0,
                                                                                        maxValue=-36.0,
                                                                                        stepValue=1.0)])
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_2'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-40.0,
                                                                                 limitMax=-36.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=11.3),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

selectCurrentStep(activeScenario=Scenario['BALAYAGE_ANGLE_2'],
                  parameterValue=['POS_INI=-36.0',
                                  'CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.006'])

EvolutiveCurve3D(name='EvolutiveCurve3D_4',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-40.0,
                                                                                 limitMax=-36.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

saveProject()

#! Tue Jul 14 09:19:47 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

saveProjectAs('mot_spoke_v6.8.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

TransfRotation3AnglesPivotCoord['TRS_ROTOR_4'].deleteForce()
FaceAutomatic[7,67,65,70,64,68,66,69].delete()
saveProject()

Line[330,331,349,278,332,344,333,334].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[290],
                      Point[265]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[291],
                      Point[264]],
            nature=Nature['STANDARD'])

PointCoordinates[289].delete()
PointCoordinates[292].delete()
LineSegment[278].delete()
LineSegment[330].delete()
PointCoordinates[290].delete()
PointCoordinates[291].delete()
PointCoordinates[275].delete()
PointCoordinates[276].delete()
ParameterGeom['RE4'].expression='3'


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[285],
                      Point[265]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[284],
                      Point[264]],
            nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1-RL3',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1-RL3',
                      '-BETA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[285],
                            Point[275]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[276],
                            Point[284]],
                  nature=Nature['STANDARD'])

saveProject()

ParameterGeom['RL3'].expression='1'


saveProject()

buildFaces()

ParameterGeom['RL3'].expression='2'


PointCoordinates[275,276].color=Color['Pink_Dark']


PointCoordinates[275,276].mesh=MeshPoint['MAGNET']


ParameterGeom['RL3'].expression='1.5'


saveProject()

FaceAutomatic[8,7,66].deleteForce()
LineSegment[283].delete()
LineSegment[282].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[271],
                      Point[275]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[275],
                      Point[283]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[273],
                      Point[276]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[276],
                      Point[279]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[241],
                      Point[270]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[270],
                      Point[269]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[268],
                      Point[269]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[268],
                      Point[244]],
            nature=Nature['STANDARD'])

saveProject()

LineSegment[349].delete()
LineSegment[351].delete()
LineSegment[350].delete()
LineSegment[344].delete()
saveProject()

buildFaces()

saveProject()

result = FaceAutomatic[70,66,68,7,69,67,64,65].propagate(transformation=Transf['TRS_ROTOR_5'],
          repetitionNumber=9,
          buildingOption='Lines',
          regionPropagation='None')

saveProject()

buildFaces()

FaceAutomatic[7,73,69,76,120,117,115,112,110,107,105,102,100,97,95,90,88,85,83,80].region=RegionFace['ROTOR_IRON']


FaceAutomatic[68,66,72,84,89,96,101,106,111,116,75].region=RegionFace['NON_MAG_MAT']


FaceAutomatic[68,78,64,65,138,81,122,123,139,86,71,124,125,140,91,127,126,141,98,128,129,142,103,130,131,143,108,132,133,144,113,134,135,145,118,137,136,121,146,67,79].region=RegionFace['MOBILE_AIR']


FaceAutomatic[68,78,64,65,138,81,122,123,139,86,71,124,125,140,91,127,126,141,98,128,129,142,103,130,131,143,108,132,133,144,113,134,135,145,118,137,136,121,146,67,79].color=Color['Black']


RegionFace['MOBILE_AIR'].color=Color['Turquoise']


Face[70].region=RegionFace['MAGNET_1']


Face[70].color=Color['Turquoise']


Face[70].color=Color['Yellow']


Face[119].region=RegionFace['MAGNET_2']


Face[119].color=Color['Turquoise']


Face[114].region=RegionFace['MAGNET_3']


Face[109].region=RegionFace['MAGNET_4']


Face[104].region=RegionFace['MAGNET_5']


Face[99].region=RegionFace['MAGNET_6']


Face[92].region=RegionFace['MAGNET_7']


Face[87].region=RegionFace['MAGNET_8']


Face[82].region=RegionFace['MAGNET_9']


Face[77].region=RegionFace['MAGNET_10']


Face[77].color=Color['Turquoise']


FaceAutomatic[77,119].color=Color['Magenta']


saveProject()

result = PointCoordinates[271].computePointDistance(point=[Point[368]])

saveProject()

saveProject()

meshDomain()

deleteMesh()

lastInstance = TransfRotation3AnglesPivotCoord(name='TRS_ROTOR_1',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

lastInstance = TransfRotation3AnglesPivotCoord(name='TRS_ROTOR_2',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

lastInstance = TransfRotation3AnglesPivotCoord(name='TRS_ROTOR_3',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

lastInstance = TransfRotation3AnglesPivotCoord(name='TRS_ROTOR_4',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

TransfRotation3AnglesPivotCoord['TRS_ROTOR_5'].deleteForce()
result = FaceAutomatic[70,7,66,68,64,67,69,65].propagate(transformation=Transf['TRS_ROTOR_1'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

meshDomain()

deleteMesh()

FaceAutomatic[126,87,134,86,133,132,85,84,131,83,130,82,129,81,80,128,127,79].region=RegionFace['ROTOR_IRON']


FaceAutomatic[91,90,89,88,98,97,96,95,92].region=RegionFace['NON_MAG_MAT']


FaceAutomatic[67,107,64,65,117,68,108,135,99,118,109,136,100,119,110,137,101,120,111,138,102,121,112,139,103,122,140,113,123,104,114,141,105,124,115,142,106,125,143,116].region=RegionFace['MOBILE_AIR']


buildFaces()

FaceAutomatic[145,144].region=RegionFace['MOBILE_AIR']


Face[78].region=RegionFace['MAGNET_2']


Face[78].color=Color['Turquoise']


Face[77].region=RegionFace['MAGNET_3']


Face[76].region=RegionFace['MAGNET_4']


Face[75].region=RegionFace['MAGNET_5']


Face[74].region=RegionFace['MAGNET_6']


Face[73].region=RegionFace['MAGNET_7']


Face[72].region=RegionFace['MAGNET_8']


Face[71].region=RegionFace['MAGNET_9']


Face[8].region=RegionFace['MAGNET_10']


saveProject()

Face[78].color=Color['Magenta']


saveProject()

saveProject()

meshDomain()

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                         value=600.0))
Scenario['BALAYAGE_ANGLE_INIT'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                              intervals=[IntervalStepValue(minValue=-40.0,
                                                                                           maxValue=0.0,
                                                                                           stepValue=1.0)])
Scenario['BALAYAGE_ANGLE_INIT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                              intervals=[IntervalStepNumber(minValue=5.65,
                                                                                            maxValue=11.3,
                                                                                            stepNumber=2)])
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='mot_spoke_v6.8.FLU')

