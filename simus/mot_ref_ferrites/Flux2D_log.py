#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

Scenario(name='Couple_IREF_600RPM')

startMacroTransaction()

Scenario['Couple_IREF_600RPM'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                          intervals=[IntervalStepNumber(minValue=0.0,
                                                                                        maxValue=0.02,
                                                                                        stepNumber=101)]))

Scenario['Couple_IREF_600RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                        value=5.65))

Scenario['Couple_IREF_600RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                        value=-3.0))

Scenario['Couple_IREF_600RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                        value=600.0))

endMacroTransaction()

Scenario['Couple_IREF_600RPM'].printConfiguration(mode=-1)

Scenario['COUPLE_IREF_600RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_thickmag_9mm_v1.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-3.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

closeProject()

exit()
