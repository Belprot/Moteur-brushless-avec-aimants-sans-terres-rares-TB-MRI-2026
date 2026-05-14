#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_mot.FLU')

Scenario['PERIODE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_mot.FLU')

ParameterGeom['MANGNET_ANGLE'].name='MAGNET_ANGLE'


ParameterGeom['MANGNET_THICK'].name='MAGNET_THICK'


saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['PERIODE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                               intervals=[IntervalStepNumber(minValue=0.0,
                                                                             maxValue=0.02,
                                                                             stepNumber=51)])
endMacroTransaction()

Scenario['PERIODE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_mot.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['PERIODE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                               intervals=[IntervalStepNumber(minValue=0.0,
                                                                             maxValue=0.02,
                                                                             stepNumber=101)])
endMacroTransaction()

Scenario['PERIODE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_mot.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

Scenario['PERIODE'].deleteAllResults()

Scenario(name='PERIODE_3')

startMacroTransaction()

Scenario['PERIODE_3'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                               maxValue=0.01,
                                                                               stepNumber=26)]))

Scenario['PERIODE_3'].addPilot(pilot=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                 intervals=[IntervalStepValue(minValue=30.0,
                                                                              maxValue=34.0,
                                                                              stepValue=0.5)]))

endMacroTransaction()

Scenario['PERIODE_3'].printConfiguration(mode=-1)

Scenario['PERIODE_3'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_mot.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['MAGNET_ANGLE'],
                                                                                 limitMin=30.0,
                                                                                 limitMax=34.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

Scenario['PERIODE'].deleteAllResults()

Scenario(name='PERIODE_4')

startMacroTransaction()

Scenario['PERIODE_4'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                               maxValue=0.01,
                                                                               stepNumber=20)]))

Scenario['PERIODE_4'].addPilot(pilot=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                 intervals=[IntervalStepValue(minValue=31.5,
                                                                              maxValue=32.5,
                                                                              stepValue=0.1)]))

endMacroTransaction()

Scenario['PERIODE_4'].printConfiguration(mode=-1)

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['PERIODE_4'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_mot.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['MAGNET_ANGLE'],
                                                                                 limitMin=31.5,
                                                                                 limitMax=32.5),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve3d['EVOLUTIVECURVE3D_1'].visible=0

EvolutiveCurve3D(name='EvolutiveCurve3D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['MAGNET_ANGLE'],
                                                                                 limitMin=31.5,
                                                                                 limitMax=32.5),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

closeProject()

exit()
