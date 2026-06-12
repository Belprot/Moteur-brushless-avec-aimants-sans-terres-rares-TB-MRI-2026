#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['OPTIM_2'].removePilot(parameter=VariationParameter['MAGNET_ANGLE'])
Scenario['OPTIM_2'].pilots['ANGPOS_ROTOR']=MultiValues(parameter=VariationParameter['ANGPOS_ROTOR'],
                                                       intervals=[IntervalStepNumber(minValue=-3.5,
                                                                                     maxValue=2.5,
                                                                                     stepNumber=51)])
endMacroTransaction()

Scenario['OPTIM_2'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-3.5,
                                                                                 limitMax=2.5)]),
                 formula=['FluxCoil(COIL_PH_A)'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-3.5,
                                                                                 limitMax=2.5)]),
                 formula=['TorqueElecMag(ROTOR)'])

VariationParameter['CURRENT'].referenceValue=5.65


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['OPTIM_2'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['OPTIM_2'],
                  parameterValue=['ANGPOS_ROTOR=1.78'])

displayIsovalues()

VariationParameter['CURRENT'].referenceValue=0.0


DeleteAllResults(deletePostprocessingResults='yes')

closeProject()

exit()
