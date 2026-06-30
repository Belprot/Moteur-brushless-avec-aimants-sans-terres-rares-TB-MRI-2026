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

#! Tue May 26 23:43:08 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

Scenario['ONDULATION_COUPLE_IREF_32_5DEG'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                          intervals=[IntervalStepNumber(minValue=0.0,
                                                                                        maxValue=0.02,
                                                                                        stepNumber=51)])
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                          intervals=[IntervalStepNumber(minValue=0.0,
                                                                                        maxValue=0.02,
                                                                                        stepNumber=101)])
endMacroTransaction()

Scenario(name='COURANT_MAX')

startMacroTransaction()

Scenario['COURANT_MAX'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                   intervals=[IntervalStepNumber(minValue=0.0,
                                                                                 maxValue=0.02,
                                                                                 stepNumber=51)]))

endMacroTransaction()

Scenario['COURANT_MAX'].printConfiguration(mode=-1)

VariationParameter['CURRENT'].referenceValue=28.25


Scenario['COURANT_MAX'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

displayIsovalues()

saveProject()

lastInstance = GroupRegionFace(name='MAGNETS',
                regionface=[RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAGNETS']])

saveProject()

#! Wed May 27 09:01:33 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

selectCurrentStep(activeScenario=Scenario['COURANT_MAX'],
                  parameterValue=['TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\induction_aimants.png',width=1000,height=1000)
saveProject()

displayIsovalues()

result = PointPropagated[90].computePointDistance(point=[Point[5]])

saveProject()

#! Fri May 29 09:22:05 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

cleanInvalidPaths()

saveProject()

#! Sun May 31 15:15:02 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

saveProject()

#! Tue Jun 02 09:18:00 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

result = PointCoordinates[15].computePointDistance(point=[Point[14]])

Material['N35H_MAGNET'].displayMagneticProperty(minimumBoundH=0.0,
                        maximumBoundH=10000.0)

Material['COGENT_M400_50A_50HZ'].displayMagneticProperty(minimumBoundH=0.0,
                        maximumBoundH=10000.0)

saveProject()

#! Wed Jun 03 21:24:24 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

CoilConductor['PH1'].resistanceFormula='0.408'


CoilConductor['PH2'].resistanceFormula='0.408'


CoilConductor['PH3'].resistanceFormula='0.408'


Curve2d['PROPMAG_COGENT_M400_50A_50HZ_1'].visible=0

Curve2d['PROPMAG_N35H_MAGNET_1'].visible=0

saveProject()

#! Wed Jun 10 09:25:55 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

CoilConductor['PH1'].resistanceFormula='0.425'


CoilConductor['PH2'].resistanceFormula='0.425'


CoilConductor['PH3'].resistanceFormula='0.425'


saveProject()

#! Thu Jun 11 11:51:32 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

#! Thu Jun 18 13:26:27 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

Scenario['AAA','AAA_1','PERIODE_1','PERIODE_2','PERIODE_3','PERIODE_5'].delete()
saveProject()

#! Thu Jun 18 14:20:34 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

VariationParameter['CURRENT'].referenceValue=5.65


Scenario(name='ANGLE_INIT_ROTOR')

startMacroTransaction()

Scenario['ANGLE_INIT_ROTOR'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                        intervals=[IntervalStepNumber(minValue=0.0,
                                                                                      maxValue=0.001,
                                                                                      stepNumber=2)]))

Scenario['ANGLE_INIT_ROTOR'].addPilot(pilot=MultiValues(parameter=VariationParameter['POS_INI'],
                                                        intervals=[IntervalStepValue(minValue=-36.0,
                                                                                     maxValue=36.0,
                                                                                     stepValue=1.0)]))

endMacroTransaction()

Scenario['ANGLE_INIT_ROTOR'].printConfiguration(mode=-1)

Scenario['ANGLE_INIT_ROTOR'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-36.0,
                                                                                 limitMax=36.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.001)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['ANGLE_INIT_ROTOR'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                        intervals=[IntervalStepNumber(minValue=0.0,
                                                                                      maxValue=0.02,
                                                                                      stepNumber=5)])
Scenario['ANGLE_INIT_ROTOR'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                           intervals=[IntervalStepValue(minValue=-4.0,
                                                                                        maxValue=-2.0,
                                                                                        stepValue=0.5)])
endMacroTransaction()

Scenario['ANGLE_INIT_ROTOR'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['ANGLE_INIT_ROTOR'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                        intervals=[IntervalStepNumber(minValue=0.0,
                                                                                      maxValue=2.0E-4,
                                                                                      stepNumber=5)])
Scenario['ANGLE_INIT_ROTOR'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                           intervals=[IntervalStepValue(minValue=-5.0,
                                                                                        maxValue=-2.0,
                                                                                        stepValue=0.5)])
endMacroTransaction()

Scenario['ANGLE_INIT_ROTOR'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-5.0,
                                                                                 limitMax=-2.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=2.0E-4)]),
                 formula=['TorqueElecMag(ROTOR)'])

Scenario['ANGLE_INIT_ROTOR'].deleteAllResults()

startMacroTransaction()
Scenario['ANGLE_INIT_ROTOR'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                           intervals=[IntervalStepValue(minValue=-4.5,
                                                                                        maxValue=-3.5,
                                                                                        stepValue=0.25)])
endMacroTransaction()

Scenario['ANGLE_INIT_ROTOR'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-4.5,
                                                                                 limitMax=-3.5),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=2.0E-4)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['ANGLE_INIT_ROTOR'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                        intervals=[IntervalStepNumber(minValue=0.0,
                                                                                      maxValue=2.0E-4,
                                                                                      stepNumber=10)])
endMacroTransaction()

Scenario['ANGLE_INIT_ROTOR'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-4.5,
                                                                                 limitMax=-3.5),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=2.0E-4)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['ANGLE_INIT_ROTOR'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                        intervals=[IntervalStepNumber(minValue=0.0,
                                                                                      maxValue=0.001,
                                                                                      stepNumber=10)])
endMacroTransaction()

Scenario['ANGLE_INIT_ROTOR'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-4.5,
                                                                                 limitMax=-3.5),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.001)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['ANGLE_INIT_ROTOR'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                        intervals=[IntervalStepNumber(minValue=0.0,
                                                                                      maxValue=1.0E-4,
                                                                                      stepNumber=2)])
Scenario['ANGLE_INIT_ROTOR'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                           intervals=[IntervalStepValue(minValue=-10.0,
                                                                                        maxValue=20.0,
                                                                                        stepValue=1.0)])
endMacroTransaction()

VariationParameter['CURRENT'].referenceValue=11.3


Scenario['ANGLE_INIT_ROTOR'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-10.0,
                                                                                 limitMax=20.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=1.0E-4)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['CURRENT'].referenceValue=16.95


Scenario['ANGLE_INIT_ROTOR'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-10.0,
                                                                                 limitMax=20.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=1.0E-4)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['CURRENT'].referenceValue=22.6


saveProject()

Scenario['ANGLE_INIT_ROTOR'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-10.0,
                                                                                 limitMax=20.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=1.0E-4)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['CURRENT'].referenceValue=28.25


saveProject()

Scenario['ANGLE_INIT_ROTOR'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-10.0,
                                                                                 limitMax=20.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=1.0E-4)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

