#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

selectCurrentStep(activeScenario=Scenario['600RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

displayIsovalues()

displayIsolines()

result = Scenario['600RPM_28_25A'].clone(name='600RPM_16_95A')

startMacroTransaction()
Scenario['600RPM_16_95A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                      value=16.95)
endMacroTransaction()

saveProject()

Scenario['600RPM_16_95A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

selectCurrentStep(activeScenario=Scenario['600RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'SPEED=600.0',
                                  'POS_INI=-25.0',
                                  'TIME=0.0'])

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['STATOR_IRON'],
                            RegionFace['ROTOR_IRON']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_t2_smfen\saturation_28_25A_SmFeN.png',width=1300,height=1000)
selectCurrentStep(activeScenario=Scenario['600RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_t2_smfen\saturation_11_3A_SmFeN.png',width=1300,height=1000)
selectCurrentStep(activeScenario=Scenario['600RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'SPEED=600.0',
                                  'POS_INI=-25.0',
                                  'TIME=0.0'])

saveProject()

closeProject()

exit()
