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

