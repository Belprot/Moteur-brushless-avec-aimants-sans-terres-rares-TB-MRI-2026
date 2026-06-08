#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['COUPLE_DE_DETENTE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-3.0,
                                                                                 limitMax=3.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

closeProject()

exit()
