#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_ref_ferrites\mot_ref_ferrites_v1.FLU\persistent\Jython_log\Project_PyFlux_Log_14.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Wed Jul 08 23:06:42 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEMAG'],
                  parameterValue=['CURRENT=3.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEMAG'],
                  parameterValue=['CURRENT=3.5',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEMAG'],
                  parameterValue=['CURRENT=4.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEMAG'],
                  parameterValue=['CURRENT=4.5',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

Scenario['BALAYAGE_ANGLE_INIT'].deleteAllResults()

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=4.0)
endMacroTransaction()

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEMAG'],
                  parameterValue=['CURRENT=4.5',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=4.5)
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

Curve2d['SPATIALCURVE_2'].visible=0

Curve2d['SPATIALCURVE_3'].visible=0

Curve2d['SPATIALCURVE_1'].visible=0

Curve3d['EVOLUTIVECURVE3D_2'].visible=0

Curve3d['EVOLUTIVECURVE3D_1'].visible=0

EvolutiveCurve3D(name='EvolutiveCurve3D_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-20.0,
                                                                                 limitMax=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=4.5),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=2000.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

startMacroTransaction()
Scenario['DEFLUX_2000RPM_3_5A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                            value=4.0)
Scenario['DEFLUX_2000RPM_3_5A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                            value=-15.5)
Scenario['DEFLUX_2000RPM_3_5A'].name='DEFLUX_2000RPM_4A'
endMacroTransaction()

saveProject()

Scenario['DEFLUX_2000RPM_4A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

Scenario['DEFLUX_2000RPM_4A'].deleteAllResults()

startMacroTransaction()
Scenario['DEFLUX_2000RPM_4A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                          value=-18.0)
endMacroTransaction()

Scenario['DEFLUX_2000RPM_4A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

saveProject()

#! Thu Jul 09 08:51:57 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

Curve3d['EVOLUTIVECURVE3D_3'].visible=0

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEMAG'],
                  parameterValue=['CURRENT=4.5',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['600RPM_IMAX_SANS_DEMAG'],
                  parameterValue=['CURRENT=4.5',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=5.0E-4'])

startMacroTransaction()
Scenario['DEFLUX_2000RPM_4A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                          value=4.5)
Scenario['DEFLUX_2000RPM_4A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                          value=-15.3)
Scenario['DEFLUX_2000RPM_4A'].name='DEFLUX_2000RPM_4_5A'
endMacroTransaction()

Scenario['DEFLUX_2000RPM_4_5A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_4_5A'],
                  parameterValue=['CURRENT=4.5',
                                  'POS_INI=-15.3',
                                  'SPEED=2000.0',
                                  'TIME=8.4E-4'])

displayIsolines()

displayIsovalues()

displayIsolines()

saveProject()

#! Wed Jul 22 14:08:27 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

Scenario['600RPM_0A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_4',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

saveProject()

