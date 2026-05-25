#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

Scenario(name='ONDULATION_COUPLE_IREF_32_5DEG')

startMacroTransaction()

Scenario['ONDULATION_COUPLE_IREF_32_5DEG'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                                      intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                    maxValue=0.02,
                                                                                                    stepNumber=201)]))

endMacroTransaction()

Scenario['ONDULATION_COUPLE_IREF_32_5DEG'].printConfiguration(mode=-1)

VariationParameter['CURRENT'].referenceValue=5.65


Scenario['ONDULATION_COUPLE_IREF_32_5DEG'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

closeProject()

exit()
