#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_THICKER_GEN_OC.FLU\persistent\Jython_log\Project_PyFlux_Log_8.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Thu Jun 11 13:42:16 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_OC.FLU')

VariationParameter['CURRENT'].referenceValue=5.65


Scenario(name='Scenario_1')

startMacroTransaction()

Scenario['Scenario_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                maxValue=0.01,
                                                                                stepNumber=2)]))

Scenario['Scenario_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['POS_INIT'],
                                                  intervals=[IntervalStepNumber(minValue=-3.0,
                                                                                maxValue=3.0,
                                                                                stepNumber=30)]))

endMacroTransaction()

Scenario['Scenario_1'].printConfiguration(mode=-1)

Scenario['SCENARIO_1'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_OC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

#! Wed Jun 24 17:54:58 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_GEN_OC.FLU')

