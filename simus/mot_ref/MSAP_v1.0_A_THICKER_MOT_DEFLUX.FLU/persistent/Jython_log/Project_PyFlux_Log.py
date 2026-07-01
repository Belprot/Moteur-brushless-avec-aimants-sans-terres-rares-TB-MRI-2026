#! Flux2D 25.0
#! Wed Jul 01 11:13:38 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

Scenario(name='induction_0A_600rpm')

startMacroTransaction()

Scenario['induction_0A_600rpm'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                                         maxValue=0.02,
                                                                                         stepNumber=51)]))

Scenario['induction_0A_600rpm'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                         value=0.0))

Scenario['induction_0A_600rpm'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                         value=0.0))

Scenario['induction_0A_600rpm'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                         value=600.0))

endMacroTransaction()

Scenario['induction_0A_600rpm'].printConfiguration(mode=-1)

Scenario['INDUCTION_0A_600RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

selectCurrentStep(activeScenario=Scenario['INDUCTION_0A_600RPM'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=4.0E-4'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref\induction_aimants_0A_600rpm_ref.png',width=1000,height=1000)
result = Scenario['TEST_SANS_DEFLUX_2000RPM_28_25A'].clone(name='TEST_SANS_DEFLUX_600RPM_28_25A')

startMacroTransaction()
Scenario['TEST_SANS_DEFLUX_600RPM_28_25A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                                      intervals=[IntervalStepNumber(minValue=0.0,
                                                                                                    maxValue=0.02,
                                                                                                    stepNumber=51)])
Scenario['TEST_SANS_DEFLUX_600RPM_28_25A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                                     value=600.0)
endMacroTransaction()

Scenario['TEST_SANS_DEFLUX_600RPM_28_25A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX.FLU')

saveProject()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref\induction_aimants_28_25A_600rpm_ref.png',width=1000,height=1000)
selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref\induction_aimants_28_25A_2000rpm_deflux_ref.png',width=1000,height=1000)
saveProject()

