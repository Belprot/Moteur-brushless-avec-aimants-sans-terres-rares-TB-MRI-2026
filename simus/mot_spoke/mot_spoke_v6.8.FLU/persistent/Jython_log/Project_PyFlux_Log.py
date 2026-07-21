#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.8.FLU\persistent\Jython_log\Project_PyFlux_Log_29.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Mon Jul 20 10:49:39 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

Curve2d['DEMAG5'].visible=0

Curve2d['SPATIALCURVE_2'].visible=0

Curve2d['DEMAG3'].visible=0

Curve2d['DEMAG4'].visible=0

Curve2d['DEMAG2'].visible=0

Curve2d['DEMAG1'].visible=0

result = Scenario['TEST_DEFLUX_2000RPM'].clone(name='DELFUX_2000RPM_5Amm2')

startMacroTransaction()
Scenario['DELFUX_2000RPM_5AMM2'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                             value=5.65)
Scenario['DELFUX_2000RPM_5AMM2'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                             value=-36.6)
endMacroTransaction()

startMacroTransaction()
Scenario['DELFUX_2000RPM_5AMM2'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                            intervals=[IntervalStepNumber(minValue=0.0,
                                                                                          maxValue=0.002,
                                                                                          stepNumber=10)])
endMacroTransaction()

Scenario['DELFUX_2000RPM_5AMM2'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

Curve3d['PARAMETRIZEDSPATIALPATHCURVE3D_1'].visible=0

Curve3d['PARAMETRIZEDSPATIALPATHCURVE3D_2'].visible=0

ParametrizedSpatialPathCurve3D(name='ParametrizedSpatialPathCurve3D_3',
                               compoundPath=CompoundPath['DEMAG_1'],
                               evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                           currentValue=5.65),
                                                                         SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                           currentValue=-36.6),
                                                                         SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                           currentValue=2000.0),
                                                                         SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                               limitMin=0.0,
                                                                                               limitMax=0.002)]),
                               formula=['B*N'])

Scenario['600RPM_11_3A'].deleteAllResults()

Scenario['DELFUX_2000RPM_5AMM2'].deleteAllResults()

startMacroTransaction()
Scenario['DELFUX_2000RPM_5AMM2'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                            intervals=[IntervalStepNumber(minValue=0.0,
                                                                                          maxValue=0.006,
                                                                                          stepNumber=51)])
endMacroTransaction()

