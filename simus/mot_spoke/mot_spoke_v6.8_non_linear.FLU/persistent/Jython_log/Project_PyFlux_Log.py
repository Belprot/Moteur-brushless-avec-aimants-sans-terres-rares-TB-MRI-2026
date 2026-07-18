#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.8_non_linear.FLU\persistent\Jython_log\Project_PyFlux_Log_28.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Fri Jul 17 08:21:48 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8_non_linear.FLU')

Scenario['TRIANGLE_FLUX'].delete()
lastInstance = GroupRegionFace(name='Groupspatial_2',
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
                     group=[Groupspatial['GROUPSPATIAL_2']])

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_16_95A'],
                  parameterValue=['CURRENT=16.95',
                                  'POS_INI=-40.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

result = EvaluateDemagnetizationPostpro(residualFluxDensity=ResidualFluxDensity(selectedInterval=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                                                                      currentValue=16.95),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                                                                      currentValue=-40.0),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                                                                      currentValue=2000.0),
                                                                                                                    SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                                                                          limitMin=0.0,
                                                                                                                                          limitMax=0.006)]),
                                                                       residualFluxDensitySpatialParameterName='Brmin_8',
                                                                       faceRegions=[RegionFace['MAGNET_1'],
                                                                                    RegionFace['MAGNET_10'],
                                                                                    RegionFace['MAGNET_2'],
                                                                                    RegionFace['MAGNET_3'],
                                                                                    RegionFace['MAGNET_4'],
                                                                                    RegionFace['MAGNET_5'],
                                                                                    RegionFace['MAGNET_6'],
                                                                                    RegionFace['MAGNET_7'],
                                                                                    RegionFace['MAGNET_8'],
                                                                                    RegionFace['MAGNET_9']]),
                               ratio=Ratio(thresholdDemagnetization=0.34,
                                           resultName='Demagnetization_6'))

lastInstance = IsovalueSpatialGroup(name='ISOVAL_5',
                     formula='BRMIN_8',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_2']])

displayArrows()

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_16_95A'],
                  parameterValue=['CURRENT=16.95',
                                  'POS_INI=-40.0',
                                  'SPEED=2000.0',
                                  'TIME=0.006'])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_6',
                     formula='H',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_2']])

displayArrows()

displayIsolines()

displayIsolines()

displayIsovalues()

IsovalueSpatialGroup[ALL].delete()
IsolineSpatialGroup[ALL].delete()
ArrowSpatialGroup[ALL].delete()
CurveVariation2D[ALL].delete()
DemagnetizationRatio[ALL].delete()
result = EvaluateDemagnetizationPostpro(residualFluxDensity=ResidualFluxDensity(selectedInterval=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                                                                      currentValue=16.95),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                                                                      currentValue=-40.0),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                                                                      currentValue=2000.0),
                                                                                                                    SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                                                                          limitMin=0.0,
                                                                                                                                          limitMax=0.006)]),
                                                                       residualFluxDensitySpatialParameterName='Brmin_9',
                                                                       faceRegions=[RegionFace['MAGNET_1'],
                                                                                    RegionFace['MAGNET_10'],
                                                                                    RegionFace['MAGNET_2'],
                                                                                    RegionFace['MAGNET_3'],
                                                                                    RegionFace['MAGNET_4'],
                                                                                    RegionFace['MAGNET_5'],
                                                                                    RegionFace['MAGNET_6'],
                                                                                    RegionFace['MAGNET_7'],
                                                                                    RegionFace['MAGNET_8'],
                                                                                    RegionFace['MAGNET_9']]),
                               ratio=Ratio(thresholdDemagnetization=90.0,
                                           resultName='Demagnetization_90prct'))

lastInstance = GroupRegionFace(name='Groupspatial_3',
                regionface=[RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_1']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='BRMIN_9',
                     forceVisibility='yes',
                     smoothValues='no',
                     group=[Groupspatial['GROUPSPATIAL_3']])

displayArrows()

displayArrows()

displayArrows()

displayArrows()

displayArrows()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='no',
                     group=[Groupspatial['GROUPSPATIAL_3']])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-37.7',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

result = EvaluateDemagnetizationPostpro(residualFluxDensity=ResidualFluxDensity(selectedInterval=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                                                                      currentValue=11.3),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                                                                      currentValue=-37.7),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                                                                      currentValue=2000.0),
                                                                                                                    SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                                                                          limitMin=0.0,
                                                                                                                                          limitMax=0.006)]),
                                                                       residualFluxDensitySpatialParameterName='Brmin_10',
                                                                       faceRegions=[RegionFace['MAGNET_1'],
                                                                                    RegionFace['MAGNET_10'],
                                                                                    RegionFace['MAGNET_2'],
                                                                                    RegionFace['MAGNET_3'],
                                                                                    RegionFace['MAGNET_4'],
                                                                                    RegionFace['MAGNET_5'],
                                                                                    RegionFace['MAGNET_6'],
                                                                                    RegionFace['MAGNET_7'],
                                                                                    RegionFace['MAGNET_8'],
                                                                                    RegionFace['MAGNET_9']]),
                               ratio=Ratio(thresholdDemagnetization=90.0,
                                           resultName='Demagnetization_1'))

lastInstance = IsovalueSpatialGroup(name='ISOVAL_3',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='no',
                     group=[Groupspatial['GROUPSPATIAL_3']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_4',
                     formula='BRMIN_7',
                     forceVisibility='yes',
                     smoothValues='no',
                     group=[Groupspatial['GROUPSPATIAL_1']])

saveProject()

