#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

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

closeProject()

exit()
