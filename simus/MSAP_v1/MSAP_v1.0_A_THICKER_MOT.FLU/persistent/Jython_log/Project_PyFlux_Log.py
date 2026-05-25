#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_THICKER_MOT.FLU\persistent\Jython_log\Project_PyFlux_Log_9.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Sun May 24 16:13:11 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

Scenario(name='ONDULATION_COUPLE_IREF_32_5DEG')

startMacroTransaction()

Scenario['ONDULATION_COUPLE_IREF_32_5DEG'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                                      intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                    maxValue=0.02,
                                                                                                    stepNumber=201)]))

endMacroTransaction()

Scenario['ONDULATION_COUPLE_IREF_32_5DEG'].printConfiguration(mode=-1)

VariationParameter['CURRENT'].referenceValue=5.65


Scenario['ONDULATION_COUPLE_IREF_32_5DEG'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

#! Mon May 25 00:56:24 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

result = LineArcPivotCoord[20].computeLengthLines()

result = LineArcPivotCoord[29].computeLengthLines()

result = Line[29,2,4].computeLengthLines()

result = PointCoordinates[7].computePointDistance(point=[Point[15]])

result = Line[28,3,6].computeLengthLines()

result = LineArcPivotCoord[28].computeLengthLines()

result = LineArcPivotCoord[3].computeLengthLines()

result = LineArcAngle[6].computeLengthLines()

result = Line[14,6].computeLengthLines()

