#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_THICKER_GEN_CC.FLU\persistent\Jython_log\Project_PyFlux_Log_9.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Thu Jun 04 09:20:53 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

VariationParameter['SPEED_RPM'].referenceValue=50.0


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['COURANT_BOBINES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.4)]),
                 formula=['I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COURANT_BOBINES'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.36,
                                                                                     stepNumber=151)])
endMacroTransaction()

Scenario['COURANT_BOBINES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.12,
                                                                                 limitMax=0.36)]),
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

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COURANT_BOBINES'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.25,
                                                                                     stepNumber=151)])
endMacroTransaction()

VariationParameter['SPEED_RPM'].referenceValue=72.0


Scenario['COURANT_BOBINES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.083333333333333,
                                                                                 limitMax=0.25)]),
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

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['SPEED_RPM'].referenceValue=55.0


VariationParameter['SPEED_RPM'].referenceValue=50.0


startMacroTransaction()
Scenario['COURANT_BOBINES'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.36,
                                                                                     stepNumber=151)])
endMacroTransaction()

Scenario['COURANT_BOBINES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.12,
                                                                                 limitMax=0.36)]),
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

#! Wed Jun 10 09:25:45 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

CoilConductor['PH1'].resistanceFormula='0.425'


CoilConductor['PH2'].resistanceFormula='0.425'


CoilConductor['PH3'].resistanceFormula='0.425'


saveProject()

Scenario['COURANT_BOBINES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_CC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.12,
                                                                                 limitMax=0.36)]),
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

