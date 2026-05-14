#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_MOT.FLU\persistent\Jython_log\Project_PyFlux_Log_8.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Wed May 13 18:33:46 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_MOT.FLU')

Scenario['COUPLE_FCT_COURANT'].continueToSolve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_MOT.FLU',
                                               option='IterateOnNonConvergentSteps')

saveProject()

Scenario['COUPLE_FCT_COURANT'].continueToSolve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_MOT.FLU',
                                               option='IterateOnNonConvergentSteps')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=102.5,
                                                                                 limitMax=150.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.005)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve3d['EVOLUTIVECURVE3D_1'].visible=0

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

