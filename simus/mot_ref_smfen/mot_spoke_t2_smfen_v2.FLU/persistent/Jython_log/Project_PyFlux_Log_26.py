#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.8.FLU\persistent\Jython_log\Project_PyFlux_Log_25.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Tue Jul 14 10:12:29 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

Scenario['BALAYAGE_ANGLE_INIT'].continueToSolve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU',
                                                option='IterateOnNonConvergentSteps')

saveProject()

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-40.0,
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
                                                                                 limitMin=-40.0,
                                                                                 limitMax=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve3d['EVOLUTIVECURVE3D_2'].visible=0

Curve3d['EVOLUTIVECURVE3D_1'].visible=0

displayIsolines()

Scenario['COUPLE_DETENTE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

saveProject()

saveProject()

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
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

saveProject()

FaceAutomatic[1,2,3,4,5,6,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,67,68,93,94,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,135,136,137,138,139,140,141,142,143,144,145].setInvisible()

saveProject()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_2\variante_spoke_1.png',width=1500,height=1500)
displayArrowsOnMagnet()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_2\variante_spoke_2_avec_aimantation.png',width=2000,height=1600)
saveProject()

saveProject()

#! Tue Jul 14 14:11:44 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

displayArrowsOnMagnet()

selectCurrentStep(activeScenario=Scenario['COUPLE_DETENTE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'ANGPOS_ROTOR=0.0'])

displayArrowsOnMagnet()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_2\variante_spoke_2_avec_aimantation.png',width=2000,height=1600)
selectCurrentStep(activeScenario=Scenario['COUPLE_DETENTE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'ANGPOS_ROTOR=0.36'])

selectCurrentStep(activeScenario=Scenario['COUPLE_DETENTE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'ANGPOS_ROTOR=2.76'])

selectCurrentStep(activeScenario=Scenario['COUPLE_DETENTE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'ANGPOS_ROTOR=3.0'])

loadMacro(fileName='C:/Program Files/Altair/2025/flux/Extensions/Macros/Sensor_Display.PFM')

lastInstance = SensorPredefinedMagForce(name='Sensor_1',
                         support=ComputationSupportFaceRegion(region=[RegionFace['MAGNET_4']]))

predefine['SENSOR_1'].delete()
FaceAutomatic[79,8,126,87,78,134,98,88].setInvisible()

selectCurrentStep(activeScenario=Scenario['COUPLE_DETENTE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'ANGPOS_ROTOR=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_2\variante_spoke_2_zoom.png',width=1500,height=1500)
result = PointCoordinates[271].computePointDistance(point=[Point[275]])

result = PointCoordinates[282].computePointDistance(point=[Point[247]])

exportDXF(fileName='../../../../Downloads/geom')

displayIsovalues()

displayIsovalues()

displayIsolines()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_2\lignes_champ_sans_courant_spoke_v6.8.png',width=2000,height=1600)
displayIsovalues()

displayIsolines()

EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-3.0,
                                                                                 limitMax=3.0)]),
                 formula=['AngSpeed(ROTOR)'])

selectCurrentStep(activeScenario=Scenario['BALAYAGE_ANGLE_INIT'],
                  parameterValue=['POS_INI=-40.0',
                                  'CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

EvolutiveCurve3D(name='EvolutiveCurve3D_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-40.0,
                                                                                 limitMax=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

selectCurrentStep(activeScenario=Scenario['BALAYAGE_ANGLE_INIT'],
                  parameterValue=['POS_INI=-40.0',
                                  'CURRENT=11.3',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

EvolutiveCurve3D(name='EvolutiveCurve3D_4',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-40.0,
                                                                                 limitMax=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=11.3),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve3d['EVOLUTIVECURVE3D_4'].visible=0

Curve3d['EVOLUTIVECURVE3D_3'].visible=0

Curve2d['EVOLUTIVECURVE2D_2'].visible=0

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

selectCurrentStep(activeScenario=Scenario['BALAYAGE_ANGLE_INIT'],
                  parameterValue=['POS_INI=-40.0',
                                  'CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

displayIsovalues()

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['COUPLE_DETENTE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'ANGPOS_ROTOR=0.0'])

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['BALAYAGE_ANGLE_INIT'],
                  parameterValue=['POS_INI=-40.0',
                                  'CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['BALAYAGE_ANGLE_INIT'],
                  parameterValue=['POS_INI=-24.0',
                                  'CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

saveProject()

displayIsovalues()

Scenario(name='TENSION_INDUITE_MOUVEMENT')

startMacroTransaction()

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                                               maxValue=0.03,
                                                                                               stepNumber=151)]))

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                               value=0.0))

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                               value=0.0))

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                               value=600.0))

endMacroTransaction()

Scenario['TENSION_INDUITE_MOUVEMENT'].printConfiguration(mode=-1)

Scenario['TENSION_INDUITE_MOUVEMENT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

saveProject()

