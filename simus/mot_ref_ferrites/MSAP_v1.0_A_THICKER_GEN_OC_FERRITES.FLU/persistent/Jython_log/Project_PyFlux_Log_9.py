saveProject()

#! Wed Jun 24 13:25:44 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_ferrites_v1/MSAP_v1.0_A_THICKER_GEN_OC_FERRITES.FLU')

Curve2d['EVOLUTIVECURVE2D_3'].visible=0

Curve2d['EXTRAPOLATED_CURVE'].visible=0

Curve2d['SPECTRUM'].visible=0

Curve2d['EVOLUTIVECURVE2D_2'].visible=0

FaceAutomatic[ALL].setVisible()

saveProject()

#! Thu Jul 02 14:53:17 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/MSAP_v1.0_A_THICKER_GEN_OC_FERRITES.FLU')

Scenario['SCENARIO_1'].delete()
Scenario['PERIODE_ET_DEMI'].delete()
Scenario['COUPLE_RELUCTANT'].delete()
DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Material['FB9NF'].propertyBH=PropertyBhMagnetOneDirection(br='0.44',
                                                          mur='1.354')

Material['FB9NF'].name='FB6N : Ferrites TDK'

endMacroTransaction()

saveProject()

Scenario(name='600RPM_5_65A')

startMacroTransaction()

Scenario['600RPM_5_65A'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                    intervals=[IntervalStepNumber(minValue=0.0,
                                                                                  maxValue=0.02,
                                                                                  stepNumber=51)]))

Scenario['600RPM_5_65A'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                  value=5.65))

Scenario['600RPM_5_65A'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INIT'],
                                                  value=-4.0))

Scenario['600RPM_5_65A'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED_RPM'],
                                                  value=600.0))

endMacroTransaction()

Scenario['600RPM_5_65A'].printConfiguration(mode=-1)

Scenario['600RPM_5_65A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/MSAP_v1.0_A_THICKER_GEN_OC_FERRITES.FLU')

displayIsovalues()

lastInstance = GroupRegionFace(name='mag',
                regionface=[RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

result = Scenario['600RPM_5_65A'].clone(name='600RPM_28_25A')

startMacroTransaction()
Scenario['600RPM_28_25A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                      value=28.25)
Scenario['600RPM_28_25A'].pilots['POS_INIT']=MonoValue(parameter=VariationParameter['POS_INIT'],
                                                       value=-6.0)
endMacroTransaction()

selectCurrentStep(activeScenario=Scenario['600RPM_5_65A'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INIT=-4.0',
                                  'SPEED_RPM=600.0',
                                  'TIME=8.0E-4'])

selectCurrentStep(activeScenario=Scenario['600RPM_5_65A'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INIT=-4.0',
                                  'SPEED_RPM=600.0',
                                  'TIME=0.0048'])

selectCurrentStep(activeScenario=Scenario['600RPM_5_65A'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INIT=-4.0',
                                  'SPEED_RPM=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['600RPM_5_65A'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INIT=-4.0',
                                  'SPEED_RPM=600.0',
                                  'TIME=0.02'])

Scenario['600RPM_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/MSAP_v1.0_A_THICKER_GEN_OC_FERRITES.FLU')

selectCurrentStep(activeScenario=Scenario['600RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INIT=-6.0',
                                  'SPEED_RPM=600.0',
                                  'TIME=0.0152'])

Scenario(name='BALAYAGE_ANGLE_INIT')

startMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                                         maxValue=0.006,
                                                                                         stepNumber=2)]))

Scenario['BALAYAGE_ANGLE_INIT'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                         value=28.25))

Scenario['BALAYAGE_ANGLE_INIT'].addPilot(pilot=MultiValues(parameter=VariationParameter['POS_INIT'],
                                                           intervals=[IntervalStepValue(minValue=-36.0,
                                                                                        maxValue=0.0,
                                                                                        stepValue=1.0)]))

Scenario['BALAYAGE_ANGLE_INIT'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED_RPM'],
                                                         value=2000.0))

endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].printConfiguration(mode=-1)

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/MSAP_v1.0_A_THICKER_GEN_OC_FERRITES.FLU')

Scenario['BALAYAGE_ANGLE_INIT'].deleteAllResults()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/MSAP_v1.0_A_THICKER_GEN_OC_FERRITES.FLU')

selectCurrentStep(activeScenario=Scenario['BALAYAGE_ANGLE_INIT'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INIT=-33.0',
                                  'SPEED_RPM=2000.0',
                                  'TIME=0.006'])

Scenario['BALAYAGE_ANGLE_INIT'].deleteAllResults()

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=5.65)
endMacroTransaction()

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].pilots['POS_INIT']=MultiValues(parameter=VariationParameter['POS_INIT'],
                                                               intervals=[IntervalStepValue(minValue=-20.0,
                                                                                            maxValue=0.0,
                                                                                            stepValue=1.0)])
Scenario['BALAYAGE_ANGLE_INIT'].pilots['SPEED_RPM']=MonoValue(parameter=VariationParameter['SPEED_RPM'],
                                                              value=1000.0)
endMacroTransaction()

#! Sat Jul 04 17:09:08 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/MSAP_v1.0_A_THICKER_GEN_OC_FERRITES.FLU')

result = Scenario['600RPM_28_25A'].clone(name='850RPM_28_25A_OMEGAbase')

startMacroTransaction()
Scenario['850RPM_28_25A_OMEGABASE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                               intervals=[IntervalStepNumber(minValue=0.0,
                                                                                             maxValue=0.014068,
                                                                                             stepNumber=51)])
Scenario['850RPM_28_25A_OMEGABASE'].pilots['POS_INIT']=MonoValue(parameter=VariationParameter['POS_INIT'],
                                                                 value=-4.0)
Scenario['850RPM_28_25A_OMEGABASE'].name='853RPM_28_25A_OMEGABASE'
endMacroTransaction()

startMacroTransaction()
Scenario['853RPM_28_25A_OMEGABASE'].pilots['SPEED_RPM']=MonoValue(parameter=VariationParameter['SPEED_RPM'],
                                                                  value=853.0)
endMacroTransaction()

Scenario['853RPM_28_25A_OMEGABASE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/MSAP_v1.0_A_THICKER_GEN_OC_FERRITES.FLU')

saveProject()

#! Sat Jul 04 18:03:18 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/MSAP_v1.0_A_THICKER_GEN_OC_FERRITES.FLU')

selectCurrentStep(activeScenario=Scenario['600RPM_5_65A'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INIT=-4.0',
                                  'SPEED_RPM=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['600RPM_5_65A'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INIT=-4.0',
                                  'SPEED_RPM=600.0',
                                  'TIME=8.0E-4'])

Scenario['600RPM_28_25A'].delete()
Scenario['600RPM_5_65A'].delete()
DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['853RPM_28_25A_OMEGABASE'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                value=0.0)
Scenario['853RPM_28_25A_OMEGABASE'].name='853RPM_OMEGABASE_OC'
endMacroTransaction()

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=0.0)
endMacroTransaction()

Scenario['TENSION_INDUITE_600RPM'].delete()
startMacroTransaction()
Scenario['853RPM_OMEGABASE_OC'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=0.0)
Scenario['853RPM_OMEGABASE_OC'].name='853RPM_OMEGABASE_OC : tension induite et flux aimants'
endMacroTransaction()

startMacroTransaction()
Scenario['853RPM_OMEGABASE_OC'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=0.0)
endMacroTransaction()

Scenario['853RPM_OMEGABASE_OC'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/MSAP_v1.0_A_THICKER_GEN_OC_FERRITES.FLU')

lastInstance = GroupRegionFace(name='Mag',
                regionface=[RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_7']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_ferrites\induction_aimants_0A_853RPM.png',width=1000,height=1000)
saveProject()

saveProject()

