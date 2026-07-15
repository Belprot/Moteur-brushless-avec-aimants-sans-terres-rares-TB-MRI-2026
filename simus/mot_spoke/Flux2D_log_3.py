#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

Scenario(name='TENSION_INDUITE_MOUVEMENT')

startMacroTransaction()

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                                               maxValue=0.03,
                                                                                               stepNumber=151)]))

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                               value=0.0))

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                               value=0.0))

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                               value=600.0))

endMacroTransaction()

Scenario['TENSION_INDUITE_MOUVEMENT'].printConfiguration(mode=-1)

Curve2d['COUPLE_DETENTE_POS'].visible=0

Curve2d['COUPLE_DETENTE_TEMPS'].visible=0

Scenario['TENSION_INDUITE_MOUVEMENT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

saveProject()

loadMacro(fileName='C:/Program Files/Altair/2025/flux/Extensions/Macros/Macros_FluxMotor/CreateFluxMotorInnerMagnet.PFM')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

saveProject()

closeProject()

exit()
