#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

VariationParameter['SPEED_RPM'].referenceValue=600.0


saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['COURANT_BOBINES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.5)]),
                 formula=['I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COURANT_BOBINES'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.1,
                                                                                     stepNumber=31)])
endMacroTransaction()

Scenario['COURANT_BOBINES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.1)]),
                 formula=['I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COURANT_BOBINES'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.02,
                                                                                     stepNumber=51)])
endMacroTransaction()

Scenario['COURANT_BOBINES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

saveProjectAs('MSAP_v1.0_A_THICKER_GEN_CC_B.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['SPEED_RPM'].referenceValue=144.0


startMacroTransaction()
Scenario['COURANT_BOBINES'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.01,
                                                                                     stepNumber=61)])
endMacroTransaction()

Scenario['COURANT_BOBINES'].solve(projectName='MSAP_v1.0_A_THICKER_GEN_CC_B.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COURANT_BOBINES'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.1,
                                                                                     stepNumber=101)])
endMacroTransaction()

Scenario['COURANT_BOBINES'].solve(projectName='MSAP_v1.0_A_THICKER_GEN_CC_B.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.1)]),
                 formula=['I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['SPEED_RPM'].referenceValue=100.0


Scenario['COURANT_BOBINES'].solve(projectName='MSAP_v1.0_A_THICKER_GEN_CC_B.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COURANT_BOBINES'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.18,
                                                                                     stepNumber=151)])
endMacroTransaction()

Scenario['COURANT_BOBINES'].solve(projectName='MSAP_v1.0_A_THICKER_GEN_CC_B.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.18)]),
                 formula=['I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

saveProject()

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.06,
                                                                                 limitMax=0.18)]),
                 formula=['I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

result = SpectrumAnalysis(curve=Curve2d['EVOLUTIVECURVE2D_2'],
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
