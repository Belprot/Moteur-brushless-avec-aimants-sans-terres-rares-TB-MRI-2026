#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_ref_ferrites\mot_ref_ferrites_thickmag_9mm_v1.FLU\persistent\Jython_log\Project_PyFlux_Log_14.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Mon Jul 06 18:02:49 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

displayIsovalues()

displayArrows()

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_4',
                     formula='Comp(1,B)',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

displayArrows()

lastInstance = ArrowSpatialGroup(name='ARROWS_5',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='B')

lastInstance = IsovalueSpatialGroup(name='ISOVAL_5',
                     formula='Comp(2,B)',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

saveProject()

saveProject()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_8']])

lastInstance = GroupRegionFace(name='GROUPSPATIAL_2',
                regionface=[RegionFace['MAGNET_8']])

startMacroTransaction()
PropIsovalues['ISOVAL_5'].formula='Comp(1,VLCS(MAGNET_1,B))'

PropIsovalues['ISOVAL_5'].group=[Groupspatial['S_MAGNET_1']]

endMacroTransaction()

PropIsovalues['ISOVAL_5'].formula='Comp(2,VLCS(MAGNET_1,B))'


saveProject()

#! Mon Jul 06 22:42:27 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

displayArrows()

result = PropIsovalues['1_ISOVAL_DOMAIN'].type()
result = PropIsovalues['2_ISOVAL_NO_VACUUM'].type()
IsovalueSpatialGroup['1_ISOVAL_DOMAIN'].displayIsovalue()

IsovalueSpatialGroup['ISOVAL_4'].displayIsovalue()

saveProject()

#! Tue Jul 07 10:33:49 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

IsovalueSpatialGroup['ISOVAL_5'].displayIsovalue()

displayArrows()

ArrowSpatialGroup['ARROWS_5'].displayArrow()

lastInstance = IsovalueSpatialGroup(name='MAG4',
                     formula='Comp(2,VLCS(MAGNET_4,B))',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['S_MAGNET_4']])

selectCurrentStep(activeScenario=Scenario['600RPM_0A_OMEGABASE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=-4.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

startMacroTransaction()
PropIsovalues['MAG4'].formula='Comp(2,VLCS(MAGNET_2,B))'

PropIsovalues['MAG4'].group=[Groupspatial['S_MAGNET_2']]

PropIsovalues['MAG4'].name='MAG2'

endMacroTransaction()

PropIsovalues['MAG2'].group=[Groupspatial['MAG']]


lastInstance = IsovalueSpatialGroup(name='ISOVAL_6',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

displayArrows()

displayIsovalues()

displayArrows()

lastInstance = ArrowSpatialGroup(name='ARROWS_6',
                  forceVisibility='yes',
                  group=[Groupspatial['S_MAGNET_1']],
                  formula='Comp(2,VLCS(MAGNET_1,B))')

displayArrows()

displayIsolines()

displayArrows()

ArrowSpatialGroup['1_ARROWS_DOMAIN','2_ARROWS_NO_VACUUM','3_ARROWS_VACUUM','4_ARROWS_NO_INFINITE','ARROWS_1','ARROWS_2'].delete()
IsovalueSpatialGroup['1_ISOVAL_DOMAIN','2_ISOVAL_NO_VACUUM','3_ISOVAL_VACUUM','4_ISOVAL_NO_INFINITE','ISOVAL_1','ISOVAL_2'].delete()
ArrowSpatialGroup['ARROWS_5'].displayArrow()

lastInstance = ArrowSpatialGroup(name='ARROWS_1',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='BrMagnet')

displayIsolines()

lastInstance = ArrowSpatialGroup(name='ARROWS_2',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='Br')

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

ArrowSpatialGroup['1_ARROWS_DOMAIN','2_ARROWS_NO_VACUUM','3_ARROWS_VACUUM','4_ARROWS_NO_INFINITE','ARROWS_1','ARROWS_2','ARROWS_3','ARROWS_4','ARROWS_5'].delete()
lastInstance = ArrowSpatialGroup(name='ARROWS_1',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='BrMagnet')

saveProject()

saveProjectAs('mot_ref_ferrites_thickmag_9mm_nonlinear_v1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

Material['FB6N_MAGNET'].propertyBH=PropertyBhMagnetNonlinearBrHcBHcJ(br='0.44',
                                                                     hcb='258600',
                                                                     hcj='262600',
                                                                     transversalMur='1.05')


Scenario['DEFLUX_2000RPM_28_25A'].solve(projectName='mot_ref_ferrites_thickmag_9mm_nonlinear_v1.FLU')

Scenario['DEFLUX_2000RPM_28_25A'].deleteAllResults()

startMacroTransaction()
Scenario['DEFLUX_2000RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                             intervals=[IntervalStepNumber(minValue=0.0,
                                                                                           maxValue=0.006,
                                                                                           stepNumber=11)])
endMacroTransaction()

Scenario['DEFLUX_2000RPM_28_25A'].solve(projectName='mot_ref_ferrites_thickmag_9mm_nonlinear_v1.FLU')

displayArrows()

lastInstance = GroupRegionFace(name='MAG',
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

lastInstance = IsovalueSpatialGroup(name='isoval',
                     formula='BrMagnet',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

displayIsovalues()

displayArrows()

displayIsovalues()

displayIsovalues()

displayArrows()

lastInstance = ArrowSpatialGroup(name='ARROWS_1',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='BrMagnet')

lastInstance = ArrowSpatialGroup(name='ARROWS_2',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='Br')

result = EvaluateDemagnetizationPostpro(residualFluxDensity=ResidualFluxDensity(selectedInterval=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                                                                      currentValue=28.25),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                                                                      currentValue=-19.5),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                                                                      currentValue=2000.0),
                                                                                                                    SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                                                                          limitMin=0.0,
                                                                                                                                          limitMax=0.006)]),
                                                                       residualFluxDensitySpatialParameterName='Brmin_1',
                                                                       faceRegions=[RegionFace['MAGNET_1'],
                                                                                    RegionFace['MAGNET_10'],
                                                                                    RegionFace['MAGNET_9'],
                                                                                    RegionFace['MAGNET_2'],
                                                                                    RegionFace['MAGNET_3'],
                                                                                    RegionFace['MAGNET_4'],
                                                                                    RegionFace['MAGNET_5'],
                                                                                    RegionFace['MAGNET_6'],
                                                                                    RegionFace['MAGNET_7'],
                                                                                    RegionFace['MAGNET_8']]),
                               ratio=Ratio(thresholdDemagnetization=0.66,
                                           resultName='Demagnetization_1'))

displayArrows()

displayArrows()

lastInstance = ArrowSpatialGroup(name='ARROWS_3',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='BrMagnet')

displayBrMagnetIsovaluesOnMagnet()

displayBrMagnetArrowsOnMagnet()

displayArrowsOnMagnet()

displayBrMagnetArrowsOnMagnet()

deleteGraphics()

displayArrows()

displayArrows()

displayArrows()

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

saveProject()

result = EvaluateDemagnetizationPostpro(residualFluxDensity=ResidualFluxDensity(selectedInterval=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                                                                      currentValue=28.25),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                                                                      currentValue=-19.5),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                                                                      currentValue=2000.0),
                                                                                                                    SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                                                                          limitMin=0.0,
                                                                                                                                          limitMax=0.006)]),
                                                                       residualFluxDensitySpatialParameterName='Brmin_2',
                                                                       faceRegions=[RegionFace['MAGNET_10'],
                                                                                    RegionFace['MAGNET_9'],
                                                                                    RegionFace['MAGNET_1'],
                                                                                    RegionFace['MAGNET_2'],
                                                                                    RegionFace['MAGNET_3'],
                                                                                    RegionFace['MAGNET_4'],
                                                                                    RegionFace['MAGNET_5'],
                                                                                    RegionFace['MAGNET_6'],
                                                                                    RegionFace['MAGNET_7'],
                                                                                    RegionFace['MAGNET_8']]),
                               ratio=Ratio(thresholdDemagnetization=90.0,
                                           resultName='Demagnetization_2'))

displayArrows()

displayIsovalues()

lastInstance = ArrowSpatialGroup(name='ARROWS_4',
                  forceVisibility='yes',
                  group=[Groupspatial['MAG']],
                  formula='BrMagnet')

displayBrMagnetArrowsOnMagnet()

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0048'])

DeleteAllResults(deletePostprocessingResults='yes')

Material['FB6N_MAGNET'].propertyBH=PropertyBhMagnetNonlinearBrHcBHcJ(br='0.44',
                                                                     hcb='258600',
                                                                     hcj='262600',
                                                                     transversalMur='1.05',
                                                                     demagnetization=TRUE())


Scenario['DEFLUX_2000RPM_28_25A'].solve(projectName='mot_ref_ferrites_thickmag_9mm_nonlinear_v1.FLU')

displayBrMagnetArrowsOnMagnet()

result = EvaluateDemagnetizationPostpro(residualFluxDensity=ResidualFluxDensity(selectedInterval=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                                                                      currentValue=28.25),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                                                                      currentValue=-19.5),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                                                                      currentValue=2000.0),
                                                                                                                    SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                                                                          limitMin=0.0,
                                                                                                                                          limitMax=0.0036)]),
                                                                       residualFluxDensitySpatialParameterName='Brmin_3',
                                                                       faceRegions=[RegionFace['MAGNET_9'],
                                                                                    RegionFace['MAGNET_1'],
                                                                                    RegionFace['MAGNET_10'],
                                                                                    RegionFace['MAGNET_2'],
                                                                                    RegionFace['MAGNET_3'],
                                                                                    RegionFace['MAGNET_4'],
                                                                                    RegionFace['MAGNET_5'],
                                                                                    RegionFace['MAGNET_6'],
                                                                                    RegionFace['MAGNET_7'],
                                                                                    RegionFace['MAGNET_8']]),
                               ratio=Ratio(thresholdDemagnetization=66.0,
                                           resultName='Demagnetization_1'))

displayIsovalues()

displayArrows()

displayArrows()

lastInstance = GroupRegionFace(name='MAG',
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
                     formula='BrMagnet',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

saveProject()

saveProject()

Scenario['DEFLUX_2000RPM_28_25A'].continueToSolve(projectName='mot_ref_ferrites_thickmag_9mm_nonlinear_v1.FLU',
                                                  option='IterateOnNonConvergentSteps')

saveProject()

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0048'])

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.006'])

startMacroTransaction()
Scenario['100RPM_0A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                               maxValue=0.12,
                                                                               stepNumber=3)])
Scenario['100RPM_0A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                  value=0.0)
endMacroTransaction()

startMacroTransaction()
Scenario['100RPM_0A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                  value=0.0)
endMacroTransaction()

Scenario['100RPM_0A'].solve(projectName='mot_ref_ferrites_thickmag_9mm_nonlinear_v1.FLU')

result = EvaluateDemagnetizationPostpro(residualFluxDensity=ResidualFluxDensity(selectedInterval=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                                                                      currentValue=0.0),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                                                                      currentValue=-4.0),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                                                                      currentValue=100.0),
                                                                                                                    SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                                                                          limitMin=0.0,
                                                                                                                                          limitMax=0.12)]),
                                                                       residualFluxDensitySpatialParameterName='Brmin_4',
                                                                       faceRegions=[RegionFace['MAGNET_10'],
                                                                                    RegionFace['MAGNET_1'],
                                                                                    RegionFace['MAGNET_2'],
                                                                                    RegionFace['MAGNET_3'],
                                                                                    RegionFace['MAGNET_4'],
                                                                                    RegionFace['MAGNET_5'],
                                                                                    RegionFace['MAGNET_6'],
                                                                                    RegionFace['MAGNET_7'],
                                                                                    RegionFace['MAGNET_8'],
                                                                                    RegionFace['MAGNET_9']]),
                               ratio=Ratio(thresholdDemagnetization=90.0,
                                           resultName='Demagnetization_2'))

result = EvaluateDemagnetizationPostpro(residualFluxDensity=ResidualFluxDensity(selectedInterval=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                                                                      currentValue=0.0),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                                                                      currentValue=-4.0),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                                                                      currentValue=100.0),
                                                                                                                    SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                                                                          limitMin=0.0,
                                                                                                                                          limitMax=0.12)]),
                                                                       residualFluxDensitySpatialParameterName='Brmin_5',
                                                                       faceRegions=[RegionFace['MAGNET_9'],
                                                                                    RegionFace['MAGNET_1'],
                                                                                    RegionFace['MAGNET_10'],
                                                                                    RegionFace['MAGNET_2'],
                                                                                    RegionFace['MAGNET_3'],
                                                                                    RegionFace['MAGNET_4'],
                                                                                    RegionFace['MAGNET_5'],
                                                                                    RegionFace['MAGNET_6'],
                                                                                    RegionFace['MAGNET_7'],
                                                                                    RegionFace['MAGNET_8']]),
                               ratio=Ratio(thresholdDemagnetization=66.0,
                                           resultName='Demagnetization_3'))

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0042'])

saveProject()

