#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref_ferrites/mot_ref_ferrites_v1.FLU')

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_28_25A'],
                  parameterValue=['CURRENT=28.25',
                                  'POS_INI=-19.5',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

displayArrows()

displayIsovalues()

displayIsovalues()

saveProject()

closeProject()

exit()
