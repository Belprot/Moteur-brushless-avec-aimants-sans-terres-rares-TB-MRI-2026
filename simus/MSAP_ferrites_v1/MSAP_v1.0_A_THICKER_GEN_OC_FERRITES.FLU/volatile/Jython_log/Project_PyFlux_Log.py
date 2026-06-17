#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_THICKER_GEN_OC.FLU\persistent\Jython_log\Project_PyFlux_Log_8.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Thu Jun 11 13:42:16 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_OC.FLU')

VariationParameter['CURRENT'].referenceValue=5.65


Scenario(name='Scenario_1')

startMacroTransaction()

Scenario['Scenario_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                maxValue=0.01,
                                                                                stepNumber=2)]))

Scenario['Scenario_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['POS_INIT'],
                                                  intervals=[IntervalStepNumber(minValue=-3.0,
                                                                                maxValue=3.0,
                                                                                stepNumber=30)]))

endMacroTransaction()

Scenario['Scenario_1'].printConfiguration(mode=-1)

Scenario['SCENARIO_1'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_OC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

#! Mon Jun 15 14:18:28 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_OC.FLU')

saveProjectAs('../MSAP_ferrites_v1/MSAP_v1.0_A_THICKER_GEN_OC_FERRITES.FLU')

startMacroTransaction()
Material['N35H_MAGNET'].propertyBH=PropertyBhMagnetOneDirection(br='0.44',
                                                                mur='1.3571')

Material['N35H_MAGNET'].name='FB9NF : Ferrites TDK'

endMacroTransaction()

Material['FB9NF'].usedByWithName()
Scenario['TENSION_INDUITE_600RPM'].solve(projectName='../MSAP_ferrites_v1/MSAP_v1.0_A_THICKER_GEN_OC_FERRITES.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)',
                          'I(PH1)',
                          'U(PH2)',
                          'I(PH2)',
                          'U(PH3)',
                          'I(PH3)'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)',
                          'I(PH1)',
                          'U(PH2)',
                          'I(PH2)',
                          'U(PH3)',
                          'I(PH3)',
                          'TorqueElecMag(ROTOR)'])

displayIsovalues()

displayIsolines()

displayIsovalues()

displayArrows()

displayArrows()

displayIsolines()

saveProject()

EvolutiveCurve2D(name='EvolutiveCurve2D_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

result = SpectrumAnalysis(curve=Curve2d['EVOLUTIVECURVE2D_3'],
                 component='U(PH1)',
                 cycle=FullCycle(),
                 numberHarmonics=50,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

FaceAutomatic[2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,92,93,94].setInvisible()

saveProject()

