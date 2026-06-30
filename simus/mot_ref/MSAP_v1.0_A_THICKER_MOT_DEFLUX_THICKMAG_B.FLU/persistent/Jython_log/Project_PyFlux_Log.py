#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG.FLU\persistent\Jython_log\Project_PyFlux_Log_14.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG.FLU')

Curve2d['SENSOR_MAGNET_OK_11'].visible=0

Curve2d['SENSOR_MAGNET_OK_16'].visible=0

Curve2d['SENSOR_MAGNET_OK_17'].visible=0

Curve2d['SENSOR_MAGNET_OK_18'].visible=0

saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['ROTOR_DIA'].expression='63'


ParameterGeom['MAGNET_THICK'].expression='4'


saveProject()

saveProject()

#! Wed Jun 24 16:56:10 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG.FLU')

saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

Scenario[ALL].delete()
Scenario(name='Scenario_1')

startMacroTransaction()

Scenario['Scenario_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                maxValue=0.02,
                                                                                stepNumber=101)]))

Scenario['Scenario_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['CURRENT'],
                                                  intervals=[IntervalStepValue(minValue=5.65,
                                                                               maxValue=28.25,
                                                                               stepValue=5.65)]))

Scenario['Scenario_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                value=600.0))

endMacroTransaction()

Scenario['Scenario_1'].printConfiguration(mode=-1)

startMacroTransaction()
Scenario['SCENARIO_1'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                     intervals=[IntervalListValues(minValue=2.825,
                                                                                   maxValue=28.25,
                                                                                   values=[2.825, 5.65, 11.3, 16.95, 22.6, 28.25])])
Scenario['SCENARIO_1'].name='TORQUE_VS_TIME : en fonction de differents courants'
endMacroTransaction()

saveProject()

#! Wed Jun 24 17:17:21 CEST 2026 loadProject('C:/Users/meven.ricchier/Desktop/Nouveau dossier/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

meshFaces()

SensorPonctual[ALL].delete()
saveProject()

Scenario['TORQUE_VS_TIME'].solve(projectName='C:/Users/meven.ricchier/Desktop/Nouveau dossier/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

saveProject()

#! Thu Jun 25 09:33:58 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

saveProject()

#! Mon Jun 29 11:10:04 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

displayIsovalues()

saveProject()

#! Mon Jun 29 13:49:18 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

Scenario(name='Scenario_1')

startMacroTransaction()

Scenario['Scenario_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                maxValue=0.006,
                                                                                stepNumber=51)]))

Scenario['Scenario_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                value=28.25))

Scenario['Scenario_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                value=-20.0))

Scenario['Scenario_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                value=2000.0))

endMacroTransaction()

Scenario['Scenario_1'].printConfiguration(mode=-1)

startMacroTransaction()
Scenario['SCENARIO_1'].name='TEST_DEFLUX_2000RPM_28_25A'
endMacroTransaction()

Scenario['TEST_DEFLUX_2000RPM_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

saveProject()

lastInstance = GroupRegionFace(name='mag',
                regionface=[RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_8']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=9.6E-4'])

displayIsovalues()

saveProject()

#! Tue Jun 30 08:40:00 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=9.6E-4'])

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.00336'])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['1_DOMAIN']])

selectCurrentStep(activeScenario=Scenario['TORQUE_VS_TIME'],
                  parameterValue=['CURRENT=28.25',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

FaceAutomatic[92,67,6,83,66,65,64,72,82,71,70,69,68,93].setInvisible()

FaceAutomatic[92,67,6,83,66,65,64,72,82,71,70,69,68,93,44,32,43,31,42,3,4,41,52,40,39,51,50,38,49,37,48,36,47,35,46,34,45,33].setInvisible()

selectCurrentStep(activeScenario=Scenario['TORQUE_VS_TIME'],
                  parameterValue=['CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['TORQUE_VS_TIME'],
                  parameterValue=['CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.0016'])

selectCurrentStep(activeScenario=Scenario['TORQUE_VS_TIME'],
                  parameterValue=['CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=8.0E-4'])

selectCurrentStep(activeScenario=Scenario['TORQUE_VS_TIME'],
                  parameterValue=['CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

displayIsolines()

displayIsolines()

FaceAutomatic[92,93,94,47,46,34,35,45,33,44,32,43,31,42,3,4,41,52,40,51,39,50,38,49,37,48,36,68,57,13,58,83,6,67,66,56,11,12,55,10,65,54,9,53,5,64,2,19,82,63,18,72,62,17,71,61,16,70,60,15,59,14,69].setInvisible()

saveProject()

lastInstance = GroupRegionFace(name='MOTOR',
                regionface=[RegionFace['STATOR_IRON'],
                            RegionFace['ROTOR_IRON'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_8']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_3',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MOTOR']])

saveProject()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_thickmag\Induction_magnetique_moteur_thickMag.png',width=1500,height=750)
selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['TORQUE_VS_TIME'],
                  parameterValue=['CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['TORQUE_VS_TIME'],
                  parameterValue=['CURRENT=28.25',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

Scenario(name='Tension_induite_A_VIDE')

startMacroTransaction()

Scenario['Tension_induite_A_VIDE'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                              intervals=[IntervalStepNumber(minValue=0.0,
                                                                                            maxValue=0.02,
                                                                                            stepNumber=24)]))

Scenario['Tension_induite_A_VIDE'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=0.0))

Scenario['Tension_induite_A_VIDE'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                            value=600.0))

endMacroTransaction()

Scenario['Tension_induite_A_VIDE'].printConfiguration(mode=-1)

Scenario['TENSION_INDUITE_A_VIDE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_A_VIDE'],
                  parameterValue=['CURRENT=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.002608695652174'])

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_A_VIDE'],
                  parameterValue=['CURRENT=0.0',
                                  'SPEED=600.0',
                                  'TIME=8.69565217391E-4'])

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_A_VIDE'],
                  parameterValue=['CURRENT=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

Scenario['TENSION_INDUITE_A_VIDE'].deleteAllResults()

startMacroTransaction()
Scenario['TENSION_INDUITE_A_VIDE'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                            value=0.0))
Scenario['TENSION_INDUITE_A_VIDE'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                               value=0.0)
endMacroTransaction()

startMacroTransaction()
Scenario['TENSION_INDUITE_A_VIDE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                              intervals=[IntervalStepNumber(minValue=0.0,
                                                                                            maxValue=0.02,
                                                                                            stepNumber=11)])
Scenario['TENSION_INDUITE_A_VIDE'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                               value=0.0)
Scenario['TENSION_INDUITE_A_VIDE'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                               value=0.0)
endMacroTransaction()

Scenario['TENSION_INDUITE_A_VIDE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_thickmag\Induction_magnetique_moteur_thickMag.png',width=1500,height=800)
selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_4',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

saveProject()

