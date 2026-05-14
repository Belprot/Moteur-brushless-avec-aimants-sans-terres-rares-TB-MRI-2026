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

deleteMesh()

ParameterGeom['TOOTH_THICK'].expression='7.5'


ParameterGeom['TOOTH_THICK'].expression='8'


ParameterGeom['TOOTH_THICK'].expression='7'


ParameterGeom['TOOTH_THICK'].expression='7.5'


ParameterGeom['TOOTH_THICK'].expression='8'


ParameterGeom['TOOTH_TIP_LEN'].expression='3'


ParameterGeom['TOOTH_TIP_LEN'].expression='3.2'


saveProjectAs('MSAP_v1.0_A_THICKER_MOT.FLU')

meshLines()

meshFaces()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='MSAP_v1.0_A_THICKER_MOT.FLU')

saveProject()

saveProject()

saveProject()

#! Wed May 13 20:34:24 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

Scenario['COUPLE_FCT_COURANT'].continueToSolve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU',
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

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                          intervals=[IntervalStepNumber(minValue=0.0,
                                                                                        maxValue=0.01,
                                                                                        stepNumber=51)])
Scenario['COUPLE_FCT_COURANT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                             intervals=[IntervalStepValue(minValue=0.0,
                                                                                          maxValue=100.0,
                                                                                          stepValue=2.5)])
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

saveProject()

#! Thu May 14 07:48:28 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=100.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

#! Thu May 14 19:21:52 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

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

