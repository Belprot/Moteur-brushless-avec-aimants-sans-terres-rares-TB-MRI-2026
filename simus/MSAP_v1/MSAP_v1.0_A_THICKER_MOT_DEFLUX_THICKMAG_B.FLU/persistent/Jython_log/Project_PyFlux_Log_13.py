#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\deflux_simus\..\MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU\persistent\Jython_log\Project_PyFlux_Log_12.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('../MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.012'])

displayIsovalues()

displayIsovalues()

saveProject()

result = Scenario['TEST_DEFLUX_2000RPM_28_25A'].clone(name='TEST_DEFLUX_1500RPM_28_25A')

startMacroTransaction()
Scenario['TEST_DEFLUX_1500RPM_28_25A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                   value=-19.6)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_1500RPM_28_25A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                                 value=1500.0)
endMacroTransaction()

Scenario['TEST_DEFLUX_1500RPM_28_25A'].solve(projectName='../MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

saveProject()

#! Sun Jun 21 21:13:37 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

result = Scenario['TEST_DEFLUX_1500RPM_28_25A'].clone(name='TEST_DEFLUX_1500RPM_16_95A')

result = Scenario['TEST_DEFLUX_1500RPM_16_95A'].clone(name='TEST_DEFLUX_1500RPM_22_6A')

startMacroTransaction()
Scenario['TEST_DEFLUX_1500RPM_16_95A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=0.06,
                                                                                                stepNumber=101)])
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_1500RPM_22_6A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                  value=22.6)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_1500RPM_22_6A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                                               maxValue=0.08,
                                                                                               stepNumber=101)])
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_1500RPM_16_95A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                   value=16.95)
Scenario['TEST_DEFLUX_1500RPM_16_95A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                   value=-18.8)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_1500RPM_22_6A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                  value=-19.4)
endMacroTransaction()

Scenario['TEST_DEFLUX_1500RPM_16_95A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

Scenario['TEST_DEFLUX_1500RPM_16_95A'].deleteAllResults()

startMacroTransaction()
Scenario['TEST_DEFLUX_1500RPM_16_95A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                maxValue=0.006,
                                                                                                stepNumber=101)])
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_1500RPM_22_6A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                                               maxValue=0.008,
                                                                                               stepNumber=101)])
endMacroTransaction()

Scenario['TEST_DEFLUX_1500RPM_28_25A'].deleteAllResults()

Scenario['TEST_DEFLUX_1500RPM_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1500RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.6',
                                  'SPEED=1500.0',
                                  'TIME=0.012'])

saveProject()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1500RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.6',
                                  'SPEED=1500.0',
                                  'TIME=0.0'])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_3',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1500RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.6',
                                  'SPEED=1500.0',
                                  'TIME=6.0E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1500RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.6',
                                  'SPEED=1500.0',
                                  'TIME=0.00204'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1500RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.6',
                                  'SPEED=1500.0',
                                  'TIME=0.00528'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1500RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.6',
                                  'SPEED=1500.0',
                                  'TIME=0.01008'])

saveProject()

#! Sun Jun 21 21:38:04 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

Scenario['TEST_DEFLUX_1500RPM_22_6A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

saveProject()

#! Sun Jun 21 22:31:35 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

Scenario['TEST_DEFLUX_1500RPM_16_95A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

saveProject()

result = Scenario['TEST_DEFLUX_1500RPM_16_95A'].clone(name='TEST_DEFLUX_1000RPM_11_3A')

startMacroTransaction()
Scenario['TEST_DEFLUX_1000RPM_11_3A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                                value=1000.0)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_1000RPM_11_3A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                  value=-17.7)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_1000RPM_11_3A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                  value=11.0)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_1000RPM_11_3A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                  value=11.3)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_1000RPM_11_3A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                                               maxValue=0.012,
                                                                                               stepNumber=101)])
endMacroTransaction()

result = Scenario['TEST_DEFLUX_1000RPM_11_3A'].clone(name='TEST_DEFLUX_1000RPM_16_95A')

startMacroTransaction()
Scenario['TEST_DEFLUX_1000RPM_16_95A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                   value=16.95)
endMacroTransaction()

result = Scenario['TEST_DEFLUX_1000RPM_16_95A'].clone(name='TEST_DEFLUX_1000RPM_22_6A')

startMacroTransaction()
Scenario['TEST_DEFLUX_1000RPM_22_6A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                  value=22.6)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_1000RPM_22_6A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                  value=-18.5)
endMacroTransaction()

result = Scenario['TEST_DEFLUX_1000RPM_22_6A'].clone(name='TEST_DEFLUX_1000RPM_28_25A')

startMacroTransaction()
Scenario['TEST_DEFLUX_1000RPM_28_25A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                   value=28.25)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_1000RPM_28_25A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                   value=-18.8)
endMacroTransaction()

saveProject()

Scenario['TEST_DEFLUX_1000RPM_11_3A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

saveProject()

Scenario['TEST_DEFLUX_1000RPM_16_95A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

saveProject()

Scenario['TEST_DEFLUX_1000RPM_22_6A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

saveProject()

Scenario['TEST_DEFLUX_1000RPM_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

saveProject()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-18.8',
                                  'SPEED=1000.0',
                                  'TIME=1.2E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-18.8',
                                  'SPEED=1000.0',
                                  'TIME=6.0E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-18.5',
                                  'SPEED=1000.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_22_6A'],
                  parameterValue=['CURRENT=22.6',
                                  'POS_INI=-18.5',
                                  'SPEED=1000.0',
                                  'TIME=6.0E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_16_95A'],
                  parameterValue=['CURRENT=16.95',
                                  'POS_INI=-17.7',
                                  'SPEED=1000.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-17.7',
                                  'SPEED=1000.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-17.7',
                                  'SPEED=1000.0',
                                  'TIME=6.0E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-17.7',
                                  'SPEED=1000.0',
                                  'TIME=9.6E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-17.7',
                                  'SPEED=1000.0',
                                  'TIME=6.0E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1500RPM_16_95A'],
                  parameterValue=['CURRENT=16.95',
                                  'POS_INI=-18.8',
                                  'SPEED=1500.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1500RPM_16_95A'],
                  parameterValue=['CURRENT=16.95',
                                  'POS_INI=-18.8',
                                  'SPEED=1500.0',
                                  'TIME=6.0E-4'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_16_95A'],
                  parameterValue=['CURRENT=16.95',
                                  'POS_INI=-17.7',
                                  'SPEED=1000.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1000RPM_16_95A'],
                  parameterValue=['CURRENT=16.95',
                                  'POS_INI=-17.7',
                                  'SPEED=1000.0',
                                  'TIME=6.0E-4'])

result = Scenario['TEST_DEFLUX_1000RPM_11_3A'].clone(name='TEST_SANS_DEFLUX_2000RPM_28_25A')

startMacroTransaction()
Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                                        value=28.25)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                                        value=-6.0)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                                      value=2000.0)
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                     maxValue=0.006,
                                                                                                     stepNumber=101)])
endMacroTransaction()

Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

saveProject()

selectCurrentStep(activeScenario=Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-6.0',
                                  'SPEED=2000.0',
                                  'TIME=4.2E-4'])

Animation(name='ANIMATION_2',
          scenario='TEST_SANS_DEFLUX_2000RPM_28_25A',
          pilot='TIME',
          pilotLimitMin=0.0,
          pilotLimitMax=9.6E-4,
          fixedParameters=['SPEED','POS_INI','CURRENT'],
          fixedParameterValues=[2000.0,-6.0,28.25],
          width=800,
          height=600,
          isovalues='ISOVAL_3',
          isovaluesMin=0.0,
          isovaluesMax=0.3,
          isovaluesLimitActive=1,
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

Animation['ANIMATION_2'].buildPictures()

selectCurrentStep(activeScenario=Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-6.0',
                                  'SPEED=2000.0',
                                  'TIME=9.6E-4'])

result = Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'].clone(name='TEST_SANS_DEFLUX_1500RPM_28_25A')

startMacroTransaction()
Scenario['TEST_SANS_DEFLUX_1500RPM_28_25A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                                      value=1500.0)
endMacroTransaction()

saveProject()

