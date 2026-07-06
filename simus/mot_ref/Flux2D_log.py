#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_B.FLU')

displayArrows()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_1500RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.6',
                                  'SPEED=1500.0',
                                  'TIME=0.0'])

saveProject()

closeProject()

exit()
