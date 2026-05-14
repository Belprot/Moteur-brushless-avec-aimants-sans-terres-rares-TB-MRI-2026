#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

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

closeProject()

exit()
