#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.3.FLU')

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['FLUX_BARRIER'],
                  parameterValue=['FLU_BAR_LEN=0.0',
                                  'CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

displayIsovalues()

displayIsovalues()

displayIsolines()

displayIsolines()

displayIsovalues()

displayIsovalues()

saveProject()

closeProject()

exit()
