#! Flux2D 25.0
#! Mon Jul 13 15:17:51 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

FaceAutomatic[ALL].setVisible()

saveProject()

#! Mon Jul 13 19:05:36 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

#! Mon Jul 13 19:05:38 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                             intervals=[IntervalListValues(minValue=0.0,
                                                                                           maxValue=11.3,
                                                                                           values=[0.0, 2.825, 5.65, 8.475, 11.3])])
endMacroTransaction()

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                        value=-24.0))
endMacroTransaction()

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_INIT'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                         value=600.0))
Scenario['BALAYAGE_ANGLE_INIT'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                              intervals=[IntervalStepValue(minValue=-36.0,
                                                                                           maxValue=0.0,
                                                                                           stepValue=1.0)])
Scenario['BALAYAGE_ANGLE_INIT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                              intervals=[IntervalStepNumber(minValue=5.65,
                                                                                            maxValue=11.3,
                                                                                            stepNumber=2)])
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_INIT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

saveProject()

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-36.0,
                                                                                 limitMax=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=11.3),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

selectCurrentStep(activeScenario=Scenario['BALAYAGE_ANGLE_INIT'],
                  parameterValue=['POS_INI=0.0',
                                  'CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.006'])

EvolutiveCurve3D(name='EvolutiveCurve3D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-36.0,
                                                                                 limitMax=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

Scenario['BALAYAGE_ANGLE_INIT_PRECIS'].delete()
result = Scenario['BALAYAGE_ANGLE_INIT'].clone(name='BALAYAGE_ANGLE_2')

startMacroTransaction()
Scenario['BALAYAGE_ANGLE_2'].pilots['POS_INI']=MultiValues(parameter=VariationParameter['POS_INI'],
                                                           intervals=[IntervalStepValue(minValue=-40.0,
                                                                                        maxValue=-36.0,
                                                                                        stepValue=1.0)])
endMacroTransaction()

Scenario['BALAYAGE_ANGLE_2'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-40.0,
                                                                                 limitMax=-36.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=11.3),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

selectCurrentStep(activeScenario=Scenario['BALAYAGE_ANGLE_2'],
                  parameterValue=['POS_INI=-36.0',
                                  'CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.006'])

EvolutiveCurve3D(name='EvolutiveCurve3D_4',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-40.0,
                                                                                 limitMax=-36.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.006)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

saveProject()

#! Tue Jul 14 10:52:40 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

Scenario(name='TENSION_INDUITE_MOUVEMENT')

startMacroTransaction()

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                                               maxValue=0.03,
                                                                                               stepNumber=151)]))

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                               value=0.0))

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                               value=0.0))

Scenario['TENSION_INDUITE_MOUVEMENT'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                               value=600.0))

endMacroTransaction()

Scenario['TENSION_INDUITE_MOUVEMENT'].printConfiguration(mode=-1)

Curve2d['COUPLE_DETENTE_POS'].visible=0

Curve2d['COUPLE_DETENTE_TEMPS'].visible=0

Scenario['TENSION_INDUITE_MOUVEMENT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

saveProject()

loadMacro(fileName='C:/Program Files/Altair/2025/flux/Extensions/Macros/Macros_FluxMotor/CreateFluxMotorInnerMagnet.PFM')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=0.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

saveProject()

