#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_ref_ferrites\mot_ref_ferrites_thickmag_9mm_nonlinear_v1.FLU\persistent\Jython_log\Project_PyFlux_Log_15.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Wed Jul 08 15:47:31 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_nonlinear_v1.FLU')

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=6.0E-4'])

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.006'])

saveProject()

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0054'])

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=6.0E-4'])

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0012'])

result = Scenario['DEFLUX_2000RPM_28_25A'].clone(name='TEST_DEMAG')

startMacroTransaction()
Scenario['TEST_DEMAG'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                maxValue=0.006,
                                                                                stepNumber=51)])
endMacroTransaction()

Scenario['TEST_DEMAG'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_nonlinear_v1.FLU')

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['TEST_DEMAG'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['TEST_DEMAG'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.006'])

displayArrows()

displayArrows()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_ferrites_thickmag\demag_macro.png',width=1500,height=800)
result = EvaluateDemagnetizationPostpro(residualFluxDensity=ResidualFluxDensity(selectedInterval=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                                                                      currentValue=28.25),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                                                                      currentValue=-19.5),
                                                                                                                    SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                                                                      currentValue=2000.0),
                                                                                                                    SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                                                                          limitMin=0.0,
                                                                                                                                          limitMax=0.006)]),
                                                                       residualFluxDensitySpatialParameterName='Brmin_6',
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
                               ratio=Ratio(thresholdDemagnetization=66.0,
                                           resultName='Demagnetization_4'))

displayIsovalues()

displayBrMagnetIsovaluesOnMagnet()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref_ferrites_thickmag\demag_macro.png',width=1500,height=700)
saveProject()

saveProject()

