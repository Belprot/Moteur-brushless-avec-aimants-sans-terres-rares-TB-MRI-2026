#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.8.FLU\persistent\Jython_log\Project_PyFlux_Log_27.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Thu Jul 16 14:38:58 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                         value=5.65))
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                         value=-26.5))
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                         value=608.0))
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                                         maxValue=1.0E-4,
                                                                                         stepNumber=10)])
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].name='INDUCTION_A_OMEGA_B_IREF'
endMacroTransaction()

Scenario['INDUCTION_A_OMEGA_B_IREF'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

Scenario['INDUCTION_A_OMEGA_B_IREF'].deleteAllResults()

startMacroTransaction()
Scenario['INDUCTION_A_OMEGA_B_IREF'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                               value=603.0)
endMacroTransaction()

Scenario['INDUCTION_A_OMEGA_B_IREF'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

saveProject()

result = Scenario['TEST_DEFLUX_1500RPM'].clone(name='TEST_DEFLUX_2000RPM')

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                         value=11.3))
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                         value=-37.7))
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                         value=2000.0))
Scenario['TEST_DEFLUX_2000RPM'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                                         maxValue=0.001,
                                                                                         stepNumber=10)])
endMacroTransaction()

Scenario['TEST_DEFLUX_2000RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

Scenario['TEST_DEFLUX_2000RPM'].continueToSolve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU',
                                                option='IterateOnNonConvergentSteps')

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
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_4',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_4']])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_2\induc_aimants_0A_600rpm.png',width=1000,height=1000)
selectCurrentStep(activeScenario=Scenario['INDUCTION_A_OMEGA_B_IREF'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-26.5',
                                  'SPEED=603.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_2\induc_aimants_5.65A_603rpm.png',width=1500,height=1500)
selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-37.7',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_2\induc_aimants_11.3A_2000rpm.png',width=1000,height=1000)
saveProject()

saveProject()

