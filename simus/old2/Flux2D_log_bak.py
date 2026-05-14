#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_mot.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProjectAs('../MSAP_v1/MSAP_v1.0_A_MOT.FLU')

MeshPoint['AIR'].value='2.5'


MeshPoint['AIR_ENCOCHE'].value='0.8'


MeshPoint['MAGNET'].value='0.7'


MeshPoint['ROTOR_IRON'].delete()
Scenario['PERIODE_5'].solve(projectName='../MSAP_v1/MSAP_v1.0_A_MOT.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['MAGNET_ANGLE'],
                                                                             currentValue=32.2),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['MAGNET_ANGLE'],
                                                                                 limitMin=31.8,
                                                                                 limitMax=32.2),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

closeProject()

exit()
