#! Flux2D 25.0
#! Wed May 13 12:22:01 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE'],
                  parameterValue=['TIME=0.0'])

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

meshLines()

meshFaces()

saveProject()

#! Wed May 13 14:14:51 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

startMacroTransaction()
Scenario['TENSION_INDUITE'].addPilot(pilot=MultiValues(parameter=VariationParameter['SPEED_RPM'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=4000.0,
                                                                                     stepNumber=401)]))
endMacroTransaction()

Scenario['TENSION_INDUITE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['TENSION_INDUITE'].pilots['SPEED_RPM']=MultiValues(parameter=VariationParameter['SPEED_RPM'],
                                                            intervals=[IntervalStepValue(minValue=0.0,
                                                                                         maxValue=4000.0,
                                                                                         stepValue=25.0)])
endMacroTransaction()

Scenario['TENSION_INDUITE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['TENSION_INDUITE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.03,
                                                                                     stepNumber=15)])
Scenario['TENSION_INDUITE'].pilots['SPEED_RPM']=MultiValues(parameter=VariationParameter['SPEED_RPM'],
                                                            intervals=[IntervalStepValue(minValue=0.0,
                                                                                         maxValue=1000.0,
                                                                                         stepValue=25.0)])
endMacroTransaction()

Scenario['TENSION_INDUITE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['SPEED_RPM'],
                                                                             currentValue=200.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.017142857142857)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['TENSION_INDUITE'].pilots['SPEED_RPM']=MultiValues(parameter=VariationParameter['SPEED_RPM'],
                                                            intervals=[IntervalStepValue(minValue=0.0,
                                                                                         maxValue=1000.0,
                                                                                         stepValue=50.0)])
endMacroTransaction()

startMacroTransaction()
Scenario['TENSION_INDUITE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.03,
                                                                                     stepNumber=46)])
endMacroTransaction()

Scenario['TENSION_INDUITE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

saveProject()

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['SPEED_RPM'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.03)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

Curve3d['EVOLUTIVECURVE3D_1'].visible=0

EvolutiveCurve3D(name='EvolutiveCurve3D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['SPEED_RPM'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

saveProject()

saveProject()

#! Wed May 13 20:01:46 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['TENSION_INDUITE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.03,
                                                                                     stepNumber=101)])
Scenario['TENSION_INDUITE'].pilots['SPEED_RPM']=MultiValues(parameter=VariationParameter['SPEED_RPM'],
                                                            intervals=[IntervalStepValue(minValue=0.0,
                                                                                         maxValue=1000.0,
                                                                                         stepValue=100.0)])
endMacroTransaction()

Scenario['TENSION_INDUITE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

saveProject()

#! Wed May 13 20:34:22 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

Scenario['TENSION_INDUITE'].continueToSolve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU',
                                            option='IterateOnNonConvergentSteps')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['SPEED_RPM'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.03)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

Curve3d['EVOLUTIVECURVE3D_1'].visible=0

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['TENSION_INDUITE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.03,
                                                                                     stepNumber=151)])
endMacroTransaction()

Scenario['TENSION_INDUITE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

saveProject()

#! Thu May 14 07:48:32 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['SPEED_RPM'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.03)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

Curve3d['EVOLUTIVECURVE3D_1'].visible=0

EvolutiveCurve3D(name='EvolutiveCurve3D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['SPEED_RPM'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=1000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['TENSION_INDUITE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.18,
                                                                                     stepNumber=301)])
endMacroTransaction()

Scenario['TENSION_INDUITE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

saveProject()

