#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_GEN_OC.FLU\persistent\Jython_log\Project_PyFlux_Log_7.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Thu May 14 11:22:18 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

Scenario['TENSION_INDUITE'].continueToSolve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU',
                                            option='IterateOnNonConvergentSteps')

saveProject()

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['SPEED_RPM'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.006,
                                                                                 limitMax=0.18)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

saveProject()

saveProject()

#! Thu May 21 11:03:40 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProjectAs('MSAP_v1.0_A_THICKER_GEN_OC.FLU')

deleteMesh()

ParameterGeom['TOOTH_THICK'].expression='8'


ParameterGeom['TOOTH_TIP_LEN'].expression='3.2'


VariationParameter['TURNS_NBR'].referenceValue=56.0


startMacroTransaction()
RegionFace['PH_A_M'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='4*TURNS_NBR',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH1']))

RegionFace['PH_A_P'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='4*TURNS_NBR',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH1']))

RegionFace['PH_B_M'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='4*TURNS_NBR',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH2']))

RegionFace['PH_B_P'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='4*TURNS_NBR',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH2']))

RegionFace['PH_C_M'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='4*TURNS_NBR',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH3']))

RegionFace['PH_C_P'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='4*TURNS_NBR',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH3']))

endMacroTransaction()

saveProject()

VariationParameter['TURNS_NBR'].name='TURNS_NBR_COIL'


saveProject()

ParameterGeom['MAGNET_ANGLE'].expression='32.5'


ParameterGeom['MAGNET_ANGLE'].name='MAGNET_ANGLE : Thicker 32.5 mm'


saveProject()

startMacroTransaction()
Scenario['TENSION_INDUITE'].removePilot(parameter=VariationParameter['SPEED_RPM'])
Scenario['TENSION_INDUITE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.18,
                                                                                     stepNumber=101)])
endMacroTransaction()

startMacroTransaction()
Scenario['TENSION_INDUITE'].name='TENSION_INDUITE_600RPM'
endMacroTransaction()

saveProject()

meshDomain()

Scenario['TENSION_INDUITE_600RPM'].solve(projectName='MSAP_v1.0_A_THICKER_GEN_OC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TENSION_INDUITE_600RPM'].solve(projectName='MSAP_v1.0_A_THICKER_GEN_OC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.18)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['TENSION_INDUITE_600RPM'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                              intervals=[IntervalStepNumber(minValue=0.0,
                                                                                            maxValue=0.03,
                                                                                            stepNumber=101)])
endMacroTransaction()

Scenario['TENSION_INDUITE_600RPM'].solve(projectName='MSAP_v1.0_A_THICKER_GEN_OC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['TENSION_INDUITE_600RPM'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                              intervals=[IntervalStepNumber(minValue=0.0,
                                                                                            maxValue=0.03,
                                                                                            stepNumber=151)])
endMacroTransaction()

Scenario['TENSION_INDUITE_600RPM'].solve(projectName='MSAP_v1.0_A_THICKER_GEN_OC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

result = SpectrumAnalysis(curve=Curve2d['EVOLUTIVECURVE2D_1'],
                 component='U(RESISTOR_1)',
                 cycle=FullCycle(),
                 numberHarmonics=50,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

saveProject()

#! Thu May 28 17:38:53 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_OC.FLU')

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_600RPM'],
                  parameterValue=['TIME=0.03'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['TENSION_INDUITE_600RPM'].parametricDistribution='yes'
endMacroTransaction()

Scenario['TENSION_INDUITE_600RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_OC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TENSION_INDUITE_600RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_OC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['TENSION_INDUITE_600RPM'].parametricDistribution='no'
endMacroTransaction()

Scenario['TENSION_INDUITE_600RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_OC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['TENSION_INDUITE_600RPM'].parametricDistribution='yes'
endMacroTransaction()

#! Mon Jun 01 21:48:30 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_OC.FLU')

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

