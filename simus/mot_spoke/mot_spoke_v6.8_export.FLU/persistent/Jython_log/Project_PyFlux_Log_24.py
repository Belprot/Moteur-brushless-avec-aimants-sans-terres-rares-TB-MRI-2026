#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.5.3.FLU\persistent\Jython_log\Project_PyFlux_Log_23.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Sun Jul 12 18:41:16 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

displayIsolines()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['RFB1'].expression='0.1'


ParameterGeom['RFB1'].expression='2'


ParameterGeom['RFB1'].expression='5'


ParameterGeom['RFB1'].expression='7'


ParameterGeom['RFB2'].expression='1'


ParameterGeom['RFB2'].expression='0.1'


ParameterGeom['RFB2'].expression='0.01'


ParameterGeom['RFB2'].name='RFB2 : ATTENTION FAIBLE CAR SUPPRIME'


ParameterGeom['RL4'].expression='19'


ParameterGeom['RL4'].expression='10'


ParameterGeom['RL4'].expression='19'


ParameterGeom['R_D_I'].expression='21'


ParameterGeom['R_D_I'].expression='22'


ParameterGeom['R_D_I'].expression='23'


ParameterGeom['R_D_I'].expression='21'


saveProject()

saveProject()

ParameterGeom['RE1'].expression='3'


saveProject()

meshDomain()

#! Mon Jul 13 00:05:33 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['RFB2'].expression='5'


ParameterGeom['RFB1'].expression='5'


ParameterGeom['RFB1'].expression='3'


ParameterGeom['RFB1'].expression='2.5'


ParameterGeom['RFB2'].expression='4'


ParameterGeom['ANG_FB'].expression='60'


ParameterGeom['ANG_FB'].expression='50'


deleteMesh()

TransfRotation3AnglesPivotCoord['TRS_ROTOR_3'].deleteForce()
FaceAutomatic[7,64,68,67,65,66,70].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1-RL3+0.5',
                      'Asind((RE3/2)/(RR1-RL3+0.5))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1-RL3+1',
                      'Asind((RE3/2)/(RR1-RL3+1))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1-RL3',
                      'Asind((RE3/2)/(RR1-RL3))-1'],
                 nature=Nature['STANDARD'])

Point[290].uvw=['RR1-RL3',
                'Asind((RE3/2)/(RR1-RL3))-2',
                '0']


Point[290].uvw=['RR1-RL3',
                'Asind((RE3/2)/(RR1-RL3))-3',
                '0']


Point[290].uvw=['RR1-RL3',
                'Asind((RE3/2)/(RR1-RL3))-5',
                '0']


Point[290].uvw=['RR1-RL3',
                'Asind((RE3/2)/(RR1-RL3))-4',
                '0']


lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1-RL3',
                      '-Asind((RE3/2)/(RR1-RL3))+4'],
                 nature=Nature['STANDARD'],
                 mesh=MeshPoint['MAGNET'])

lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1-RL3',
                      '-Asind((RE3/2)/(RR1-RL3+1))'],
                 nature=Nature['STANDARD'],
                 mesh=MeshPoint['MAGNET'])

PointCoordinates[292].delete()
lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1-RL3+1',
                      '-Asind((RE3/2)/(RR1-RL3+1))'],
                 nature=Nature['STANDARD'],
                 mesh=MeshPoint['MAGNET'])

PointCoordinates[288].delete()
LineSegment[330].delete()
LineSegment[331].delete()
LineArcPivotCoord[333].delete()
LineArcPivotCoord[334].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[289],
                      Point[265]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[290],
                      Point[292]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[264],
                      Point[292]],
            nature=Nature['STANDARD'])

LineSegment[331].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[290],
                      Point[289]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[291],
                      Point[292]],
            nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[291],
                            Point[284]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[285],
                            Point[290]],
                  nature=Nature['STANDARD'])

startMacroTransaction()
PointCoordinates[289,290,275,291,292,276].color=Color['Pink_Dark']

PointCoordinates[289,290,275,291,292,276].mesh=MeshPoint['MAGNET']

endMacroTransaction()

saveProject()

FaceAutomatic[69].delete()
saveProject()

buildFaces()

result = FaceAutomatic[7,70,66,65,67,69,68,64].propagate(transformation=Transf['TRS_ROTOR_4'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

FaceAutomatic[7,71,72,73,74,75,76,77,78,79].region=RegionFace['ROTOR_IRON']


FaceAutomatic[146,64,68,127,136,128,137,138,130,139,140,132,133,142,134,143,135,144,69,88,65,66,118,70,145,89,100,80,119,101,90,81,120,102,91,82,121,103,92,83,122,104,95,131,123,84,105,96,85,124,106,97,86,125,107,98,87,126,108,99,129].region=RegionFace['MOBILE_AIR']


Face[67].region=RegionFace['MAGNET_1']


Face[117].region=RegionFace['MAGNET_2']


Face[116].region=RegionFace['MAGNET_3']


Face[115].region=RegionFace['MAGNET_4']


Face[114].region=RegionFace['MAGNET_5']


Face[113].region=RegionFace['MAGNET_6']


Face[112].region=RegionFace['MAGNET_7']


Face[111].region=RegionFace['MAGNET_8']


Face[110].region=RegionFace['MAGNET_9']


Face[109].region=RegionFace['MAGNET_10']


Face[109].color=Color['Turquoise']


Face[109].color=Color['Magenta']


saveProject()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

displayIsovalues()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

Face[141].region=RegionFace['MOBILE_AIR']


FaceAutomatic[1,3,42,53,5,4,41,2,19,30,52,40,63,18,29,62,39,28,61,38,16,50,27,49,37,15,60,26,48,36,25,14,59,58,6,13,24,35,47,34,46,23,45,33,44,22,32,21,43,31,20,9,54,10,55,56,11,12,57,51,17,93,94].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_1\variante_spoke_1.png',width=1500,height=1500)
saveProject()

#! Mon Jul 13 09:01:49 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

FaceAutomatic[71,109,117,79].setInvisible()

FaceAutomatic[71,109,117,79,88,144,135,127,136,118,100,89,108,99].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_1\variante_spoke_1_zoom.png',width=1500,height=1500)
FaceAutomatic[64,146,68,65,70,66,69,145].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_1\variante_spoke_1_zoom.png',width=1500,height=1500)
FaceAutomatic[64,146,68,65,70,66,69,145].setVisible()

FaceAutomatic[ALL].setVisible()

result = PointCoordinates[241].computePointDistance(point=[Point[274]])

Line[ALL].setVisible()

saveProject()

deleteMesh()

ParameterGeom['RFB2'].expression='7'


startMacroTransaction()
ParameterGeom['RFB2'].expression='6'

ParameterGeom['RFB2'].name='RFB2'

endMacroTransaction()

ParameterGeom['RFB2'].expression='5'


ParameterGeom['RFB2'].expression='4'


startMacroTransaction()
Scenario['OPTI_FLUX_BAR'].addPilot(pilot=MultiValues(parameter=VariationParameter['RFB2'],
                                                     intervals=[IntervalStepValue(minValue=3.0,
                                                                                  maxValue=7.0,
                                                                                  stepValue=1.0)]))
endMacroTransaction()

meshDomain()

#! Mon Jul 13 10:31:15 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

selectCurrentStep(activeScenario=Scenario['OPTI_FLUX_BAR'],
                  parameterValue=['ANG_FB=50.0',
                                  'RFB2=4.0',
                                  'CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.001'])

result = PointPropagated[382].computePointDistance(point=[Point[401]])

Scenario['600RPM_5_65A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

Scenario(name='600RPM_5_65A_1')

startMacroTransaction()

Scenario['600RPM_5_65A_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['ANGPOS_ROTOR'],
                                                      intervals=[IntervalStepNumber(minValue=-3.0,
                                                                                    maxValue=3.0,
                                                                                    stepNumber=101)]))

Scenario['600RPM_5_65A_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                    value=0.0))

Scenario['600RPM_5_65A_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                    value=0.0))

Scenario['600RPM_5_65A_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                    value=600.0))

endMacroTransaction()

Scenario['600RPM_5_65A_1'].printConfiguration(mode=-1)

startMacroTransaction()
Scenario['600RPM_5_65A_1'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                       value=0.0)
Scenario['600RPM_5_65A_1'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                       value=0.0)
Scenario['600RPM_5_65A_1'].name='COUPLE_DETENTE'
endMacroTransaction()

startMacroTransaction()
Scenario['COUPLE_DETENTE'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                       value=0.0)
Scenario['COUPLE_DETENTE'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                       value=0.0)
endMacroTransaction()

Scenario['COUPLE_DETENTE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

displayIsolines()

result = Scenario['COUPLE_DETENTE'].clone(name='COUPLE_DETENTE_TEMPS')

startMacroTransaction()
Scenario['COUPLE_DETENTE_TEMPS'].removePilot(parameter=VariationParameter['ANGPOS_ROTOR'])
Scenario['COUPLE_DETENTE_TEMPS'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                            intervals=[IntervalStepNumber(minValue=0.0,
                                                                                          maxValue=0.002,
                                                                                          stepNumber=101)]))
Scenario['COUPLE_DETENTE_TEMPS'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                             value=0.0)
Scenario['COUPLE_DETENTE_TEMPS'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                             value=0.0)
endMacroTransaction()

Scenario['COUPLE_DETENTE_TEMPS'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

displayIsolines()

EvolutiveCurve2D(name='Couple_detente_temps',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.002)]),
                 formula=['TorqueElecMag(ROTOR)'])

selectCurrentStep(activeScenario=Scenario['COUPLE_DETENTE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'ANGPOS_ROTOR=-3.0'])

EvolutiveCurve2D(name='couple_detente_pos',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-3.0,
                                                                                 limitMax=3.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

displayIsolines()

selectCurrentStep(activeScenario=Scenario['COUPLE_DETENTE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'ANGPOS_ROTOR=0.0'])

saveProject()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_1\lignes_champ_sans_courant_spoke_v6_5_3.png',width=1500,height=1000)
printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_1\lignes_champ_sans_courant_spoke_v6_5_3.png',width=2000,height=1600)
displayIsolines()

displayArrowsOnMagnet()

displayIsolines()

displayIsolines()

FaceAutomatic[22,33,45,23,34,46,24,35,47,25,36,26,48,37,49,27,38,50,28,39,51,29,40,52,30,4,41,1,3,42,20,31,43,21,44,11,56,12,57,13,58,14,59,15,60,16,61,17,62,18,19,2,63,5,53,9,54,32,10,55,101,145,6,100,89,118,70,127,136,146,128,137,129,138,130,139,131,140,132,141,133,134,143,142,135,144,68,64,65,66,69,88,99,108,126,87,107,98,86,125,106,97,124,85,105,96,123,84,104,95,122,83,103,92,82,121,102,91,120,81,90,119,80].setInvisible()

FaceAutomatic[93].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_1\variante_spoke_1_avec_aimantation.png',width=2000,height=1600)
saveProject()

