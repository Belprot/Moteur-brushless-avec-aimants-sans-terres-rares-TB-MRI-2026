#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

Scenario(name='INDUCTION_A_OMEGA_B_IREF')

startMacroTransaction()

Scenario['INDUCTION_A_OMEGA_B_IREF'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                                intervals=[IntervalStepNumber(minValue=0.0,
                                                                                              maxValue=1.0E-4,
                                                                                              stepNumber=10)]))

Scenario['INDUCTION_A_OMEGA_B_IREF'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                              value=5.65))

Scenario['INDUCTION_A_OMEGA_B_IREF'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                              value=-26.8))

Scenario['INDUCTION_A_OMEGA_B_IREF'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                              value=632.0))

endMacroTransaction()

Scenario['INDUCTION_A_OMEGA_B_IREF'].printConfiguration(mode=-1)

Scenario['INDUCTION_A_OMEGA_B_IREF'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

saveProject()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                         value=11.3))
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                         value=-24.0))
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                         value=2000.0))
Scenario['TEST_DEFLUX_2000RPM'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                                         maxValue=0.001,
                                                                                         stepNumber=10)])
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                            value=-38.0)
endMacroTransaction()

Scenario['TEST_DEFLUX_2000RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_MOUVEMENT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

lastInstance = GroupRegionFace(name='Groupspatial_4',
                regionface=[RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_4']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_4',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['S_MAGNET_1'],
                            Groupspatial['GROUPSPATIAL_4']])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_1\induc_aimants_0A_600rpm.png',width=1000,height=1000)
selectCurrentStep(activeScenario=Scenario['INDUCTION_A_OMEGA_B_IREF'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-26.8',
                                  'SPEED=632.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_1\induc_aimants_5.65A_632rpm.png',width=1500,height=1500)
selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-38.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_1\induc_aimants_11.3A_2000rpm.png',width=1000,height=1000)
selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT_2'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-25.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

saveProject()

closeProject()

exit()
