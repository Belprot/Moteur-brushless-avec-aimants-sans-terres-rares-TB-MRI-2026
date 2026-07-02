#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v2\aaa_mot.FLU\persistent\Jython_log\Project_PyFlux_Log_6.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Tue May 12 14:04:11 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_mot.FLU')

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

#! Tue May 12 15:40:54 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_mot.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario(name='Scenario_1')

startMacroTransaction()

Scenario['Scenario_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                maxValue=0.01,
                                                                                stepNumber=50)]))

Scenario['Scenario_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                  intervals=[IntervalStepValue(minValue=31.8,
                                                                               maxValue=32.2,
                                                                               stepValue=0.1)]))

endMacroTransaction()

Scenario['Scenario_1'].printConfiguration(mode=-1)

startMacroTransaction()
Scenario['SCENARIO_1'].name='PERIODE_5'
endMacroTransaction()

Scenario['PERIODE_5'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_mot.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['MAGNET_ANGLE'],
                                                                                 limitMin=31.8,
                                                                                 limitMax=32.2),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

#! Tue May 12 17:45:53 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_mot.FLU')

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

