#! Flux2D 25.0
#! Wed Jun 24 17:44:16 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario(name='TEST')

startMacroTransaction()

Scenario['TEST'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                            intervals=[IntervalStepNumber(minValue=0.0,
                                                                          maxValue=0.001,
                                                                          stepNumber=2)]))

Scenario['TEST'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                          value=5.65))

endMacroTransaction()

Scenario['TEST'].printConfiguration(mode=-1)

Scenario['TEST'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\induction_aimants_5_65A_600rpm.png',width=1000,height=1000)
saveProject()

saveProject()

