#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

startMacroTransaction()
Scenario['ROT'].name='COUPLE_RELUCTANT'
endMacroTransaction()

Scenario['COUPLE_RELUCTANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProjectAs('MSAP_v1.0_A_THICKER.FLU')

deleteMesh()

ParameterGeom['TOOTH_THICK'].expression='8'


ParameterGeom['TOOTH_TIP_LEN'].expression='3.2'


ParameterGeom['TOOTH_TIP_LEN'].name='TOOTH_TIP_LEN : 2.7 initial'


ParameterGeom['TOOTH_THICK'].name='TOOTH_THICK : 7 initial'


saveProject()

saveProject()

startMacroTransaction()
Scenario['COUPLE_RELUCTANT'].pilots['ANGPOS_ROTOR']=MultiValues(parameter=VariationParameter['ANGPOS_ROTOR'],
                                                                intervals=[IntervalStepNumber(minValue=-6.0,
                                                                                              maxValue=6.0,
                                                                                              stepNumber=101)])
endMacroTransaction()

meshLines()

meshFaces()

Scenario['COUPLE_RELUCTANT'].solve(projectName='MSAP_v1.0_A_THICKER.FLU')

saveProject()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['COUPLE_RELUCTANT'],
                  parameterValue=['ANGPOS_ROTOR=0.0'])

displayIsolines()

displayIsovalues()

displayIsolines()

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-6.0,
                                                                                 limitMax=6.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

startMacroTransaction()
Scenario['OPTIM_1'].pilots['ANGPOS_ROTOR']=MultiValues(parameter=VariationParameter['ANGPOS_ROTOR'],
                                                       intervals=[IntervalStepNumber(minValue=-3.0,
                                                                                     maxValue=3.0,
                                                                                     stepNumber=51)])
Scenario['OPTIM_1'].pilots['MAGNET_ANGLE']=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                       intervals=[IntervalStepValue(minValue=25.0,
                                                                                    maxValue=35.0,
                                                                                    stepValue=1.0)])
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].deleteAllResults()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['OPTIM_1'].solve(projectName='MSAP_v1.0_A_THICKER.FLU')

saveProject()

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['MAGNET_ANGLE'],
                                                                                 limitMin=25.0,
                                                                                 limitMax=35.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-3.0,
                                                                                 limitMax=3.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['OPTIM_2'].pilots['MAGNET_ANGLE']=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                       intervals=[IntervalStepValue(minValue=31.5,
                                                                                    maxValue=32.5,
                                                                                    stepValue=0.25)])
endMacroTransaction()

startMacroTransaction()
Scenario['OPTIM_2'].pilots['ANGPOS_ROTOR']=MultiValues(parameter=VariationParameter['ANGPOS_ROTOR'],
                                                       intervals=[IntervalStepNumber(minValue=-3.0,
                                                                                     maxValue=3.0,
                                                                                     stepNumber=51)])
endMacroTransaction()

Scenario['OPTIM_2'].solve(projectName='MSAP_v1.0_A_THICKER.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['OPTIM_2'].pilots['MAGNET_ANGLE']=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                       intervals=[IntervalStepValue(minValue=32.5,
                                                                                    maxValue=33.5,
                                                                                    stepValue=0.25)])
endMacroTransaction()

Scenario['OPTIM_2'].solve(projectName='MSAP_v1.0_A_THICKER.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['OPTIM_2'].pilots['MAGNET_ANGLE']=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                       intervals=[IntervalStepValue(minValue=31.5,
                                                                                    maxValue=33.5,
                                                                                    stepValue=0.25)])
endMacroTransaction()

Scenario['OPTIM_2'].solve(projectName='MSAP_v1.0_A_THICKER.FLU')

saveProject()

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['MAGNET_ANGLE'],
                                                                                 limitMin=31.5,
                                                                                 limitMax=33.5),
                                                           SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-3.0,
                                                                                 limitMax=3.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

Curve3d['EVOLUTIVECURVE3D_1'].visible=0

saveProject()

closeProject()

exit()
