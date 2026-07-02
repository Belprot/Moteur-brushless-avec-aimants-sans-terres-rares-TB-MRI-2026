#! Flux2D 25.0
#! Wed Jul 01 08:38:34 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_A.FLU')

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_A.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['ROTOR_DIA'].expression='62'


ParameterGeom['MAGNET_THICK'].expression='4.5'


saveProject()

meshDomain()

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                             intervals=[IntervalListValues(minValue=2.825,
                                                                                           maxValue=28.25,
                                                                                           values=[2.825, 5.65, 11.3, 16.95, 22.6, 28.25])])
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_A.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                        value=-5.0))
endMacroTransaction()

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                        value=600.0))
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_A.FLU')

saveProject()

saveProject()

#! Wed Jul 01 09:18:48 CEST 2026 loadProject('C:/Users/meven.ricchier/Desktop/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_A.FLU')

meshDomain()

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                             intervals=[IntervalListValues(minValue=0.0,
                                                                                           maxValue=28.25,
                                                                                           values=[0.0, 2.825, 5.65, 11.3, 16.95, 22.6, 28.25])])
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/meven.ricchier/Desktop/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_A.FLU')

saveProject()

#! Wed Jul 01 10:41:17 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_A.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-5.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-5.0',
                                  'SPEED=600.0',
                                  'TIME=0.02'])

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-5.0',
                                  'SPEED=600.0',
                                  'TIME=0.0176'])

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-5.0',
                                  'SPEED=600.0',
                                  'TIME=8.0E-4'])

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-5.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-5.0',
                                  'SPEED=600.0',
                                  'TIME=2.0E-4'])

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-5.0',
                                  'SPEED=600.0',
                                  'TIME=0.0198'])

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-5.0',
                                  'SPEED=600.0',
                                  'TIME=0.0196'])

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-5.0',
                                  'SPEED=600.0',
                                  'TIME=0.0192'])

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-5.0',
                                  'SPEED=600.0',
                                  'TIME=0.0178'])

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-5.0',
                                  'SPEED=600.0',
                                  'TIME=0.0172'])

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-5.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

saveProject()

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-5.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-5.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_thickmag\induction_aimants_0A_600rpm_thickmag.png',width=1000,height=1000)
selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-5.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_thickmag\induction_aimants_28_25A_600rpm_thickmag.png',width=1000,height=1000)
saveProject()

