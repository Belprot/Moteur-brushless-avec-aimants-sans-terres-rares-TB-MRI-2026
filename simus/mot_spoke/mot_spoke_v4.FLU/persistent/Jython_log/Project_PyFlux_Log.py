#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v4.FLU\persistent\Jython_log\Project_PyFlux_Log_16.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Thu Jul 09 09:49:21 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v4.FLU')

selectCurrentStep(activeScenario=Scenario['PARAM_MAGNET_SIZE_2'],
                  parameterValue=['MAG_THIC_A=7.0',
                                  'MAG_THIC_B=3.0',
                                  'CURRENT=5.65',
                                  'POS_INI=-24.0',
                                  'SPEED=600.0',
                                  'TIME=0.005'])

result = Scenario['PARAM_MAGNET_SIZE_2'].clone(name='PARAM_MAGNET_SIZE_3')

startMacroTransaction()
Scenario['PARAM_MAGNET_SIZE_3'].pilots['MAG_THIC_A']=MultiValues(parameter=VariationParameter['MAG_THIC_A'],
                                                                 intervals=[IntervalStepValue(minValue=2.0,
                                                                                              maxValue=6.0,
                                                                                              stepValue=0.5)])
endMacroTransaction()

Scenario['PARAM_MAGNET_SIZE_3'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v4.FLU')

Scenario['PARAM_MAGNET_SIZE_3'].deleteAllResults()

saveProject()

Scenario['PARAM_MAGNET_SIZE_3'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v4.FLU')

Scenario['PARAM_MAGNET_SIZE_3'].deleteAllResults()

selectCurrentStep(activeScenario=Scenario['PARAM_MAGNET_SIZE'],
                  parameterValue=['MAG_THIC_A=9.0',
                                  'MAG_THIC_B=4.0',
                                  'CURRENT=5.65',
                                  'POS_INI=-24.0',
                                  'SPEED=600.0',
                                  'TIME=0.005'])

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['PARAM_MAGNET_SIZE_2'],
                  parameterValue=['MAG_THIC_A=7.0',
                                  'MAG_THIC_B=1.0',
                                  'CURRENT=5.65',
                                  'POS_INI=-24.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['600RPM_5_65A'],
                  parameterValue=['CURRENT=5.65',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

startMacroTransaction()
Scenario['PARAM_MAGNET_SIZE_3'].pilots['MAG_THIC_A']=MultiValues(parameter=VariationParameter['MAG_THIC_A'],
                                                                 intervals=[IntervalStepValue(minValue=4.0,
                                                                                              maxValue=6.0,
                                                                                              stepValue=0.5)])
endMacroTransaction()

