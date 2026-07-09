#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v3.FLU\persistent\Jython_log\Project_PyFlux_Log_15.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Fri Jul 03 11:38:34 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v3.FLU')

displayIsovalues()

displayIsolines()

displayIsolines()

saveProjectAs('mot_spoke_v4.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['MAG_THIC_A'].expression='7'


ParameterGeom['MAG_THIC_A'].expression='10'


ParameterGeom['MAG_THIC_B'].expression='4'


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v4.FLU')

VariationParameter['POS_INI'].referenceValue=-24.0


saveProject()

saveProject()

saveProject()

startMacroTransaction()

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['600RPM_5_65A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                     value=-24.0)
endMacroTransaction()

#! Fri Jul 03 12:04:49 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v4.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-24.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

#! Wed Jul 08 16:39:00 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v4.FLU')

displayIsovalues()

displayIsovalues()

displayIsolines()

displayIsolines()

selectCurrentStep(activeScenario=Scenario['600RPM_5_65A'],
                  parameterValue=['CURRENT=5.65',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

displayIsolines()

displayIsolines()

displayIsovalues()

Scenario(name='PARAM_MAGNET_SIZE')

startMacroTransaction()

Scenario['PARAM_MAGNET_SIZE'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                         intervals=[IntervalStepNumber(minValue=0.0,
                                                                                       maxValue=0.02,
                                                                                       stepNumber=26)]))

Scenario['PARAM_MAGNET_SIZE'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                       value=5.65))

Scenario['PARAM_MAGNET_SIZE'].addPilot(pilot=MultiValues(parameter=VariationParameter['MAG_THIC_A'],
                                                         intervals=[IntervalStepValue(minValue=4.0,
                                                                                      maxValue=10.0,
                                                                                      stepValue=1.0)]))

Scenario['PARAM_MAGNET_SIZE'].addPilot(pilot=MonoValue(parameter=VariationParameter['MAG_THIC_B'],
                                                       value=4.0))

Scenario['PARAM_MAGNET_SIZE'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                       value=-4.0))

Scenario['PARAM_MAGNET_SIZE'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                       value=600.0))

endMacroTransaction()

Scenario['PARAM_MAGNET_SIZE'].printConfiguration(mode=-1)

Scenario['PARAM_MAGNET_SIZE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v4.FLU')

Scenario['PARAM_MAGNET_SIZE'].deleteAllResults()

startMacroTransaction()
Scenario['PARAM_MAGNET_SIZE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                         intervals=[IntervalStepNumber(minValue=0.0,
                                                                                       maxValue=0.005,
                                                                                       stepNumber=11)])
endMacroTransaction()

Scenario['PARAM_MAGNET_SIZE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v4.FLU')

selectCurrentStep(activeScenario=Scenario['600RPM_5_65A'],
                  parameterValue=['CURRENT=5.65',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-24.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

result = LinePropagated[388].computeLengthLines()

result = LinePropagated[386,436,390].computeLengthLines()

Scenario['PARAM_MAGNET_SIZE'].continueToSolve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v4.FLU',
                                              option='IterateOnNonConvergentSteps')

Scenario['PARAM_MAGNET_SIZE'].deleteAllResults()

startMacroTransaction()
Scenario['PARAM_MAGNET_SIZE'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                          value=-24.0)
endMacroTransaction()

Scenario['PARAM_MAGNET_SIZE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v4.FLU')

displayIsovalues()

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['MAG_THIC_A'],
                                                                                 limitMin=4.0,
                                                                                 limitMax=10.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['MAG_THIC_B'],
                                                                             currentValue=4.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-24.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.005)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

displayIsovalues()

lastInstance = GroupRegionFace(name='MAGs',
                regionface=[RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAGS']])

saveProject()

result = Scenario['PARAM_MAGNET_SIZE'].clone(name='PARAM_MAGNET_SIZE_2')

startMacroTransaction()
Scenario['PARAM_MAGNET_SIZE_2'].pilots['MAG_THIC_A']=MonoValue(parameter=VariationParameter['MAG_THIC_A'],
                                                               value=7.0)
Scenario['PARAM_MAGNET_SIZE_2'].pilots['MAG_THIC_B']=MultiValues(parameter=VariationParameter['MAG_THIC_B'],
                                                                 intervals=[IntervalStepValue(minValue=1.0,
                                                                                              maxValue=4.0,
                                                                                              stepValue=0.5)])
endMacroTransaction()

Scenario['PARAM_MAGNET_SIZE_2'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v4.FLU')

selectCurrentStep(activeScenario=Scenario['PARAM_MAGNET_SIZE_2'],
                  parameterValue=['MAG_THIC_A=7.0',
                                  'MAG_THIC_B=2.0',
                                  'CURRENT=5.65',
                                  'POS_INI=-24.0',
                                  'SPEED=600.0',
                                  'TIME=0.005'])

saveProject()

displayIsovalues()

displayIsovalues()

saveProject()

