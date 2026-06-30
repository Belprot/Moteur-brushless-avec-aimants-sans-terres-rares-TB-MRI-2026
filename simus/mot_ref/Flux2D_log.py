#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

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

closeProject()

exit()
