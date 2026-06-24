#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_B.FLU')

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-20.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

saveProject()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\induction_aimants_25A_2000rpm.png',width=500,height=500)
saveProject()

saveProject()

closeProject()

exit()
