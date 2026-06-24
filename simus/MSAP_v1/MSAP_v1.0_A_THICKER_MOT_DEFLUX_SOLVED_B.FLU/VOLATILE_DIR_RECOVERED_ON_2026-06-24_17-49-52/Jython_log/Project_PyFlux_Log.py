#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU\persistent\Jython_log\Project_PyFlux_Log_13.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Tue Jun 23 17:02:26 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

saveProjectAs('MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

Scenario['TEST_DEFLUX_1500RPM_16_95A'].deleteAllResults()

startMacroTransaction()
Scenario['TEST_DEFLUX_1500RPM_16_95A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=0.008,
                                                                                                stepNumber=101)])
endMacroTransaction()

Scenario['TEST_DEFLUX_1500RPM_28_25A'].deleteAllResults()

startMacroTransaction()
Scenario['TEST_DEFLUX_1500RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=0.008,
                                                                                                stepNumber=101)])
endMacroTransaction()

Scenario['TEST_DEFLUX_2000RPM_16_95A'].deleteAllResults()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_16_95A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=0.006,
                                                                                                stepNumber=101)])
endMacroTransaction()

Scenario['TEST_DEFLUX_2000RPM_22_6A'].deleteAllResults()

Scenario['TEST_DEFLUX_2000RPM_28_25A'].deleteAllResults()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_22_6A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                                               maxValue=0.006,
                                                                                               stepNumber=101)])
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=0.006,
                                                                                                stepNumber=101)])
endMacroTransaction()

saveProject()

result = Scenario['TEST_DEFLUX_1000RPM_11_3A'].clone(name='TEST_DEFLUX_700RPM_28_25A')

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                                               maxValue=0.0171428,
                                                                                               stepNumber=101)])
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_28_25A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                                value=700.0)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_28_25A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                  value=-18.0)
endMacroTransaction()

result = Scenario['TEST_DEFLUX_700RPM_28_25A'].clone(name='TEST_DEFLUX_700RPM_22_6A')

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_22_6A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                 value=22.6)
endMacroTransaction()

result = Scenario['TEST_DEFLUX_700RPM_22_6A'].clone(name='TEST_DEFLUX_700RPM_16_95A')

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_16_95A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                  value=16.95)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_22_6A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                 value=-17.4)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_16_95A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                  value=-16.2)
endMacroTransaction()

result = Scenario['TEST_DEFLUX_700RPM_16_95A'].clone(name='TEST_DEFLUX_700RPM_11_3A')

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_11_3A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                 value=11.6)
Scenario['TEST_DEFLUX_700RPM_11_3A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                 value=-13.5)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_700RPM_28_25A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                  value=28.25)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_SANS_DEFLUX_1500RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                     maxValue=0.008,
                                                                                                     stepNumber=101)])
endMacroTransaction()

saveProject()

#! Tue Jun 23 17:37:55 CEST 2026 loadProject('C:/Users/meven.ricchier/Desktop/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

EntityNames=Scenario[ALL].name

Scenario['TEST_DEFLUX_1500RPM_28_25A'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

Scenario['TEST_DEFLUX_1500RPM_16_95A'].solve(projectName='MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

#! Tue Jun 23 23:29:58 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

Scenario['TEST_DEFLUX_700RPM_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

Scenario['TEST_DEFLUX_700RPM_22_6A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

Scenario['TEST_DEFLUX_700RPM_16_95A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

#! Wed Jun 24 08:20:10 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

Scenario['TEST_DEFLUX_700RPM_11_3A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

Scenario['TEST_DEFLUX_2000RPM_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

Scenario['TEST_DEFLUX_2000RPM_22_6A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

saveProject()

saveProject()

#! Wed Jun 24 17:30:31 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

saveProject()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\induction_aimants_25A_2000rpm.png',width=500,height=500)
saveProject()

saveProject()

