#! Flux2D 25.0
#! Wed May 13 12:47:59 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_MOT.FLU')

Scenario(name='COUPLE_FCT_COURANT')

startMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                          intervals=[IntervalStepNumber(minValue=0.0,
                                                                                        maxValue=0.05,
                                                                                        stepNumber=26)]))

Scenario['COUPLE_FCT_COURANT'].addPilot(pilot=MultiValues(parameter=VariationParameter['CURRENT'],
                                                          intervals=[IntervalStepValue(minValue=0.0,
                                                                                       maxValue=50.0,
                                                                                       stepValue=2.5)]))

endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].printConfiguration(mode=-1)

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                          intervals=[IntervalStepNumber(minValue=0.0,
                                                                                        maxValue=0.025,
                                                                                        stepNumber=15)])
endMacroTransaction()

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                             intervals=[IntervalStepValue(minValue=0.0,
                                                                                          maxValue=50.0,
                                                                                          stepValue=5.0)])
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                          intervals=[IntervalStepNumber(minValue=0.0,
                                                                                        maxValue=0.005,
                                                                                        stepNumber=2)])
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=50.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.005)]),
                 formula=['TorqueElecMag(ROTOR)'])

EvolutiveCurve3D(name='EvolutiveCurve3D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=50.0),
                                                           SetParameterYVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.005)]),
                 formula=['TorqueElecMag(ROTOR)'])

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=5.0',
                                  'TIME=0.005'])

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['TOOTH_THICK'].expression='7.5'


ParameterGeom['TOOTH_THICK'].expression='7.0'


startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                             intervals=[IntervalStepValue(minValue=0.0,
                                                                                          maxValue=100.0,
                                                                                          stepValue=2.5)])
endMacroTransaction()

meshLines()

meshFaces()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                          intervals=[IntervalStepNumber(minValue=0.0,
                                                                                        maxValue=0.005,
                                                                                        stepNumber=51)])
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_MOT.FLU')

saveProject()

saveProject()

displayIsolines()

displayIsolines()

displayIsovalues()

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=100.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.005)]),
                 formula=['TorqueElecMag(ROTOR)'])

displayIsovalues()

displayIsolines()

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=100.0',
                                  'TIME=0.0'])

Animation(name='ANIMATION_1',
          scenario='COUPLE_FCT_COURANT',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=0.005,
          fixedParameters=['CURRENT'],
          fixedParameterValues=[0.0],
          width=800,
          height=600,
          isovaluesLimitActive=0,
          isolines='4_ISOLIN_NO_INFINITE',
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

displayIsolines()

displayArrows()

displayArrows()

displayIsovalues()

displayIsovalues()

Scenario['COUPLE_FCT_COURANT'].deleteAllResults()

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                             intervals=[IntervalStepValue(minValue=101.0,
                                                                                          maxValue=125.0,
                                                                                          stepValue=2.5)])
endMacroTransaction()

saveProject()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=101.0,
                                                                                 limitMax=125.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.005)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve3d['EVOLUTIVECURVE3D_1'].visible=0

Scenario['COUPLE_FCT_COURANT'].deleteAllResults()

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                             intervals=[IntervalStepValue(minValue=102.5,
                                                                                          maxValue=150.0,
                                                                                          stepValue=2.5)])
endMacroTransaction()

saveProject()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_MOT.FLU')

Scenario['COUPLE_FCT_COURANT'].continueToSolve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_MOT.FLU',
                                               option='IterateOnNonConvergentSteps')

saveProject()

saveProject()

saveProject()

