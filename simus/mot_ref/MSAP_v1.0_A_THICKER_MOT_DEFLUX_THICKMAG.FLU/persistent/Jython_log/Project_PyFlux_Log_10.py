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

#! Thu Jun 18 11:56:34 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

VariationParameter['POS_INI'].referenceValue=-1.75


VariationParameter['SPEED'].referenceValue=1196.0


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['COURANT_MAX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_10'],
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
                     group=[Groupspatial['S_MAGNET_1'],
                            Groupspatial['S_MAGNET_10'],
                            Groupspatial['S_MAGNET_2'],
                            Groupspatial['S_MAGNET_3'],
                            Groupspatial['S_MAGNET_4'],
                            Groupspatial['S_MAGNET_5'],
                            Groupspatial['S_MAGNET_6'],
                            Groupspatial['S_MAGNET_7'],
                            Groupspatial['S_MAGNET_8'],
                            Groupspatial['S_MAGNET_9'],
                            Groupspatial['GROUPSPATIAL_1']])

selectCurrentStep(activeScenario=Scenario['COURANT_MAX'],
                  parameterValue=['TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['COURANT_MAX'],
                  parameterValue=['TIME=0.002'])

selectCurrentStep(activeScenario=Scenario['COURANT_MAX'],
                  parameterValue=['TIME=4.0E-4'])

selectCurrentStep(activeScenario=Scenario['COURANT_MAX'],
                  parameterValue=['TIME=0.0012'])

selectCurrentStep(activeScenario=Scenario['COURANT_MAX'],
                  parameterValue=['TIME=0.0024'])

selectCurrentStep(activeScenario=Scenario['COURANT_MAX'],
                  parameterValue=['TIME=0.008'])

selectCurrentStep(activeScenario=Scenario['COURANT_MAX'],
                  parameterValue=['TIME=0.0076'])

Animation(name='ANIMATION_1',
          scenario='COURANT_MAX',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.02,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesLimitActive=0,
          isolinesLimitActive=0,
          arrowDensity=0,
          arrowsLimitActive=0,
          fps=2.0,
          stepFrequency=1,
          visible=0,
          infosDisplayTime=3,
          infosScrolling=0,
          interpolation=0,
          infosDisplay=0)

Animation['ANIMATION_1'].buildMovie()

Animation['ANIMATION_1'].display()

Animation['ANIMATION_1'].visible=0

Scenario['AAA'].delete()
Scenario['PERIODE','PERIODE_1','PERIODE_2','AAA_1'].delete()
Scenario['PERIODE_3','PERIODE_5'].delete()
selectCurrentStep(activeScenario=Scenario['COURANT_MAX'],
                  parameterValue=['TIME=0.0152'])

VariationParameter['SPEED'].referenceValue=2000.0


saveProject()

saveProject()

VariationParameter['POS_INI'].referenceValue=-1.5


DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COURANT_MAX'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                   intervals=[IntervalStepNumber(minValue=0.0,
                                                                                 maxValue=0.006,
                                                                                 stepNumber=51)])
endMacroTransaction()

Scenario['COURANT_MAX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

displayIsovalues()

lastInstance = GroupRegionFace(name='MAGNETS',
                regionface=[RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_5']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAGNETS']])

selectCurrentStep(activeScenario=Scenario['COURANT_MAX'],
                  parameterValue=['TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['COURANT_MAX'],
                  parameterValue=['TIME=7.2E-4'])

selectCurrentStep(activeScenario=Scenario['COURANT_MAX'],
                  parameterValue=['TIME=0.00324'])

selectCurrentStep(activeScenario=Scenario['COURANT_MAX'],
                  parameterValue=['TIME=0.00264'])

Animation(name='ANIMATION_1',
          scenario='COURANT_MAX',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.006,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesLimitActive=0,
          isolinesLimitActive=0,
          arrowDensity=0,
          arrowsLimitActive=0,
          fps=2.0,
          stepFrequency=1,
          visible=0,
          infosDisplayTime=3,
          infosScrolling=0,
          interpolation=0,
          infosDisplay=0)

Animation['ANIMATION_1'].buildMovie()

Animation['ANIMATION_1'].display()

Animation['ANIMATION_1'].visible=0

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=-3.0


Scenario(name='Balayage_angle_init')

startMacroTransaction()

Scenario['Balayage_angle_init'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                                         maxValue=0.006,
                                                                                         stepNumber=2)]))

Scenario['Balayage_angle_init'].addPilot(pilot=MultiValues(parameter=VariationParameter['POS_INI'],
                                                           intervals=[IntervalStepValue(minValue=-36.0,
                                                                                        maxValue=36.0,
                                                                                        stepValue=12.0)]))

endMacroTransaction()

Scenario['Balayage_angle_init'].printConfiguration(mode=-1)

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                              intervals=[IntervalStepValue(minValue=-36.0,
                                                                                           maxValue=36.0,
                                                                                           stepValue=3.0)])
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=36.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-36.0,
                                                                                 limitMax=36.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=-19.2


Scenario['COURANT_MAX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=16.2


Scenario['COURANT_MAX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.00276)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=-16.2


Scenario['COURANT_MAX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=-13.2


Scenario['COURANT_MAX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COURANT_MAX'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                   intervals=[IntervalStepNumber(minValue=0.0,
                                                                                 maxValue=0.006,
                                                                                 stepNumber=26)])
endMacroTransaction()

Scenario['COURANT_MAX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.0036)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=19.2


Scenario['COURANT_MAX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.00552)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=20.2


Scenario['COURANT_MAX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

VariationParameter['POS_INI'].referenceValue=-20.2


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['COURANT_MAX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

lastInstance = GroupRegionFace(name='Groupspatial_1',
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
                     group=[Groupspatial['GROUPSPATIAL_1']])

selectCurrentStep(activeScenario=Scenario['COURANT_MAX'],
                  parameterValue=['TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['COURANT_MAX'],
                  parameterValue=['TIME=0.00168'])

Animation(name='ANIMATION_1',
          scenario='COURANT_MAX',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.006,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesLimitActive=0,
          isolinesLimitActive=0,
          arrowDensity=0,
          arrowsLimitActive=0,
          fps=2.0,
          stepFrequency=1,
          visible=0,
          infosDisplayTime=3,
          infosScrolling=0,
          interpolation=0,
          infosDisplay=0)

Animation['ANIMATION_1'].buildMovie()

Animation['ANIMATION_1'].display()

Animation['ANIMATION_1'].visible=0

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

VariationParameter['SPEED'].referenceValue=1000.0


displayIsovalues()

displayArrows()

displayArrows()

lastInstance = ArrowSpatialGroup(name='ARROWS_1',
                  forceVisibility='yes',
                  group=[Groupspatial['GROUPSPATIAL_1']],
                  formula='B')

displayIsovalues()

displayIsovalues()

Animation(name='ANIMATION_2',
          scenario='COURANT_MAX',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.006,
          width=800,
          height=600,
          isovaluesLimitActive=0,
          isolinesLimitActive=0,
          arrows='ARROWS_1',
          arrowDensity=0,
          arrowsLimitActive=0,
          fps=2.0,
          stepFrequency=1,
          visible=0,
          infosDisplayTime=3,
          infosScrolling=0,
          interpolation=0,
          infosDisplay=0)

Animation['ANIMATION_2'].buildMovie()

Animation['ANIMATION_2'].display()

Animation(name='ANIMATION_3',
          scenario='COURANT_MAX',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.006,
          width=800,
          height=600,
          isovaluesLimitActive=0,
          isolinesLimitActive=0,
          arrows='ARROWS_1',
          arrowDensity=7,
          arrowsLimitActive=0,
          fps=2.0,
          stepFrequency=1,
          visible=0,
          infosDisplayTime=3,
          infosScrolling=0,
          interpolation=0,
          infosDisplay=0)

Animation['ANIMATION_3'].buildPictures()

Animation['ANIMATION_3'].visible=0

Animation['ANIMATION_2'].visible=0

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['CURRENT'].referenceValue=5.65


Scenario(name='TEST_DEFLUX')

startMacroTransaction()

Scenario['TEST_DEFLUX'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                   intervals=[IntervalStepNumber(minValue=0.0,
                                                                                 maxValue=0.012,
                                                                                 stepNumber=25)]))

endMacroTransaction()

Scenario['TEST_DEFLUX'].printConfiguration(mode=-1)

Scenario['TEST_DEFLUX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=10.4


Scenario['TEST_DEFLUX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=11.5


Scenario['TEST_DEFLUX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

VariationParameter['POS_INI'].referenceValue=9.5


Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

VariationParameter['CURRENT'].referenceValue=11.3


Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=11.5


Scenario['TEST_DEFLUX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

VariationParameter['POS_INI'].referenceValue=11.2


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['TorqueElecMag(ROTOR)'])

displayIsovalues()

displayIsovalues()

lastInstance = GroupRegionFace(name='Magnets',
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

Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.012,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesLimitActive=0,
          isolinesLimitActive=0,
          arrows='1_ARROWS_DOMAIN',
          arrowDensity=6,
          arrowsLimitActive=0,
          fps=2.0,
          stepFrequency=1,
          visible=0,
          infosDisplayTime=3,
          infosScrolling=0,
          interpolation=0,
          infosDisplay=0)

Animation['ANIMATION_1'].buildPictures()

Animation['ANIMATION_1'].delete()
Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.012,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesLimitActive=0,
          isolinesLimitActive=0,
          arrowDensity=0,
          arrowsLimitActive=0,
          fps=2.0,
          stepFrequency=1,
          visible=0,
          infosDisplayTime=3,
          infosScrolling=0,
          interpolation=0,
          infosDisplay=0)

Animation['ANIMATION_1'].buildPictures()

Animation['ANIMATION_1'].buildMovie()

Animation['ANIMATION_1'].buildMovie()

Animation['ANIMATION_1'].visible=0

VariationParameter['CURRENT'].referenceValue=16.95


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

VariationParameter['POS_INI'].referenceValue=11.5


DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=10.5


Scenario['TEST_DEFLUX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.012)]),
                 formula=['TorqueElecMag(ROTOR)'])

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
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
                     group=[Groupspatial['GROUPSPATIAL_1']])

Animation(name='ANIMATION_1',
          scenario='TEST_DEFLUX',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.012,
          width=800,
          height=600,
          isovalues='ISOVAL_1',
          isovaluesLimitActive=0,
          isolinesLimitActive=0,
          arrowDensity=0,
          arrowsLimitActive=0,
          fps=2.0,
          stepFrequency=1,
          visible=0,
          infosDisplayTime=3,
          infosScrolling=0,
          interpolation=0,
          infosDisplay=0)

Animation['ANIMATION_1'].buildMovie()

saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['CURRENT'].referenceValue=22.6


Scenario['TEST_DEFLUX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['TEST_DEFLUX'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

saveProject()

saveProject()

