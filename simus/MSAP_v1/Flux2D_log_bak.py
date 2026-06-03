#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['SPEED_RPM'].referenceValue=200.0


DeleteAllResults(deletePostprocessingResults='yes')

CoilConductor['PH1'].resistanceFormula='0.408'


CoilConductor['PH2'].resistanceFormula='0.408'


CoilConductor['PH3'].resistanceFormula='0.408'


Scenario['COURANT_BOBINES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.2)]),
                 formula=['I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['SPEED_RPM'].referenceValue=50.0


saveProject()

Scenario['COURANT_BOBINES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.2)]),
                 formula=['I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COURANT_BOBINES'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.5,
                                                                                     stepNumber=31)])
endMacroTransaction()

Scenario['COURANT_BOBINES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.5)]),
                 formula=['I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

VariationParameter['SPEED_RPM'].referenceValue=45.0


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['COURANT_BOBINES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.5)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.5)]),
                 formula=['I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

saveProject()

exit()
