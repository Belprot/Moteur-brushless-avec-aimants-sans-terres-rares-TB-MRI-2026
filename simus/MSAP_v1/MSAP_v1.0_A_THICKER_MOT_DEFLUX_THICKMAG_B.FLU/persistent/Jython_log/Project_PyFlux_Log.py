#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG.FLU\persistent\Jython_log\Project_PyFlux_Log_14.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG.FLU')

Curve2d['SENSOR_MAGNET_OK_11'].visible=0

Curve2d['SENSOR_MAGNET_OK_16'].visible=0

Curve2d['SENSOR_MAGNET_OK_17'].visible=0

Curve2d['SENSOR_MAGNET_OK_18'].visible=0

saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['ROTOR_DIA'].expression='63'


ParameterGeom['MAGNET_THICK'].expression='4'


saveProject()

saveProject()

#! Wed Jun 24 16:56:10 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG.FLU')

saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

Scenario[ALL].delete()
Scenario(name='Scenario_1')

startMacroTransaction()

Scenario['Scenario_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                maxValue=0.02,
                                                                                stepNumber=101)]))

Scenario['Scenario_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['CURRENT'],
                                                  intervals=[IntervalStepValue(minValue=5.65,
                                                                               maxValue=28.25,
                                                                               stepValue=5.65)]))

Scenario['Scenario_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                value=600.0))

endMacroTransaction()

Scenario['Scenario_1'].printConfiguration(mode=-1)

startMacroTransaction()
Scenario['SCENARIO_1'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                     intervals=[IntervalListValues(minValue=2.825,
                                                                                   maxValue=28.25,
                                                                                   values=[2.825, 5.65, 11.3, 16.95, 22.6, 28.25])])
Scenario['SCENARIO_1'].name='TORQUE_VS_TIME : en fonction de differents courants'
endMacroTransaction()

saveProject()

#! Wed Jun 24 17:17:21 CEST 2026 loadProject('C:/Users/meven.ricchier/Desktop/Nouveau dossier/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

meshFaces()

SensorPonctual[ALL].delete()
saveProject()

Scenario['TORQUE_VS_TIME'].solve(projectName='C:/Users/meven.ricchier/Desktop/Nouveau dossier/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

saveProject()

#! Thu Jun 25 09:33:58 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_THICKMAG_B.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=28.25),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

saveProject()

