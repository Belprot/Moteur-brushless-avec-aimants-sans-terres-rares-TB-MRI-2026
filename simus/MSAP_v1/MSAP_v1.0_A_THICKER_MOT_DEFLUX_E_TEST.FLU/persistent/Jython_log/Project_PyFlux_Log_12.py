#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU\persistent\Jython_log\Project_PyFlux_Log_11.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Fri Jun 19 12:59:59 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX_2000RPM',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.006,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesLimitActive=0,
          isolinesLimitActive=0,
          arrowDensity=0,
          arrowsLimitActive=0,
          fps=2.0,
          stepFrequency=1,
          visible=0,
          infosDisplayTime=3,
          infosScrolling=0,
          interpolation=0,
          infosDisplay=0)

Animation['ANIMATION_1'].buildMovie()

Animation(name='ANIMATION_2',
          scenario='TEST_DEFLUX_2000RPM',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.006,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesMin=0.0,
          isovaluesMax=0.3,
          isovaluesLimitActive=1,
          isolinesLimitActive=0,
          arrowDensity=0,
          arrowsLimitActive=0,
          fps=2.0,
          stepFrequency=1,
          visible=0,
          infosDisplayTime=3,
          infosScrolling=0,
          interpolation=0,
          infosDisplay=0)

Animation['ANIMATION_2'].buildPictures()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['TIME=1.2E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['TIME=4.8E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['TIME=0.00108'])

saveProject()

#! Fri Jun 19 13:49:10 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

displayIsovalues()

displayArrows()

saveProject()

#! Sun Jun 21 17:56:56 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

result = Scenario['TEST_DEFLUX_1000RPM'].clone(name='TEST_DEFLUX')

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                         value=28.25))
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                         value=-20.0))
Scenario['TEST_DEFLUX_2000RPM'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                                         maxValue=0.006,
                                                                                         stepNumber=101)])
Scenario['TEST_DEFLUX_2000RPM'].name='TEST_DEFLUX_2000RPM_28_25A'
endMacroTransaction()

result = Scenario['TEST_DEFLUX_2000RPM_28_25A'].clone(name='TEST_DEFLUX_2000RPM_22_6A')

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_22_6A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                  value=22.6)
endMacroTransaction()

result = Scenario['TEST_DEFLUX_2000RPM_22_6A'].clone(name='TEST_DEFLUX_2000RPM_16_95A')

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_16_95A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                   value=16.95)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_16_95A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                   value=-19.4)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_22_6A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                  value=-19.8)
endMacroTransaction()

saveProject()

openSessionMultiPhysicsWithNewScenario(scenarioName='sdad',
                                       projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

Scenario['SDAD'].closeSessionMultiPhysics()

saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['SDAD'].delete()
Scenario['BALAYAGE_ANGLE_INIT','COUPLE_FCT_COURANT','COURANT_MAX','ONDULATION_COUPLE','ONDULATION_COUPLE_IREF_32_5DEG','PERIODE_ET_DEMI','TEST_DEFLUX','TEST_DEFLUX_1000RPM','TEST_DEFLUX_1500RPM'].delete()
startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_16_95A'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                                value=2000.0))
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_22_6A'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                               value=2000.0))
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_28_25A'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                                value=2000.0))
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_16_95A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=0.012,
                                                                                                stepNumber=101)])
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_22_6A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                                               maxValue=0.012,
                                                                                               stepNumber=101)])
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=0.012,
                                                                                                stepNumber=101)])
endMacroTransaction()

saveProject()

#! Sun Jun 21 18:26:13 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

Scenario['TEST_DEFLUX_2000RPM_16_95A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_16_95A'],
                  parameterValue=['CURRENT=16.95',
                                  'POS_INI=-19.4',
                                  'SPEED=2000.0',
                                  'TIME=0.012'])

displayIsovalues()

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_16_95A'],
                  parameterValue=['CURRENT=16.95',
                                  'POS_INI=-19.4',
                                  'SPEED=2000.0',
                                  'TIME=1.2E-4'])

displayIsovalues()

displayIsovalues()

displayIsovalues()

saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX_E_TEST.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Material['N35H_MAGNET'].propertyBH=PropertyBhMagnetNonlinearBrHcBHcJ(br='1.17',
                                                                     hcb='860000',
                                                                     hcj='955000',
                                                                     transversalMur='1',
                                                                     demagnetization=TRUE())


result = Scenario['TEST_DEFLUX_2000RPM_28_25A'].clone(name='TEST_DEFLUX_2000RPM_28_25A_FAST')

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_28_25A_FAST'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                     maxValue=0.012,
                                                                                                     stepNumber=11)])
endMacroTransaction()

Scenario['TEST_DEFLUX_2000RPM_28_25A_FAST'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_E_TEST.FLU')

result = EvaluateDemagnetizationPostpro(residualFluxDensity=ResidualFluxDensity(selectedInterval=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                                                                      currentValue=28.25),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                                                                      currentValue=-20.0),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                                                                      currentValue=2000.0),
                                                                                                                    SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                                                                          limitMin=0.0,
                                                                                                                                          limitMax=0.012)]),
                                                                       residualFluxDensitySpatialParameterName='Brmin_1',
                                                                       faceRegions=[RegionFace['MAGNET_1'],
                                                                                    RegionFace['MAGNET_2']]),
                               ratio=Ratio(thresholdDemagnetization=90.0,
                                           resultName='Demagnetization_1'))

saveProject()

