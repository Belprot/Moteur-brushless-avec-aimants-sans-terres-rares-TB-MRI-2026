#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_OC.FLU')

saveProjectAs('MSAP_v1.0_A_THICKER_GEN_CC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Resistor[ALL].resistance='0.0001'


Scenario[ALL].delete()
Scenario(name='COURANT_BOBINES')

startMacroTransaction()

Scenario['COURANT_BOBINES'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.02,
                                                                                     stepNumber=101)]))

endMacroTransaction()

Scenario['COURANT_BOBINES'].printConfiguration(mode=-1)

Scenario['COURANT_BOBINES'].solve(projectName='MSAP_v1.0_A_THICKER_GEN_CC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COURANT_BOBINES'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.03,
                                                                                     stepNumber=151)])
endMacroTransaction()

Scenario['COURANT_BOBINES'].solve(projectName='MSAP_v1.0_A_THICKER_GEN_CC.FLU')

saveProject()

evaluateSensors()

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

result = SpectrumAnalysis(curve=Curve2d['EVOLUTIVECURVE2D_1'],
                 component='I(PH1)',
                 cycle=FullCycle(),
                 numberHarmonics=50,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

saveProject()

closeProject()

exit()
