#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

result = checkGeometry()

meshDomain()

result = checkGeometry()

result = checkPhysic()

checkProject()

deleteMesh()

startMacroTransaction()
ParameterGeom['MAGNET_ANGLE'].expression='32.5'

ParameterGeom['MAGNET_ANGLE'].name='MAGNET_ANGLE : Thicker 32.5 mm'

endMacroTransaction()

meshDomain()

startMacroTransaction()
Scenario['PERIODE_4'].pilots['MAGNET_ANGLE']=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                         intervals=[IntervalStepValue(minValue=32.0,
                                                                                      maxValue=33.0,
                                                                                      stepValue=0.1)])
Scenario['PERIODE_4'].name='ONDULATION_COUPLE'
endMacroTransaction()

Scenario['ONDULATION_COUPLE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

VariationParameter['CURRENT'].name='CURRENT : Courant de ref 5.65 A'


DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['ONDULATION_COUPLE'].pilots['MAGNET_ANGLE']=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                                 intervals=[IntervalStepValue(minValue=32.0,
                                                                                              maxValue=33.0,
                                                                                              stepValue=0.25)])
endMacroTransaction()

startMacroTransaction()
Scenario['ONDULATION_COUPLE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                         intervals=[IntervalStepNumber(minValue=0.0,
                                                                                       maxValue=0.01,
                                                                                       stepNumber=51)])
endMacroTransaction()

Scenario['ONDULATION_COUPLE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['ONDULATION_COUPLE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['ONDULATION_COUPLE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                         intervals=[IntervalStepNumber(minValue=0.0,
                                                                                       maxValue=0.01,
                                                                                       stepNumber=101)])
endMacroTransaction()

Scenario['ONDULATION_COUPLE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['MAGNET_ANGLE'],
                                                                                 limitMin=32.0,
                                                                                 limitMax=33.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

